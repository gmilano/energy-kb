#!/usr/bin/env python3
"""p69 — Puerta de slug obsoleto (stale-slug gate).

PROBLEMA QUE RESUELVE
---------------------
`git ls-remote` devuelve rc=0 para un slug que YA NO EXISTE, porque git sigue
la redireccion de renombre en silencio. Prueba que ALGO responde, no que la URL
que estas a punto de escribir sea la vigente. Medido en el pase 69:

    openremote/openremote  -> ls-remote rc=0 (VIVO)
    openremote/openremote  -> search/repositories q=repo:<slug>  SIN ITEM
    openremote/core        -> search/repositories  2.243 estrellas, push 2026-12-24
    HEAD de los dos slugs  -> IDENTICO (111b8927f144...) => MISMO repo, renombrado

Ningun canal AISLADO detecta esto:
  - solo ls-remote            => escribes un slug obsoleto creyendolo vivo
  - solo search/repositories  => confundes renombre con repo inexistente
  - curl -sI                  => NO SIRVE: 403 identico para vivo, renombrado e
                                inventado (3a industria de la flota en medirlo)

La señal del renombre es el DESACUERDO entre los dos canales, y se confirma
comparando HEAD por contenido.
"""
from __future__ import annotations

CURRENT = "CURRENT"                  # vivo y canonico
STALE_SLUG = "STALE_SLUG"            # vivo por redireccion: renombrado
STALE_SUSPECTED = "STALE_SUSPECTED"  # desacuerdo sin HEAD canonico que comparar
GONE = "GONE"                        # muerto en los dos canales
ANOMALY = "ANOMALY"                  # metadatos sin git: indice obsoleto


def classify(ls_remote_ok: bool, meta_item: bool, head: str | None = None,
             canonical_head: str | None = None) -> str:
    """Clasifica un slug por DOS canales independientes.

    ls_remote_ok : git ls-remote devolvio rc=0
    meta_item    : search/repositories q=repo:<slug> devolvio un item
    head / canonical_head : SHA de HEAD del slug y del candidato canonico.
    """
    if ls_remote_ok and meta_item:
        return CURRENT
    if ls_remote_ok and not meta_item:
        # git responde pero el indice no conoce el nombre => renombre probable.
        if head and canonical_head:
            # Confirmacion POR CONTENIDO, no por nombre ni por HTTP.
            return STALE_SLUG if head == canonical_head else STALE_SUSPECTED
        return STALE_SUSPECTED
    if not ls_remote_ok and meta_item:
        return ANOMALY
    return GONE


def publishable(verdict: str) -> bool:
    """Solo CURRENT se escribe en una tabla de la KB sin anotacion."""
    return verdict == CURRENT
