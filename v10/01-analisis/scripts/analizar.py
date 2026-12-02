"""Recuperar evidencia documental acotada para los recorridos solicitados."""

import shutil
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from soporte import (
    abrir,
    CitaInvalida,
    exigir_citas,
    citar,
    huella,
    paquete_documental,
    principal,
    read_json,
    write_json,
)

from alcance import normalizar
from analisis_funcional import criterio_recuperado, recuperar_funcional, reglas_funcionales
from brain import Budget, checked, session_load, show

MINIMO_MOTOR = 2000


def opciones(parser):
    parser.add_argument("--encargo", type=Path)
    parser.add_argument("--corpus", type=Path)
    parser.add_argument("--cerebro", type=Path, help="Entrega completa publicada por la etapa 00.")
    parser.add_argument("--validar-encargo", action="store_true")
    parser.add_argument("--indice", type=Path, help="indice.sqlite de una recuperación conservada")
    parser.add_argument(
        "--agregar-rango", nargs=3, action="append",
        metavar=("ARCHIVO", "DESDE", "HASTA"),
        help="Incorporar un rango citable a partir del índice y la entrega indicados",
    )
    parser.add_argument(
        "--base",
        type=Path,
        help="Recuperación anterior, para cerrar el análisis sin reindexar",
    )
    parser.add_argument(
        "--revision",
        type=Path,
        help="Reglas y dudas por recorrido derivadas de los extractos",
    )
    parser.add_argument("--max-chars", type=int, default=16000)
    parser.add_argument("--cerrar-funcional", action="store_true", help="Cerrar reglas con los criterios ya publicados.")
    parser.add_argument(
        "--conservar-indice",
        action="store_true",
        help="Guardar índice y sesión en logs para consultas puntuales posteriores",
    )


def recuperar(args, salida, logs, resumen):
    """Indexar el segundo cerebro y preparar extractos citables."""
    encargo = normalizar(read_json(args.encargo))
    recorridos = encargo["recorridos"]
    ids = [r["id"] for r in recorridos]
    if args.max_chars < 3000:
        raise ValueError("Usá al menos 3000 caracteres para el contexto.")
    consultas = list(dict.fromkeys(
        r.get("consulta", r["objetivo"]) for r in recorridos if "historia_funcional" not in r
    ))
    if len(consultas) > 20:
        raise ValueError("Agrupá las consultas del encargo en hasta 20 búsquedas.")
    write_json(salida / "encargo.json", encargo)
    raiz, origen = None, None
    corpus = args.corpus
    if args.cerebro:
        raiz = args.cerebro.resolve()
        abrir(raiz, "00-creacion-segundo-cerebro", requiere="manifiesto.json")
        manifiesto = read_json(raiz / "manifiesto.json")
        if (
            manifiesto.get("schema") != "agentic-qc/cerebro-1" or manifiesto.get("corpus") != "corpus"
            or not (manifiesto.get("hechos") or manifiesto.get("funcional"))
        ):
            raise ValueError("El segundo cerebro de la etapa 00 requiere conceptos o historias publicados.")
        corpus = raiz / "corpus"
        origen = {
            "commit": manifiesto["commit"], "app": manifiesto["app"],
            "pendientes": manifiesto["pendientes"], "entrega_sha256": huella(raiz / "entrega.json"),
            **({"okf_version": manifiesto["okf_version"]} if "okf_version" in manifiesto else {}),
        }
        resumen["cerebro_origen"] = origen
    if not corpus.is_dir() or salida.resolve().is_relative_to(corpus.resolve()):
        raise ValueError("El corpus debe existir y estar separado de las salidas de V10.")
    funcional, exactos, costo = recuperar_funcional(raiz, encargo, salida, args.max_chars)
    disponible = args.max_chars - costo
    datos = {"revision": origen["entrega_sha256"] if origen else None, "queries": [],
             "passages": [], "pending": [], "pending_total": 0}
    if (consultas and disponible >= MINIMO_MOTOR) or args.conservar_indice:
        datos = paquete_documental(
            corpus, consultas if disponible >= MINIMO_MOTOR else [], disponible, logs,
            conservar_indice=args.conservar_indice,
        )
    if consultas and disponible < MINIMO_MOTOR:
        datos["pending"] = [{"consulta": consulta, "causa": "presupuesto_funcional"} for consulta in consultas]
        datos["pending_total"] = len(consultas)
    if args.conservar_indice:
        resumen["navegacion"] = str(logs / "navegacion")
    extractos = exactos + guardar_extractos(datos, salida)
    analisis = {
        "revision": datos["revision"],
        "consultas": datos["queries"],
        "extractos": extractos,
        "pendientes": datos["pending"],
        "total_pendientes_motor": datos["pending_total"],
        **({"cerebro_origen": origen} if origen else {}),
        **({"funcional": funcional} if funcional else {}),
    }
    write_json(salida / "analisis.json", analisis)
    resumen.update(
        encargo_sha256=huella(args.encargo),
        recorridos=ids,
        revision=datos["revision"],
        extractos=len(extractos),
        caracteres_extractos=sum(
            len((salida / "fuentes" / e["archivo"]).read_text(encoding="utf-8")) for e in extractos
        ),
        presupuesto_caracteres=args.max_chars,
    )
    if funcional:
        estados = [
            criterio_recuperado(funcional, r, item)["estado"]
            for r in funcional["recorridos"].values() for item in r["criterios"]
        ]
        resumen.update(recorridos_funcionales=len(funcional["recorridos"]), criterios_solicitados=len(estados),
                       criterios_con_contexto=len(estados) - estados.count("sin-contexto"),
                       criterios_aprobados=estados.count("aprobado"), caracteres_contexto_funcional=costo)
        origen_vinculos = raiz / "vinculos-ejecucion.json"
        if origen_vinculos.is_file():
            aprobados_frontend = set()
            for recorrido in recorridos:
                dato = funcional["recorridos"].get(recorrido["id"])
                if dato and recorrido["superficie"] == "frontend":
                    aprobados_frontend.update(
                        f"{dato['historia']}/{item}" for item in dato["criterios"]
                        if criterio_recuperado(funcional, dato, item)["estado"] == "aprobado"
                    )
            vinculos = {k: v for k, v in read_json(origen_vinculos).items()
                        if f"{v['historia']}/{v['criterio']}" in aprobados_frontend}
            write_json(salida / "vinculos-ejecucion.json", vinculos)
            resumen["vinculos_disponibles"] = len(vinculos)
    return 0 if extractos else 3


def guardar_extractos(datos, salida):
    fuentes = salida / "fuentes"
    fuentes.mkdir(exist_ok=True)
    extractos = []
    for p in datos["passages"]:
        fuente = datos["sources"][p["source"]]
        nombre = f"{p['source']}-{p['start']}-{p['end']}.txt"
        texto = "\n".join(linea.partition("|")[2] for linea in p["text"].split("\n"))
        (fuentes / nombre).write_text(texto + "\n", encoding="utf-8")
        extractos.append(
            {
                "archivo": nombre,
                "original": fuente["path"],
                "sha256_original": fuente["sha256"],
                "desde": p["start"],
                "hasta": p["end"],
            }
        )
    return extractos


def ampliar(args, salida, logs, resumen):
    if not args.indice.is_file():
        raise ValueError("No se encontró el índice conservado.")
    try:
        conexion, config, _ = checked(args.indice)
    except sqlite3.Error:
        raise ValueError("El índice conservado no es válido.") from None
    try:
        analisis = read_json(salida / "analisis.json")
        if analisis["revision"] != config["revision"]:
            raise ValueError("El índice pertenece a otra revisión del corpus.")
        entrega = {e["archivo"]: e for e in analisis["extractos"]}
        for ruta, primero, ultimo in args.agregar_rango:
            inicio, fin = int(primero), int(ultimo)
            if inicio < 1 or fin < inicio or fin - inicio >= 200:
                raise ValueError("Cada rango debe tener entre 1 y 200 líneas.")
            sesion = session_load(None, config["revision"])
            datos = show(conexion, config, sesion, ruta, inicio, fin, 200, Budget(args.max_chars))
            if datos.get("beyond_eof") or not datos.get("range_complete"):
                raise ValueError("El rango excede el documento o el presupuesto. Acotalo y reintentá.")
            for extracto in guardar_extractos(datos, salida):
                entrega[extracto["archivo"]] = extracto
        analisis["extractos"] = list(entrega.values())
        write_json(salida / "analisis.json", analisis)
        write_json(logs / "rangos.json", args.agregar_rango)
        resumen["rangos_agregados"] = len(args.agregar_rango)
    finally:
        conexion.close()


def operar(args, salida, logs, resumen):
    """Consultar fuentes y cerrar el análisis de cada recorrido con una regla o una duda."""
    if args.validar_encargo:
        if not args.encargo or any((args.base, args.corpus, args.cerebro, args.revision, args.indice, args.agregar_rango, args.cerrar_funcional)):
            raise ValueError("Con --validar-encargo indicá únicamente --encargo.")
        encargo = normalizar(read_json(args.encargo))
        write_json(salida / "encargo.json", encargo)
        resumen.update(fase="encargo validado", app_id=encargo["app_id"], superficies=encargo["superficies"])
        return 0
    if bool(args.indice) != bool(args.agregar_rango) or (args.indice and not args.base):
        raise ValueError("Para agregar rangos indicá --base, --indice y --agregar-rango.")
    if args.base:
        if args.encargo or args.corpus or args.cerebro or args.conservar_indice or not (args.revision or args.agregar_rango or args.cerrar_funcional):
            raise ValueError("Con --base indicá --revision, rangos adicionales o ambos.")
        abrir(args.base, "01-analisis")
        for nombre in ("encargo.json", "analisis.json"):
            shutil.copyfile(args.base / nombre, salida / nombre)
        if (args.base / "vinculos-ejecucion.json").is_file():
            shutil.copyfile(args.base / "vinculos-ejecucion.json", salida / "vinculos-ejecucion.json")
        shutil.copytree(args.base / "fuentes", salida / "fuentes")
        resumen["base_sha256"] = huella(args.base / "entrega.json")
        if args.agregar_rango:
            ampliar(args, salida, logs, resumen)
    else:
        if not args.encargo or bool(args.corpus) == bool(args.cerebro):
            raise ValueError("Indicá --encargo y una de estas entradas: --cerebro o --corpus.")
        recuperar(args, salida, logs, resumen)
    if args.revision is None and not args.cerrar_funcional:
        resumen["fase"] = "contexto recuperado; falta revisar reglas"
        print("Contexto disponible. Cerrá la etapa con --base y --revision.")
        return 0 if read_json(salida / "analisis.json")["extractos"] else 3
    revision = read_json(args.revision) if args.revision else {}
    encargo = read_json(salida / "encargo.json")
    analisis = read_json(salida / "analisis.json")
    automaticas = reglas_funcionales(analisis, salida / "fuentes")
    if args.cerrar_funcional and not automaticas:
        raise ValueError("--cerrar-funcional requiere recorridos vinculados a historias.")
    if set(revision) != {r["id"] for r in encargo["recorridos"]} - automaticas.keys():
        raise ValueError("La revisión debe incluir únicamente todos los recorridos sin historia funcional.")
    errores = []
    for clave, regla in revision.items():
        if (
            regla["estado"] not in ("documentada", "pendiente")
            or not regla["detalle"].strip()
        ):
            raise ValueError(
                f"{clave}: indicá la regla funcional o la duda por resolver."
            )
        regla["citas"] = []
        if not isinstance(regla.get("fuentes"), list) or (
            regla["estado"] == "documentada" and not regla["fuentes"]
        ):
            errores.append({"recorrido": clave, **CitaInvalida("fuentes_ausentes", None).datos})
            continue
        for fuente in regla["fuentes"]:
            try:
                regla["citas"].append(citar(fuente, analisis["extractos"], salida / "fuentes"))
            except CitaInvalida as error:
                errores.append({"recorrido": clave, **error.datos})
    exigir_citas(errores, logs)
    reglas = {**revision, **automaticas}
    write_json(salida / "reglas.json", reglas)
    resumen.update(
        fase="análisis cerrado",
        **({"revision_sha256": huella(args.revision)} if args.revision else {}),
        reglas_pendientes=[k for k, r in reglas.items() if r["estado"] == "pendiente"],
    )
    resumen["criterios_pendientes"] = [
        f"{key}/{item}" for key, regla in automaticas.items()
        for item, criterio in regla["funcional"]["criterios"].items() if criterio["estado"] != "aprobado"
    ]
    return 3 if resumen["reglas_pendientes"] or resumen["criterios_pendientes"] else 0


if __name__ == "__main__":
    principal(__file__, opciones, operar)
