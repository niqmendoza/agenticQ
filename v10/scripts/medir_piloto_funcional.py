"""Comparar dos paquetes del harness con los mismos insumos y sin ejecutar la aplicación."""

import argparse
import hashlib
import json
from pathlib import Path
from shutil import copytree
from statistics import median
import subprocess
import sys
from tempfile import TemporaryDirectory
from time import perf_counter
from zipfile import ZipFile


CREACION = "00-creacion-segundo-cerebro"
ANALISIS = "01-analisis"
DISENO = "02-casos"


def leer(path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def correr(root, etapa, script, identificador, opciones, codigos=(0, 3)):
    cmd = [sys.executable, str(root / etapa / "scripts" / f"{script}.py"),
           "procesar", "--id", identificador, *map(str, opciones)]
    inicio = perf_counter()
    resultado = subprocess.run(cmd, capture_output=True, text=True, cwd=root)
    duracion = perf_counter() - inicio
    if resultado.returncode not in codigos:
        raise ValueError(f"{identificador} ({resultado.returncode}): {resultado.stderr.strip()}")
    entrega = root / etapa / "salidas" / identificador
    log = leer(next((root / etapa / "logs" / identificador).glob("*/resumen.json")))
    return entrega, {
        "codigo": resultado.returncode, "milisegundos": round(duracion * 1000, 3),
        **({"error": log["error"]} if log.get("error") else {}),
    }, log


def medir(root, rutas, rangos, ronda, nuevo, presupuesto):
    prefijo = f"ronda-{ronda}"
    mapa, tiempos_mapa, _ = correr(root, CREACION, "mapear", prefijo + "-mapa", ["--perfil", rutas["perfil"]])
    manifiesto = ["--fuentes", rutas["fuentes"], "--max-chars", presupuesto]
    paquetes = []
    cantidad_fragmentos = 0
    for i, lote in enumerate([rangos] if nuevo else [[rango] for rango in rangos], 1):
        argumentos = [campo for rango in lote for campo in ("--rango", *rango)]
        carpeta, lapso, _ = correr(root, CREACION, "recuperar_funcional", f"{prefijo}-rango-{i}",
                                   [*manifiesto, *argumentos], (0,))
        contexto = carpeta / "contexto-funcional.json"
        contenido = leer(contexto)
        cantidad_fragmentos += len(contenido["fragmentos"]) if "fragmentos" in contenido else 1
        paquetes.append({**lapso, "caracteres": len(contexto.read_text(encoding="utf-8"))})
    opciones = ["--mapa", mapa, "--taxonomia", rutas["taxonomia"], "--revision", rutas["revision"],
                "--fichas-qc", rutas["fichas_qc"], "--historias", rutas["historias"],
                "--fuentes-funcionales", rutas["fuentes"]]
    if nuevo:
        opciones += ["--vinculos", rutas["vinculos"]]
    cerebro, publicar, _ = correr(root, CREACION, "publicar", prefijo + "-publicar", opciones)
    consultas = {}
    entregas = {"cerebro": cerebro}
    for nombre in ("encargo", "encargo_compartido"):
        analisis, tiempo, log = correr(
            root, ANALISIS, "analizar", prefijo + "-" + nombre,
            ["--cerebro", cerebro, "--encargo", rutas[nombre], "--max-chars", presupuesto, "--cerrar-funcional"],
        )
        consultas[nombre] = {
            **tiempo, "criterios_solicitados": log["criterios_solicitados"],
            "criterios_recuperados": log["criterios_con_contexto"], "extractos": log["extractos"],
            "caracteres_contexto": log["caracteres_contexto_funcional"],
        }
        entregas[nombre] = analisis
    casos, diseno, _ = correr(root, DISENO, "preparar", prefijo + "-diseno",
                             ["--analisis", entregas["encargo"], "--diseno", rutas["diseno"]], (0, 2, 3))
    if casos.is_dir():
        entregas["casos"] = casos
    datos_casos = leer(casos / "casos.json") if casos.is_dir() else []
    manifiesto_publicado = leer(cerebro / "manifiesto.json")
    if manifiesto_publicado["commit"] != rutas["commit"]:
        raise ValueError("El commit publicado difiere del commit fijado en la comparación.")
    return {
        "00_mapa": tiempos_mapa,
        "00_fuentes": {
            "invocaciones": len(paquetes), "fragmentos": cantidad_fragmentos,
            "caracteres_contexto": sum(p["caracteres"] for p in paquetes),
            "milisegundos": round(sum(p["milisegundos"] for p in paquetes), 3),
        },
        "00_publicacion": {
            **publicar, "historias": manifiesto_publicado["funcional"]["historias"],
            "criterios": manifiesto_publicado["funcional"]["criterios"],
        },
        "01_consumo": consultas,
        "02_diseno": {
            **diseno, "casos_publicados": len(datos_casos),
            "casos_con_vinculo": sum("vinculo_sha256" in c for c in datos_casos),
        },
    }, entregas


def medianas(rondas):
    resultado = {}
    for campo, valor in rondas[0].items():
        if isinstance(valor, dict):
            resultado[campo] = medianas([r[campo] for r in rondas])
        elif type(valor) in (int, float) and campo != "codigo":
            resultado[campo] = median(r[campo] for r in rondas)
    return resultado


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--antes", type=Path, required=True)
    parser.add_argument("--despues", type=Path, required=True)
    parser.add_argument("--insumos", type=Path, required=True)
    parser.add_argument("--salida", type=Path, required=True)
    parser.add_argument("--repeticiones", type=int, default=3)
    parser.add_argument("--antes-actualizado", action="store_true",
                        help="La referencia ya admite lotes de fuentes y vínculos técnicos.")
    args = parser.parse_args()
    try:
        insumos = leer(args.insumos)
        if not 1 <= args.repeticiones <= 20 or args.salida.exists():
            raise ValueError("Usá entre 1 y 20 repeticiones y una salida nueva.")
        base = args.insumos.resolve().parent
        rutas = {key: (base / insumos[key]).resolve() for key in (
            "perfil", "fuentes", "taxonomia", "revision", "fichas_qc", "historias",
            "vinculos", "encargo", "encargo_compartido", "diseno",
        )}
        huellas_insumos = {key: sha256(path) for key, path in rutas.items()}
        rutas["commit"] = insumos["commit"]
        rangos = insumos["rangos"]
        if len(rangos) < 2 or any(len(rango) != 3 for rango in rangos):
            raise ValueError("La comparación requiere al menos dos rangos del manifiesto funcional.")
        presupuesto = insumos.get("presupuesto_caracteres", 16000)
        paquetes = {"antes": args.antes.resolve(), "despues": args.despues.resolve()}
        huellas_paquetes = {lado: sha256(path) for lado, path in paquetes.items()}
        series = {lado: [] for lado in paquetes}
        with TemporaryDirectory() as temporal:
            base_trabajo = Path(temporal)
            ultimas = {}
            for index in range(args.repeticiones):
                # Alterna qué paquete se beneficia de la primera lectura de archivos de cada vuelta.
                lados = list(paquetes) if index % 2 == 0 else list(reversed(paquetes))
                for lado in lados:
                    trabajo = base_trabajo / f"{lado}-{index}"
                    with ZipFile(paquetes[lado]) as zipfile:
                        zipfile.extractall(trabajo)
                    fila, salidas = medir(
                        trabajo / "v10", rutas, rangos, index + 1,
                        lado == "despues" or args.antes_actualizado, presupuesto,
                    )
                    series[lado].append(fila)
                    ultimas[lado] = salidas
            informe = {
                "commit": rutas["commit"], "repeticiones": args.repeticiones,
                "antes_actualizado": args.antes_actualizado,
                "presupuesto_caracteres": presupuesto, "python": sys.version.split()[0],
                "paquetes_sha256": huellas_paquetes, "insumos_sha256": huellas_insumos,
                "tokens_nativos": None,
                "rondas": series, "medianas": {lado: medianas(filas) for lado, filas in series.items()},
            }
            args.salida.mkdir(parents=True)
            for lado, salidas in ultimas.items():
                for categoria, entrega in salidas.items():
                    copytree(entrega, args.salida / lado / categoria)
            (args.salida / "medicion.json").write_text(
                json.dumps(informe, ensure_ascii=False, indent=2) + "\n", encoding="utf-8",
            )
    except (ValueError, OSError, KeyError) as error:
        parser.exit(2, f"{error}\n")
    print(args.salida / "medicion.json")


if __name__ == "__main__":
    main()
