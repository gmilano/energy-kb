"""p48 — Puerta nº 21: el deber de MANTENER ACTUALIZADO el registro.

Lo que decide este modulo no es "existe codigo abierto" sino
**"deja el deber una MARCA DE TIEMPO que permita auditarlo?"**.

Resultado del pase 48, ejecutable: un deber es auditable desde el dato abierto
si y solo si el registro guarda **el par** (fecha del hecho, fecha de su
inscripcion). En el MaStR ese par existe para `betreiberwechsel` y NO existe
para ninguna de las cuatro formas de `stilllegung`, pese a compartir plazo.

Offline por diseno: no abre red. Las fixtures son hechos medidos, no bytes
copiados de un programa AGPL.
"""
from __future__ import annotations

import os
from datetime import date, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))

# --- unidades de PLAZO. La trampa de este plano es de TIEMPO, no de energia. ---
# Dimension: a que magnitud pertenece cada unidad. Dos unidades de la misma
# magnitud no son por eso comparables (ver comparable()).
UNIT_DIMENSION = {
    "month": "tiempo_calendario",
    "calendar_day": "tiempo_calendario",
    "business_day": "tiempo_habil",
    "none": "sin_plazo",
}


def parse_fields(path: str | None = None) -> list[dict]:
    """Lee el mapa de campos del plano desde la fixture (TSV con comentarios)."""
    path = path or os.path.join(HERE, "fixtures", "plane_fields.tsv")
    out = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.rstrip("\n")
            if not line or line.startswith("#"):
                continue
            parts = line.split("\t")
            if len(parts) != 4:
                raise ValueError(f"fila malformada: {line!r}")
            de, en, role, transition = parts
            out.append({"de": de, "en": en, "role": role, "transition": transition})
    return out


def parse_deadlines(path: str | None = None) -> list[dict]:
    path = path or os.path.join(HERE, "fixtures", "deadlines.tsv")
    out = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.rstrip("\n")
            if not line or line.startswith("#"):
                continue
            j, t, qty, unit, direction, trigger, src, note = line.split("\t")
            if direction not in ("prospectivo", "retrospectivo"):
                raise ValueError(f"direccion desconocida: {direction!r}")
            if unit not in UNIT_DIMENSION:
                raise ValueError(f"unidad desconocida: {unit!r}")
            out.append({
                "jurisdiccion": j, "transicion": t, "cantidad": int(qty),
                "unidad": unit, "direccion": direction, "hecho_inicial": trigger,
                "fuente": src, "nota": note,
            })
    return out


# --- el instrumento central del pase ---

def event_registration_pairs(fields: list[dict]) -> dict[str, dict]:
    """Por transicion, dice si hay fecha de HECHO y fecha de INSCRIPCION."""
    acc: dict[str, dict] = {}
    for f in fields:
        if f["transition"] == "cualquiera":
            continue
        slot = acc.setdefault(f["transition"], {"event": [], "registration": [], "attribute": []})
        if f["role"] in slot:
            slot[f["role"]].append(f["de"])
    return acc


def auditable(transition: str, fields: list[dict]) -> bool:
    """AUDITABLE = el registro guarda el par (hecho, inscripcion).

    Sin la fecha de inscripcion no se puede saber si la actualizacion llego
    dentro de plazo, aunque el hecho conste. Esta es la medida del pase 48.
    """
    slot = event_registration_pairs(fields).get(transition)
    if not slot:
        return False
    return bool(slot["event"]) and bool(slot["registration"])


def business_days_between(a: date, b: date) -> int:
    """Dias habiles (lun-vie), sin festivos: los festivos son jurisdiccionales
    y no se inventan aqui. Por eso es una COTA SUPERIOR, no un valor exacto."""
    if b < a:
        raise ValueError("b anterior a a")
    n, cur = 0, a
    while cur < b:
        cur += timedelta(days=1)
        if cur.weekday() < 5:
            n += 1
    return n


def lateness(event: date, registration: date, unit: str) -> int:
    """Retraso del hecho a su inscripcion, EN LA UNIDAD PEDIDA."""
    if unit not in UNIT_DIMENSION:
        raise ValueError(f"unidad desconocida: {unit!r}")
    if unit == "calendar_day":
        return (registration - event).days
    if unit == "business_day":
        return business_days_between(event, registration)
    if unit == "month":
        months = (registration.year - event.year) * 12 + (registration.month - event.month)
        if registration.day < event.day:
            months -= 1
        return months
    raise ValueError("unidad 'none' no mide retraso")


def comparable(unit_a: str, unit_b: str) -> bool:
    """CORTAFUEGOS DE UNIDAD. `20 calendar_day` y `20 business_day` comparten
    el NUMERAL y no son comparables: distinta magnitud de tiempo.
    Es la misma forma que la trampa de `automotive` (0.3 m/s vs 0.3 m),
    trasladada al eje del TIEMPO."""
    for u in (unit_a, unit_b):
        if u not in UNIT_DIMENSION:
            raise ValueError(f"unidad desconocida: {u!r}")
    return UNIT_DIMENSION[unit_a] == UNIT_DIMENSION[unit_b]


def add_months(d: date, n: int) -> date:
    """d + n meses de CALENDARIO, recortando al ultimo dia del mes destino.
    31-ene + 1 mes = 28-feb (o 29 en bisiesto)."""
    y, m = d.year, d.month + n
    y += (m - 1) // 12
    m = (m - 1) % 12 + 1
    if m == 12:
        nxt = date(y + 1, 1, 1)
    else:
        nxt = date(y, m + 1, 1)
    last = (nxt - timedelta(days=1)).day
    return date(y, m, min(d.day, last))


def due_date(event: date, limit: int, unit: str) -> date:
    """Fecha LIMITE de inscripcion. Un plazo en meses NO se comprueba
    truncando una diferencia de meses: eso deja pasar hasta 2 meses menos un
    dia. Hay que construir la fecha de vencimiento. (El arnes del pase 48
    cazo este error en su propio autor: ver T348.)"""
    if unit == "month":
        return add_months(event, limit)
    if unit == "calendar_day":
        return event + timedelta(days=limit)
    if unit == "business_day":
        cur, n = event, 0
        while n < limit:
            cur += timedelta(days=1)
            if cur.weekday() < 5:
                n += 1
        return cur
    raise ValueError(f"unidad sin fecha de vencimiento: {unit!r}")


def deadline_met(event: date, registration: date, limit: int, unit: str) -> bool:
    """Veredicto por FECHA DE VENCIMIENTO, no por conteo truncado."""
    return registration <= due_date(event, limit, unit)


def numeral_collision(deadlines: list[dict]) -> list[tuple]:
    """EJE 1 — mismo numeral, magnitud de tiempo distinta (20 natural vs 20 habil)."""
    out = []
    for i, d1 in enumerate(deadlines):
        for d2 in deadlines[i + 1:]:
            if d1["cantidad"] == d2["cantidad"] and d1["cantidad"] != 0 \
               and not comparable(d1["unidad"], d2["unidad"]):
                out.append((d1["jurisdiccion"], d2["jurisdiccion"], d1["cantidad"],
                            d1["unidad"], d2["unidad"]))
    return out


def sign_collision(deadlines: list[dict]) -> list[tuple]:
    """EJE 2 — mismo numeral y MISMA unidad, pero uno cuenta ANTES y otro DESPUES.
    `30 dias` en Luisiana es retrospectivo y en Maryland prospectivo: un sistema
    que los trate igual avisa 60 dias tarde en un caso."""
    out = []
    for i, d1 in enumerate(deadlines):
        for d2 in deadlines[i + 1:]:
            if (d1["cantidad"] == d2["cantidad"] and d1["cantidad"] != 0
                    and d1["unidad"] == d2["unidad"]
                    and d1["direccion"] != d2["direccion"]):
                out.append((d1["jurisdiccion"], d2["jurisdiccion"], d1["cantidad"],
                            d1["unidad"], d1["direccion"], d2["direccion"]))
    return out


def trigger_census(deadlines: list[dict]) -> dict[str, int]:
    """EJE 3 — de que hecho arranca el reloj. Un plazo sin su hecho generador
    no es una obligacion: es un numero."""
    acc: dict[str, int] = {}
    for d in deadlines:
        acc[d["hecho_inicial"]] = acc.get(d["hecho_inicial"], 0) + 1
    return acc


def due_date_signed(event: date, limit: int, unit: str, direction: str) -> date:
    """La fecha limite segun la DIRECCION. Prospectivo: el aviso vence ANTES
    del hecho, asi que la fecha limite esta en el pasado del hecho."""
    if direction == "retrospectivo":
        return due_date(event, limit, unit)
    if direction == "prospectivo":
        if unit == "calendar_day":
            return event - timedelta(days=limit)
        if unit == "month":
            return add_months(event, -limit)
        raise ValueError(f"unidad no soportada en prospectivo: {unit!r}")
    raise ValueError(f"direccion desconocida: {direction!r}")


def proxy_is_decaying(role: str) -> bool:
    """`DatumLetzteAktualisierung` sirve de sucedaneo de la fecha de inscripcion
    UNA sola vez: cualquier edicion posterior lo sobreescribe y el retraso
    original se pierde. Un sucedaneo que caduca no es una medida."""
    return role == "proxy"


def vendorable(spdx: str) -> bool:
    """Puede embarcarse DENTRO de un entregable de cliente sin contagiar?
    AGPL/GPL: no, sin decision explicita. Es por esto que este arnes
    NO copia el fichero de open-MaStR y guarda solo nombres de campo."""
    s = (spdx or "").upper()
    if s in {"", "NULL", "NOASSERTION"}:
        return False
    return not any(k in s for k in ("AGPL", "GPL", "SSPL", "OSL", "EUPL"))


def is_hex_token(tok: str) -> bool:
    """Un acronimo que es tambien hexadecimal valido no tiene cero certificado:
    casa dentro de hashes y blobs. `ABB` -> 2747. Mecanismo de `automotive p1084`,
    reencontrado en este plano."""
    try:
        int(tok, 16)
        return True
    except ValueError:
        return False
