"""Contrato único del CSV de QA usado para importar en Azure Test Plans."""

import argparse
import csv
import json
from pathlib import Path

# Cada par conserva la columna visible y la clave de su valor. El orden define el CSV.
COLUMNAS = (
    ("ID", "id"),
    ("Work Item Type", "work_item_type"),
    ("Title", "titulo"),
    ("Area Path", "area"),
    ("Assigned To", "assigned_to"),
    ("State", "state"),
    ("Type of Test Case", "test_case_type"),
    ("Type of Component", "component_type"),
    ("Type", "type"),
    ("Test Step", "paso"),
    ("Step Action", "accion"),
    ("Step Expected", "esperado"),
)
ESTADOS = ("Design", "Pending Revision", "Revision Observed", "Ready for Test", "Automated", "Deprecated")
TIPOS_CASO = ("Positive", "Negative")
TIPOS_COMPONENTE = ("API", "Interfaz Gráfica", "Proceso Batch", "Reporte", "Stored Procedure")
TIPOS = (
    "Batch", "Concurrency", "Configuration", "Functional", "Integration", "Interface",
    "Recuperation", "Sanity/Smoke", "Stress/Load", "Volume",
)
ESTADO_INICIAL = "Pending Revision"
TIPO_INICIAL = "Functional"
CODIFICACION = "utf-8-sig"
LIMITE_TITULO = 128


def celda(valor):
    # Conserva los saltos internos y evita fórmulas al abrir el CSV en una planilla.
    if isinstance(valor, str) and valor.lstrip().startswith(("=", "+", "-", "@")):
        return "'" + valor
    return valor


def texto(valor, campo, *, admite_vacio=False):
    if not isinstance(valor, str) or (not admite_vacio and not valor.strip()):
        raise ValueError(f"Indicá un valor de texto para {campo}.")
    return valor.strip()


def opcion(valor, campo, opciones):
    if valor not in opciones:
        raise ValueError(f"{campo} inválido. Valores permitidos: {', '.join(opciones)}.")
    return valor


def filas(casos, area, *, assigned_to="", state=ESTADO_INICIAL, clasificacion_requerida=True):
    area = texto(area, "Area Path")
    assigned_to = texto(assigned_to, "Assigned To", admite_vacio=True)
    state = opcion(state, "State", ESTADOS)
    titulos, ids = set(), set()
    for caso in casos:
        meta = caso.get("azure", {})
        contexto = f"{caso['id']} / "
        titulo = caso["title"].strip()
        titulo_csv = celda(titulo)
        if not titulo or titulo_csv.casefold() in titulos or len(titulo_csv) > LIMITE_TITULO:
            raise ValueError(f"Título de Azure inválido o duplicado en {caso['id']}.")
        titulos.add(titulo_csv.casefold())
        identificador = meta.get("work_item_id", "")
        if identificador != "":
            if type(identificador) is not int or identificador < 1 or identificador in ids:
                raise ValueError(f"ID de Azure inválido o duplicado en {caso['id']}.")
            ids.add(identificador)

        pares = list(zip(caso["steps"], caso["step_expected"], strict=True))
        if caso["preconditions"]:
            precondiciones = "\n".join(f"- {linea}" for linea in caso["preconditions"])
            pares.insert(0, ("Precondiciones:\n" + precondiciones, ""))
        fijos = {
            "id": identificador,
            "work_item_type": "Test Case",
            "titulo": titulo,
            "area": texto(meta.get("area", area), contexto + "Area Path"),
            "assigned_to": texto(
                meta.get("assigned_to", assigned_to), contexto + "Assigned To", admite_vacio=True
            ),
            "state": opcion(meta.get("state", state), contexto + "State", ESTADOS),
            "test_case_type": "",
            "component_type": "",
            "type": opcion(meta.get("type", TIPO_INICIAL), contexto + "Type", TIPOS),
        }
        if clasificacion_requerida or "test_case_type" in meta:
            fijos["test_case_type"] = opcion(
                meta.get("test_case_type"), contexto + "Type of Test Case", TIPOS_CASO
            )
        if clasificacion_requerida or "component_type" in meta:
            componente = meta.get("component_type")
            # Los diseños anteriores a este contrato identificaban la UI como Web.
            if componente == "Web":
                componente = "Interfaz Gráfica"
            fijos["component_type"] = opcion(
                componente, contexto + "Type of Component", TIPOS_COMPONENTE
            )
        for numero, (accion, esperado) in enumerate(pares, 1):
            valores = {**fijos, "paso": numero, "accion": accion, "esperado": esperado}
            yield [celda(valores[k]) for _, k in COLUMNAS]


def exportar(casos, area, ruta, *, assigned_to="", state=ESTADO_INICIAL, clasificacion_requerida=True):
    registros = list(filas(
        casos, area, assigned_to=assigned_to, state=state,
        clasificacion_requerida=clasificacion_requerida,
    ))
    with Path(ruta).open("x", encoding=CODIFICACION, newline="") as stream:
        writer = csv.writer(stream, delimiter=",", lineterminator="\r\n")
        writer.writerow([titulo for titulo, _ in COLUMNAS])
        writer.writerows(registros)
    return len(registros)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--casos", required=True, type=Path)
    parser.add_argument("--area-qa", required=True)
    parser.add_argument("--assigned-to", default="", help="Responsable del diseño de los casos")
    parser.add_argument("--state", choices=ESTADOS, default=ESTADO_INICIAL)
    parser.add_argument("--salida", required=True, type=Path)
    args = parser.parse_args()
    try:
        casos = json.loads(args.casos.read_text(encoding="utf-8-sig"))
        exportar(casos, args.area_qa, args.salida, assigned_to=args.assigned_to, state=args.state)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(2, f"{error}\n")
    print(args.salida)


if __name__ == "__main__":
    main()
