"""Identificación y selección de los criterios publicados por la etapa 00."""

import hashlib
import json
import re
import unicodedata


def clave(valor):
    descompuesto = unicodedata.normalize("NFKD", valor.casefold())
    texto = "".join(c for c in descompuesto if not unicodedata.combining(c))
    return " ".join(re.findall(r"[^\W_]+", texto))


def huella_datos(datos):
    serializado = json.dumps(datos, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(serializado.encode("utf-8")).hexdigest()


def caracteres(datos):
    return len(json.dumps(datos, ensure_ascii=False, indent=2)) + 1


def seleccionar(catalogo, referencia, criterios=()):
    slug = catalogo["alias"].get(clave(referencia))
    if slug is None:
        raise ValueError(f"Historia funcional desconocida: {referencia}. Consultá funcional/index.md.")
    historia = catalogo["historias"][slug]
    criterios = criterios or historia["criterios"]
    if faltantes := set(criterios) - historia["criterios"].keys():
        raise ValueError(f"{slug}: criterios funcionales desconocidos: {', '.join(sorted(faltantes))}.")
    return slug, historia, list(criterios)
