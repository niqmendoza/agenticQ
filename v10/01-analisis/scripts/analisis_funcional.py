"""Recuperar criterios por ID y derivar las reglas citables de un encargo."""

from collections import deque

from contrato_funcional import caracteres, seleccionar
from soporte import citar, huella, read_json


def recuperar_funcional(raiz, encargo, salida, presupuesto):
    vinculados = {r["id"]: r for r in encargo["recorridos"] if "historia_funcional" in r}
    if not vinculados:
        return None, [], 0
    if raiz is None or not (raiz / "historias-funcionales.json").is_file():
        raise ValueError("Los recorridos funcionales requieren --cerebro con historias publicadas en 00.")
    catalogo = read_json(raiz / "historias-funcionales.json")
    carpeta = salida / "fuentes"
    carpeta.mkdir(exist_ok=True)
    paquete = {"version": 2, "historias": {}, "criterios": {}, "recorridos": {}}
    pendientes = deque()
    orden = dict.fromkeys([*encargo.get("recorridos_priorizados", []), *vinculados])
    docs = {}
    for key in orden:
        if key not in vinculados:
            continue
        pedido = vinculados[key]
        slug, historia, ids = seleccionar(catalogo, pedido["historia_funcional"], pedido.get("criterios_funcionales", ()))
        paquete["historias"][slug] = {
            campo: historia[campo] for campo in ("titulo", "actor", "objetivo", "valor", "ruta")
        }
        paquete["recorridos"][key] = {"historia": slug, "criterios": {
            item: None for item in ids
        }}
        pendientes.append((key, slug, deque(ids)))
        if slug not in docs:
            path = raiz / "corpus" / historia["ruta"]
            docs[slug] = (huella(path), path.read_text(encoding="utf-8").splitlines())
    if caracteres(paquete) + caracteres([]) > presupuesto:
        raise ValueError("El alcance funcional supera el presupuesto. Agrupá el encargo en lotes más chicos.")
    extractos = []
    caracteres_texto = 0
    while pendientes:
        key, slug, ids = pendientes.popleft()
        item = ids.popleft()
        if ids:
            pendientes.append((key, slug, ids))
        historia = catalogo["historias"][slug]
        criterio = historia["criterios"][item]
        ref = f"{slug}/{item}"
        seccion = paquete["recorridos"][key]["criterios"]
        if ref in paquete["criterios"]:
            # true ocupa los mismos cuatro caracteres que null en JSON.
            seccion[item] = True
            continue
        row = {
            "estado": criterio["estado"], "sha256": criterio["sha256"],
            "linea": criterio["linea_esperado"],
        }
        if criterio.get("pregunta"):
            row["pregunta"] = criterio["pregunta"]
        paquete["criterios"][ref] = row
        seccion[item] = True
        inicio, fin = criterio["rango"]
        nombre = f"R-{slug}-{inicio}.txt"
        digest, lineas = docs[slug]
        texto = "\n".join(lineas[inicio - 1:fin]) + "\n"
        extractos.append({
            "archivo": nombre, "original": historia["ruta"], "sha256_original": digest,
            "desde": inicio, "hasta": fin, "origen": "criterio_funcional",
        })
        espacio = caracteres(paquete) + caracteres(extractos) + caracteres_texto + len(texto)
        if espacio > presupuesto:
            seccion[item] = None
            del paquete["criterios"][ref]
            extractos.pop()
            continue
        (carpeta / nombre).write_text(texto, encoding="utf-8")
        caracteres_texto += len(texto)
    return paquete, extractos, caracteres(paquete) + caracteres(extractos) + caracteres_texto


def criterio_recuperado(funcional, recorrido, item):
    valor = recorrido["criterios"][item]
    if valor is None:
        return {"estado": "sin-contexto"}
    if valor is True:
        dato = funcional["criterios"][f"{recorrido['historia']}/{item}"]
        linea = dato["linea"]
        return {
            **{k: v for k, v in dato.items() if k != "linea"},
            "fuente": {"path": funcional["historias"][recorrido["historia"]]["ruta"],
                       "start": linea, "end": linea, "locator": "**Entonces**"},
        }
    return valor


def reglas_funcionales(analisis, carpeta):
    funcional = analisis.get("funcional", {})
    reglas = {}
    verificados = {}
    for key, row in funcional.get("recorridos", {}).items():
        historia = funcional["historias"][row["historia"]]
        criterios = {}
        for item in row["criterios"]:
            criterio = criterio_recuperado(funcional, row, item)
            if fuente := criterio.get("fuente"):
                ref = (row["historia"], item)
                if ref not in verificados:
                    verificados[ref] = citar(fuente, analisis["extractos"], carpeta)
                criterio = {**criterio, "cita": verificados[ref]}
            criterios[item] = criterio
        aprobados = [c for c in criterios.values() if c["estado"] == "aprobado"]
        reglas[key] = {
            "estado": "documentada" if aprobados else "pendiente",
            "detalle": f"{historia['titulo']}. Como {historia['actor']}, quiero {historia['objetivo']} para {historia['valor']}.",
            "funcional": {"historia": row["historia"], "criterios": criterios},
            "citas": [c["cita"] for c in aprobados],
        }
    return reglas
