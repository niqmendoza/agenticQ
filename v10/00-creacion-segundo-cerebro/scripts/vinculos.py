"""Publicar el contrato técnico de un caso funcional sin el perfil del entorno."""

import json

from contrato_funcional import huella_datos
from fichas import comprobar_fuente, texto
from higiene import sanear
from perfil_qc import id_qc
from soporte import read_json, write_json


def publicar_vinculos(entradas, salida, mapa, db, casos_previos):
    catalogo = read_json(salida / "historias-funcionales.json")["historias"]
    vinculos = {}
    cache = {}
    for entrada in entradas:
        filas = read_json(entrada)
        if not isinstance(filas, list):
            raise ValueError("Los vínculos de ejecución requieren una lista.")
        for fila in filas:
            if not isinstance(fila, dict) or fila.keys() != {
                "id", "historia", "criterio", "controles", "fixture", "ejecucion", "evidencia",
            }:
                raise ValueError("El vínculo requiere ID, historia, criterio, controles, fixture, ejecución y evidencia.")
            key = id_qc(fila["id"], "vínculo de ejecución")
            slug, item = id_qc(fila["historia"], "historia"), id_qc(fila["criterio"], "criterio")
            criterio = catalogo.get(slug, {}).get("criterios", {}).get(item)
            if key in vinculos or not criterio or criterio["estado"] != "aprobado":
                raise ValueError(f"{key}: el vínculo debe ser único y referir a un criterio aprobado.")
            if sanear(json.dumps(fila, ensure_ascii=False, indent=2))[1]:
                raise ValueError(f"{key}: el vínculo debe contener referencias técnicas sin valores sensibles.")
            ejecucion = fila["ejecucion"]
            if not isinstance(ejecucion, dict) or not {"browser_path", "browser_steps", "criteria"} <= ejecucion.keys() or ejecucion.keys() - {
                "browser_path", "browser_steps", "criteria", "browser_setup", "browser_preconditions", "browser_session",
            }:
                raise ValueError(f"{key}: falta la definición Playwright o incluye campos ajenos a la ejecución.")
            # La etapa 02 valida las acciones, las verificaciones y el perfil con el runner.
            controles, fixture = fila["controles"], fila["fixture"]
            if not isinstance(controles, dict) or not all(
                isinstance(k, str) and k.isidentifier() and texto(v, 500, "selector") for k, v in controles.items()
            ):
                raise ValueError(f"{key}: declarale al vínculo los controles de la UI.")
            if not isinstance(fixture, dict) or fixture.keys() != {"id", "precondiciones"} or not isinstance(fixture["precondiciones"], list):
                raise ValueError(f"{key}: especificá el ID de la fixture y las precondiciones sintéticas.")
            id_qc(fixture["id"], "fixture")
            for condicion in fixture["precondiciones"]:
                texto(condicion, 480, "precondición de la fixture")
            refs = fila["evidencia"]
            if not isinstance(refs, list) or not 1 <= len(refs) <= 8:
                raise ValueError(f"{key}: citá de uno a ocho rangos del repositorio del commit.")
            datos = {
                **fila, "commit": mapa["commit"], "criterio_sha256": criterio["sha256"],
                "evidencia": [comprobar_fuente(ref, db, cache) for ref in refs],
            }
            vinculos[key] = {**datos, "sha256": huella_datos(datos)}
    write_json(salida / "vinculos-ejecucion.json", vinculos)
    revision = {}
    if casos_previos:
        previos = read_json(casos_previos / "trazabilidad-funcional.json").get("vinculos", {})
        revision = {caso: v["id"] for caso, v in previos.items()
                    if vinculos.get(v["id"], {}).get("sha256") != v["sha256"]}
        informe = salida / "cambios-funcionales.json"
        write_json(informe, {**read_json(informe), "vinculos_a_revisar": revision})
    return len(vinculos), len(revision)
