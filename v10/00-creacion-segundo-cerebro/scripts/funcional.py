"""Validar insumos de negocio y publicar historias funcionales en OKF."""

from hashlib import sha256
from pathlib import PurePosixPath

from contrato_funcional import clave, huella_datos
from fichas import texto
from higiene import sanear
from okf import escribir, linea_enlace, texto_seguro
from perfil_qc import id_qc
from repositorio import descarte
from soporte import abrir, read_json, write_json

TIPOS_FUNCIONALES = {"historia", "manual", "decision"}


def cargar_fuentes(manifiesto):
    if manifiesto is None:
        return {}
    entradas = read_json(manifiesto)
    if not isinstance(entradas, list) or not entradas:
        raise ValueError("El manifiesto funcional requiere una lista de fuentes.")
    base = manifiesto.resolve().parent
    fuentes = {}
    for item in entradas:
        nombre = id_qc(item["id"], "fuente funcional")
        tipo, estado = item["tipo"], item["estado"]
        if nombre in fuentes or tipo not in TIPOS_FUNCIONALES | {"observacion"} or estado not in {"aprobada", "referencia"}:
            raise ValueError(f"{nombre}: ID, tipo o estado de fuente funcional inválido.")
        relativa = PurePosixPath(texto(item["archivo"], 240, "archivo de fuente funcional"))
        path = base / relativa
        if (
            relativa.is_absolute() or ".." in relativa.parts or not path.resolve().is_relative_to(base)
            or path.is_symlink() or not path.is_file() or path.suffix.lower() not in {".md", ".markdown", ".txt"}
            or descarte(relativa, b"100644", b"blob", path.stat().st_size, 1024 * 1024)
        ):
            raise ValueError(f"{nombre}: usá un Markdown o TXT dentro de la carpeta del manifiesto.")
        datos = path.read_bytes()
        contenido, redacciones = sanear(datos.decode("utf-8-sig"))
        if "\0" in contenido:
            raise ValueError(f"{nombre}: el documento debe ser texto UTF-8.")
        fuentes[nombre] = {
            "id": nombre, "archivo": relativa.as_posix(), "tipo": tipo, "estado": estado,
            "version": texto(item["version"], 120, "versión de la fuente"),
            "sha256": sha256(datos).hexdigest(), "redacciones": redacciones, "lineas": contenido.splitlines(),
        }
        if estado == "aprobada":
            fuentes[nombre]["responsable"] = texto(item.get("responsable"), 120, "responsable de la decisión")
    return fuentes


def fragmento(fuente, inicio, fin, *, max_chars=2400):
    if type(inicio) is not int or type(fin) is not int or not 1 <= inicio <= fin <= len(fuente["lineas"]):
        raise ValueError(f"{fuente['id']}: el rango no existe en la fuente funcional.")
    contenido = "\n".join(fuente["lineas"][inicio - 1:fin])
    if len(contenido) > max_chars or fin - inicio >= 40:
        raise ValueError(f"{fuente['id']}: acotá el fragmento a 40 líneas y {max_chars} caracteres.")
    return {"fuente": fuente["id"], "desde": inicio, "hasta": fin, "texto": contenido}


def referencias(raw, fuentes, fragmentos, tipos, campo):
    if not isinstance(raw, list) or len(raw) > 4:
        raise ValueError(f"{campo}: indicá hasta cuatro citas.")
    resultado = []
    for ref in raw:
        nombre = id_qc(ref["fuente"], "fuente de la cita")
        fuente = fuentes.get(nombre)
        if fuente is None or fuente["tipo"] not in tipos:
            raise ValueError(f"{campo}: fuente inexistente o de tipo incompatible: {nombre}.")
        extraido = fragmento(fuente, ref["desde"], ref["hasta"])
        literal = texto(ref["localizador"], 220, "localizador de la cita")
        if literal.casefold() not in extraido["texto"].casefold() or "[REDACTADO]" in literal:
            raise ValueError(f"{campo}: el localizador literal no aparece en {nombre}.")
        key = huella_datos(extraido)
        fragmentos[key] = extraido
        cita = {"fragmento": key, "fuente": nombre, "version": fuente["version"], "localizador": literal}
        if cita not in resultado:
            resultado.append(cita)
    return resultado


def validar_criterio(item, fuentes, fragmentos):
    key = id_qc(item["id"], "criterio")
    estado = item["estado"]
    if estado not in {"aprobado", "propuesto", "pendiente"}:
        raise ValueError(f"{key}: el estado funcional debe ser aprobado, propuesto o pendiente.")
    criterio = {
        "id": key, "estado": estado,
        **{campo: texto(item.get(campo), 480, campo) for campo in ("dado", "cuando")},
        "entonces": texto(item.get("entonces", "Pendiente de confirmación." if estado == "pendiente" else None),
                         480, "entonces"),
        "referencias": referencias(item.get("referencias", []), fuentes, fragmentos, TIPOS_FUNCIONALES, key),
    }
    if estado == "aprobado":
        if not any(fuentes[ref["fuente"]]["estado"] == "aprobada" for ref in criterio["referencias"]):
            raise ValueError(f"{key}: un criterio aprobado requiere una fuente funcional aprobada.")
        criterio["revisado_por"] = texto(item.get("revisado_por"), 120, "revisión del criterio")
    else:
        criterio["pregunta"] = texto(item.get("pregunta"), 400, "pregunta para el analista funcional")
    # El comportamiento observado puede cambiar sin reescribir el criterio aprobado.
    criterio["sha256"] = huella_datos(criterio)
    if "observacion" in item:
        observacion = item["observacion"]
        refs = referencias(observacion.get("referencias", []), fuentes, fragmentos, {"observacion"}, key)
        if not refs:
            raise ValueError(f"{key}: la observación requiere evidencia de la versión observada.")
        criterio["observacion"] = {"detalle": texto(observacion.get("detalle"), 480, "observación"), "referencias": refs}
        if observacion.get("discrepancia"):
            criterio["observacion"]["discrepancia"] = texto(observacion["discrepancia"], 400, "discrepancia")
    return key, criterio


def cargar_historias(entradas, fuentes):
    historias, alias, fragmentos = {}, {}, {}
    for path in entradas:
        filas = read_json(path)
        if not isinstance(filas, list) or not filas:
            raise ValueError("Cada archivo de historias requiere una lista no vacía.")
        for item in filas:
            key = id_qc(item["id"], "historia funcional")
            if key in historias:
                raise ValueError(f"Historia funcional repetida: {key}.")
            nombres = item.get("alias", [])
            if not isinstance(nombres, list):
                raise ValueError(f"{key}: alias debe ser una lista.")
            historia = {
                **{campo: texto(item.get(campo), 240, campo) for campo in ("titulo", "actor", "objetivo", "valor")},
                "alias": [texto(nombre, 100, "alias de historia funcional") for nombre in nombres],
                "ruta": f"funcional/{key}.md", "criterios": {},
            }
            for nombre in (key, historia["titulo"], *historia["alias"]):
                etiqueta = clave(nombre)
                if not etiqueta or alias.setdefault(etiqueta, key) != key:
                    raise ValueError(f"Alias funcional vacío o ambiguo: {nombre}.")
            condiciones = item.get("criterios")
            if not isinstance(condiciones, list) or not condiciones:
                raise ValueError(f"{key}: la historia requiere al menos un criterio.")
            for condicion in condiciones:
                id_criterio, criterio = validar_criterio(condicion, fuentes, fragmentos)
                if id_criterio in historia["criterios"]:
                    raise ValueError(f"{key}/{id_criterio}: criterio repetido.")
                criterio["sha256"] = huella_datos({
                    "criterio": criterio["sha256"], "actor": historia["actor"], "objetivo": historia["objetivo"],
                })
                historia["criterios"][id_criterio] = criterio
            historias[key] = historia
    return {"historias": historias, "alias": alias}, fragmentos


def publicar_nota(corpus, historia, fuentes, fragmentos, tiene_qc):
    esperados = (
        ("dado", "Dado"), ("cuando", "Cuando"), ("entonces", "Entonces"),
    )
    lineas = [
        f"# {texto_seguro(historia['titulo'])}", "",
        f"Como {texto_seguro(historia['actor'])}, quiero {texto_seguro(historia['objetivo'])} "
        f"para {texto_seguro(historia['valor'])}.", "",
    ]
    key = PurePosixPath(historia["ruta"]).stem
    if tiene_qc:
        lineas += [linea_enlace("Ficha QC", f"../qc/{key}.md", "Escenarios y evidencia técnica."), ""]
    meta = {"type": "Historia de usuario", "title": historia["titulo"], "id_historia": key}
    fuentes_okf = {}
    for criterio in historia["criterios"].values():
        lineas += [f"## Criterio {criterio['id']}", "", f"**Estado del esperado** · {criterio['estado']}"]
        for campo, rotulo in esperados:
            lineas.append(f"**{rotulo}** · {texto_seguro(criterio[campo])}")
        if criterio.get("pregunta"):
            lineas.append("**Por confirmar** · " + texto_seguro(criterio["pregunta"]))
        if criterio.get("revisado_por"):
            lineas.append("**Revisión funcional** · " + texto_seguro(criterio["revisado_por"]))
        observacion = criterio.get("observacion", {})
        if observacion:
            lineas.append("**Observado** · " + texto_seguro(observacion["detalle"]))
        if observacion.get("discrepancia"):
            lineas.append("**Discrepancia** · " + texto_seguro(observacion["discrepancia"]))
        for ref in [*criterio["referencias"], *observacion.get("referencias", [])]:
            frag = fragmentos[ref["fragmento"]]
            fuente = fuentes[ref["fuente"]]
            etiqueta = f"{fuente['id']} L{frag['desde']}-L{frag['hasta']} · {fuente['version']}"
            ref_id = ref["fragmento"][:16]
            fuentes_okf[ref_id] = {"id": ref_id, "resource": fuente["archivo"], "title": etiqueta}
            lineas.append(f"* {fuente['tipo']} · {texto_seguro(etiqueta)} [^{ref_id}]")
        lineas.append("")
    lineas += [f"[^{ref_id}]: {texto_seguro(data['title'])}" for ref_id, data in fuentes_okf.items()]
    path = corpus / historia["ruta"]
    escribir(path, lineas, meta, fuentes_okf.values())
    limites = path.read_text(encoding="utf-8").splitlines()
    posiciones = [i for i, linea in enumerate(limites, 1) if linea.startswith("## Criterio ")]
    final = next((n for n, linea in enumerate(limites, 1) if linea.startswith("[^")), len(limites) + 1)
    for criterio, inicio, fin in zip(historia["criterios"].values(), posiciones, [*posiciones[1:], final], strict=True):
        while not limites[fin - 2].strip():
            fin -= 1
        criterio["rango"] = [inicio, fin - 1]
        criterio["linea_esperado"] = next(
            n for n in range(inicio, fin) if limites[n - 1].startswith("**Entonces**")
        )


def huellas(catalogo):
    return {
        f"{slug}/{key}": criterio["sha256"]
        for slug, historia in catalogo["historias"].items()
        for key, criterio in historia["criterios"].items()
    }


def publicar_funcional(salida, app, entradas, manifiesto, anterior, casos_previos, qc):
    fuentes = cargar_fuentes(manifiesto)
    catalogo, fragmentos = cargar_historias(entradas, fuentes)
    corpus = salida / "corpus"
    (corpus / "funcional").mkdir()
    inicio = "inicio.md" if (corpus / "inicio.md").is_file() else "index.md"
    portada = ["# Recorridos funcionales", ""]
    actor_anterior = None
    for key, historia in sorted(catalogo["historias"].items(), key=lambda par: (par[1]["actor"].casefold(), par[0])):
        publicar_nota(corpus, historia, fuentes, fragmentos, key in qc)
        if historia["actor"].casefold() != actor_anterior:
            portada += ["", f"## {texto_seguro(historia['actor'])}", ""]
            actor_anterior = historia["actor"].casefold()
        portada.append(linea_enlace(historia["titulo"], f"{key}.md", texto_seguro(historia["objetivo"])))
    escribir(corpus / "funcional/index.md", portada)
    for archivo in dict.fromkeys(("index.md", inicio)):
        with (corpus / archivo).open("a", encoding="utf-8") as stream:
            stream.write("\n" + linea_enlace("Recorridos funcionales", "funcional/index.md", "Historias y criterios de aceptación.") + "\n")
    write_json(salida / "historias-funcionales.json", catalogo)
    write_json(salida / "fuentes-funcionales.json", {
        "documentos": {key: {k: v for k, v in origen.items() if k != "lineas"} for key, origen in fuentes.items()},
        "fragmentos": fragmentos,
    })
    actuales = huellas(catalogo)
    cambios = {"altas": [], "cambios": [], "bajas": [], "casos_a_revisar": {}}
    if anterior and (anterior / "historias-funcionales.json").is_file():
        previas = huellas(read_json(anterior / "historias-funcionales.json"))
        cambios.update(
            altas=sorted(actuales.keys() - previas.keys()),
            bajas=sorted(previas.keys() - actuales.keys()),
            cambios=sorted(key for key in actuales.keys() & previas.keys() if actuales[key] != previas[key]),
        )
    if casos_previos:
        abrir(casos_previos, "02-casos", requiere="trazabilidad-funcional.json")
        trazabilidad = read_json(casos_previos / "trazabilidad-funcional.json")
        if trazabilidad["app"] != app:
            raise ValueError("Los casos previos corresponden a otra aplicación.")
        for caso, esperado in trazabilidad["casos"].items():
            marcados = sorted(key for key, sha in esperado.items() if actuales.get(key) != sha)
            if marcados:
                cambios["casos_a_revisar"][caso] = marcados
    write_json(salida / "cambios-funcionales.json", cambios)
    criterios = [c for historia in catalogo["historias"].values() for c in historia["criterios"].values()]
    pendientes = sum(c["estado"] != "aprobado" for c in criterios)
    return {
        "historias": len(catalogo["historias"]), "criterios": len(criterios), "pendientes": pendientes,
        "discrepancias": sum(bool(c.get("observacion", {}).get("discrepancia")) for c in criterios),
        "casos_a_revisar": len(cambios["casos_a_revisar"]),
    }
