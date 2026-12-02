"""Exporta el diseño de casos al CSV de Azure Test Plans."""

from exportar_azure import exportar
from session import ROOT, load, run_id

AZURE = ROOT / "azure"


def adaptar_caso(case):
    """Completa los campos que no exigía el registro anterior de sesiones."""
    azure = dict(case.get("azure", {}))
    if case["level"].casefold() == "api":
        azure.setdefault("component_type", "API")
    expected = case.get("step_expected")
    if expected is None:
        expected = [""] * (len(case["steps"]) - 1) + [case["expected"]]
    return {**case, "azure": azure, "step_expected": expected}


def export_azure(args):
    run, _, events = load(args.run)
    cases = [event for event in events if event["kind"] == "case"]
    if not cases:
        raise ValueError("Registrá al menos un caso antes de exportar a Azure.")
    if getattr(args, "case", None):
        keys = set(args.case)
        missing = keys - {c["id"] for c in cases}
        if missing:
            raise ValueError(f"Casos desconocidos: {', '.join(sorted(missing))}")
        cases = [c for c in cases if c["id"] in keys]
    target = AZURE / f"{run_id(args.name or run.name)}.csv"
    if AZURE.is_symlink():
        raise ValueError("azure debe ser una carpeta local a la etapa 03.")
    if target.exists() or target.is_symlink():
        raise ValueError("El CSV ya existe. Usá --name para exportar una revisión.")
    AZURE.mkdir(exist_ok=True)
    exportar(
        (adaptar_caso(case) for case in cases), args.area, target,
        assigned_to=args.assigned_to, state=args.state, clasificacion_requerida=False,
    )
    print(target)
