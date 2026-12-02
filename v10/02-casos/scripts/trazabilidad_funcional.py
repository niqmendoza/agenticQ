"""Vincular casos al esperado funcional aprobado y registrar su cobertura."""

from exportar_azure import celda
from contrato_funcional import huella_datos


def criterios_del_caso(caso, regla):
    funcional = regla.get("funcional")
    ids = caso.get("criterios_funcionales")
    if funcional is None:
        if ids is not None:
            raise ValueError(f"{caso['id']}: el recorrido no está vinculado a una historia funcional.")
        return {}
    if (
        not isinstance(ids, list) or not ids
        or not all(isinstance(item, str) and item for item in ids)
        or len(set(ids)) != len(ids)
    ):
        raise ValueError(f"{caso['id']}: indicá los criterios funcionales que cubre el caso.")
    resultado = {}
    for item in ids:
        criterio = funcional["criterios"].get(item)
        if criterio is None or criterio["estado"] != "aprobado":
            raise ValueError(f"{caso['id']}: el criterio {item} no está aprobado y disponible en el recorrido.")
        resultado[f"{funcional['historia']}/{item}"] = criterio
    return resultado


def incorporar_vinculo(caso, regla, paso, vinculos, perfil, commit):
    key = caso.get("vinculo_funcional")
    if key is None:
        return None
    vinculo = vinculos.get(key) if isinstance(key, str) else None
    if vinculo is None or paso["via"] != "playwright":
        raise ValueError(f"{caso['id']}: el vínculo no está disponible para este recorrido Playwright.")
    criterios = criterios_del_caso(caso, regla)
    criterio = criterios.get(f"{vinculo['historia']}/{vinculo['criterio']}")
    datos = {k: v for k, v in vinculo.items() if k != "sha256"}
    if (not criterio or vinculo["criterio_sha256"] != criterio["sha256"]
            or vinculo["commit"] != commit or huella_datos(datos) != vinculo["sha256"]):
        raise ValueError(f"{caso['id']}: el vínculo no corresponde al criterio aprobado o al commit del encargo.")
    controles = perfil.setdefault("browser_controls", {})
    for nombre, selector in vinculo["controles"].items():
        if controles.setdefault(nombre, selector) != selector:
            raise ValueError(f"{caso['id']}: el selector {nombre} difiere entre el vínculo y el perfil.")
    for campo, valor in {"browser_flow": "web_ui", **vinculo["ejecucion"]}.items():
        if caso.setdefault(campo, valor) != valor:
            raise ValueError(f"{caso['id']}: {campo} debe coincidir con el vínculo publicado.")
    caso["preconditions"] = list(dict.fromkeys([*caso["preconditions"], *vinculo["fixture"]["precondiciones"]]))
    caso["vinculo_sha256"] = vinculo["sha256"]
    return vinculo


def informe_funcional(app, reglas, casos, pendientes):
    por_criterio = {}
    vinculados = {}
    campos_csv = {}
    for caso in casos:
        criterios = criterios_del_caso(caso, reglas[caso["requirement"]])
        if criterios:
            vinculados[caso["id"]] = {key: c["sha256"] for key, c in criterios.items()}
            campos_csv[caso["id"]] = {"Title": celda(caso["title"].strip()),
                                     "ID": caso["azure"].get("work_item_id", "")}
            for item in caso["criterios_funcionales"]:
                por_criterio.setdefault((caso["requirement"], item), []).append(caso["id"])
    cobertura = {}
    for recorrido, regla in reglas.items():
        if "funcional" not in regla:
            continue
        historia = regla["funcional"]["historia"]
        for item, criterio in regla["funcional"]["criterios"].items():
            clave = f"{historia}/{item}"
            ids = por_criterio.get((recorrido, item), [])
            fila = {"recorrido": recorrido, "criterio": clave, "casos": ids, "estado": criterio["estado"]}
            if not ids:
                if criterio["estado"] == "sin-contexto":
                    fila["motivo"] = "El criterio quedó fuera del presupuesto de la etapa 01."
                else:
                    fila["motivo"] = (criterio.get("pregunta") or pendientes.get(recorrido, {}).get("motivo")
                                      or "Falta diseñar un caso que cubra el criterio.")
            cobertura[f"{recorrido}/{item}"] = fila
    return {
        "app": app, "criterios": cobertura, "casos": vinculados, "referencias_csv": campos_csv,
        "vinculos": {c["id"]: {"id": c["vinculo_funcional"], "sha256": c["vinculo_sha256"]}
                     for c in casos if "vinculo_sha256" in c},
    }
