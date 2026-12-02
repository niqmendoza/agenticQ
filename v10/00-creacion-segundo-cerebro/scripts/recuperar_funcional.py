"""Preparar fragmentos funcionales antes de publicar o recuperar una historia publicada."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from contrato_funcional import caracteres, seleccionar
from soporte import abrir, principal, read_json, write_json

from funcional import cargar_fuentes, fragmento


def opciones(parser):
    modo = parser.add_mutually_exclusive_group(required=True)
    modo.add_argument("--cerebro", type=Path)
    modo.add_argument("--fuentes", type=Path, help="Manifiesto de insumos de negocio.")
    parser.add_argument("--historia", help="ID, título o alias del recorrido publicado.")
    parser.add_argument("--criterio", action="append", default=[])
    parser.add_argument("--con-fuentes", action="store_true", help="Adjuntar los fragmentos originales de los criterios seleccionados.")
    parser.add_argument("--rango", nargs=3, action="append", metavar=("FUENTE", "DESDE", "HASTA"),
                        help="Rango de una fuente. Se puede repetir.")
    parser.add_argument("--max-chars", type=int, default=8000)


def operar(args, salida, logs, resumen):
    """Entregar un contexto funcional citable y acotado."""
    if not 800 <= args.max_chars <= 30000:
        raise ValueError("Usá entre 800 y 30000 caracteres de contexto.")
    if args.fuentes:
        if args.historia or args.criterio or args.con_fuentes:
            raise ValueError("Con --fuentes consultá el inventario o un --rango.")
        fuentes = cargar_fuentes(args.fuentes)
        datos = {"documentos": {
            key: {**{k: v for k, v in fuente.items() if k != "lineas"}, "lineas": len(fuente["lineas"])}
            for key, fuente in fuentes.items()
        }}
        if args.rango:
            rangos = dict.fromkeys((nombre, int(inicio), int(fin)) for nombre, inicio, fin in args.rango)
            for nombre, _, _ in rangos:
                if nombre not in fuentes:
                    raise ValueError(f"Fuente funcional desconocida: {nombre}.")
            extraidos = [fragmento(fuentes[nombre], inicio, fin) for nombre, inicio, fin in rangos]
            if len(args.rango) == 1:
                datos["fragmento"] = extraidos[0]
            else:
                datos["documentos"] = {nombre: datos["documentos"][nombre] for nombre, _, _ in rangos}
                datos["fragmentos"] = {f"{f['fuente']}:{f['desde']}-{f['hasta']}": f for f in extraidos}
            resumen.update(rangos_solicitados=len(args.rango), rangos_publicados=len(extraidos))
    else:
        if not args.historia or args.rango:
            raise ValueError("Con --cerebro indicá --historia y, si corresponde, --criterio.")
        abrir(args.cerebro, "00-creacion-segundo-cerebro", requiere="historias-funcionales.json")
        catalogo = read_json(args.cerebro / "historias-funcionales.json")
        key, historia, ids = seleccionar(catalogo, args.historia, args.criterio)
        datos = {
            "id": key, **{campo: historia[campo] for campo in ("titulo", "actor", "objetivo", "valor", "ruta")},
            "criterios": {id_criterio: historia["criterios"][id_criterio] for id_criterio in ids},
        }
        if args.con_fuentes:
            fuentes = read_json(args.cerebro / "fuentes-funcionales.json")
            refs = [ref for c in datos["criterios"].values()
                    for ref in c["referencias"] + c.get("observacion", {}).get("referencias", [])]
            datos["fragmentos"] = {ref["fragmento"]: fuentes["fragmentos"][ref["fragmento"]] for ref in refs}
            datos["documentos"] = {ref["fuente"]: fuentes["documentos"][ref["fuente"]] for ref in refs}
    if caracteres(datos) > args.max_chars:
        raise ValueError("El contexto supera el presupuesto. Seleccioná menos criterios o un rango más breve.")
    write_json(salida / "contexto-funcional.json", datos)
    resumen.update(operacion="recuperar-funcional", caracteres_contexto=caracteres(datos),
                   presupuesto_caracteres=args.max_chars)
    return 0


if __name__ == "__main__":
    principal(__file__, opciones, operar)
