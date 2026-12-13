"""
p49 — rectification trail: bitemporal model of the duty to PRESERVE registry
history and the faculty to RECTIFY an erroneous entry (puerta nº 22).

Offline. No dependencies. Run with `python3 -I`.

Generalises `T344` of the pase 48 (which found "fact dates" vs "inscription
dates" inside the Marktstammdatenregister and treated it as a quirk of that
registry) into the two canonical axes:

    valid time       — when the fact was true in the world
    transaction time — when the registry learned it

A registry that keeps only valid time can be corrected but NOT audited: the
correction overwrites the past and leaves no trace of when it was entered.
That is the whole of the puerta nº 22.
"""

from datetime import date

SENTINEL = date(9999, 12, 31)   # open-ended interval terminator

# ---------------------------------------------------------------- intervals --
# Convention: intervals are HALF-OPEN  [start, end)
# Adjacent intervals therefore touch WITHOUT overlapping. Closed-interval
# comparison reports a false overlap of exactly one day on every adjacency;
# see README (defect found by this harness's own test, not by review).


def overlaps(a_start, a_end, b_start, b_end):
    """True iff half-open [a_start,a_end) and [b_start,b_end) share a day."""
    if a_start >= a_end or b_start >= b_end:
        raise ValueError("empty or inverted interval: start must precede end")
    return a_start < b_end and b_start < a_end


def covers_without_gap(intervals):
    """True iff the half-open intervals, sorted, chain with no gap and no overlap."""
    if not intervals:
        return False
    chain = sorted(intervals)
    for (s1, e1), (s2, e2) in zip(chain, chain[1:]):
        if e1 != s2:
            return False
    return True


def find_overlaps(intervals):
    """Every pair of indices whose intervals overlap. Empty list == clean."""
    out = []
    for i in range(len(intervals)):
        for j in range(i + 1, len(intervals)):
            if overlaps(*intervals[i], *intervals[j]):
                out.append((i, j))
    return out


# ------------------------------------------------------------------ records --


class BitemporalRegistry:
    """Append-only registry. Nothing is ever deleted or mutated in place."""

    def __init__(self):
        self.rows = []   # dicts: entity, field, value, valid_from, valid_to,
                         #        tx_from, tx_to

    def assert_(self, entity, field, value, valid_from, valid_to, tx_on):
        """Record a fact as known from `tx_on`."""
        self.rows.append({
            "entity": entity, "field": field, "value": value,
            "valid_from": valid_from, "valid_to": valid_to,
            "tx_from": tx_on, "tx_to": SENTINEL,
        })

    def rectify(self, entity, field, value, valid_from, valid_to, tx_on):
        """Retroactive correction: close the current row's TRANSACTION interval
        (never its valid interval, never the row itself) and append the new one.
        The superseded row stays readable forever -- that is the conservation
        duty. Returns the number of rows superseded."""
        superseded = 0
        remainders = []
        for r in self.rows:
            if (r["entity"] == entity and r["field"] == field
                    and r["tx_to"] == SENTINEL
                    and overlaps(r["valid_from"], r["valid_to"],
                                 valid_from, valid_to)):
                if tx_on <= r["tx_from"]:
                    raise ValueError(
                        "transaction time must advance: cannot rectify a row "
                        "as of a date at or before it was entered")
                r["tx_to"] = tx_on
                superseded += 1
                # A correction may cover only PART of the superseded row's
                # valid interval. The uncovered remainder is still a true,
                # uncorrected fact and MUST be carried forward, or the
                # conservation duty is broken silently: `as_of` would answer
                # None for a period nobody ever corrected.
                if r["valid_from"] < valid_from:
                    remainders.append((r["value"], r["valid_from"], valid_from))
                if valid_to < r["valid_to"]:
                    remainders.append((r["value"], valid_to, r["valid_to"]))
        self.assert_(entity, field, value, valid_from, valid_to, tx_on)
        for old_value, rem_from, rem_to in remainders:
            self.assert_(entity, field, old_value, rem_from, rem_to, tx_on)
        return superseded

    def as_of(self, entity, field, valid_on, known_on):
        """What the registry said on `known_on` about `valid_on`."""
        for r in self.rows:
            if (r["entity"] == entity and r["field"] == field
                    and r["valid_from"] <= valid_on < r["valid_to"]
                    and r["tx_from"] <= known_on < r["tx_to"]):
                return r["value"]
        return None

    def history(self, entity, field):
        """Every version ever entered, oldest transaction first."""
        rows = [r for r in self.rows
                if r["entity"] == entity and r["field"] == field]
        return sorted(rows, key=lambda r: (r["tx_from"], r["valid_from"]))

    def is_auditable(self, entity, field):
        """Can a third party tell WHEN a correction was entered?
        Requires >=2 transaction-time versions of the same valid interval."""
        seen = {}
        for r in self.history(entity, field):
            key = (r["valid_from"], r["valid_to"])
            seen.setdefault(key, 0)
            seen[key] += 1
        return any(c >= 2 for c in seen.values())


# ------------------------------------------------------------ duty classing --
# The structural finding of the pase 49: a rectification duty is not simply
# "present / absent". It has a TRIGGER, and the trigger decides whether a
# studio can sell an SLA against it.

STANDING = "STANDING"               # obligated the moment the error exists
ORDER_ACTIVATED = "ORDER_ACTIVATED"  # dormant until the regulator orders it
CONTRACTUAL = "CONTRACTUAL"         # no registry; duty lives in a contract
REREGISTRATION = "REREGISTRATION"   # correction not permitted; re-register instead
UNKNOWN = "UNKNOWN"


def duty_class(has_registry, standing_deadline_days, needs_regulator_order,
               correction_allowed=True):
    """Classify a jurisdiction's rectification duty.

    `correction_allowed=False` is the Dutch case (CertiQ): the register holder
    cannot amend an approved entry at all, and the only route is to deregister
    and register again. That route BREAKS the record's continuity, so it is a
    distinct class, not a slow STANDING duty.
    """
    if not has_registry:
        return CONTRACTUAL
    if not correction_allowed:
        if needs_regulator_order:
            raise ValueError(
                "contradictory: a duty cannot be order-activated and also "
                "forbid correction outright")
        return REREGISTRATION
    if needs_regulator_order:
        if standing_deadline_days is not None:
            raise ValueError(
                "contradictory: an order-activated duty cannot also carry a "
                "standing deadline -- declare which one binds before the order")
        return ORDER_ACTIVATED
    if standing_deadline_days is None:
        return UNKNOWN
    return STANDING


def sellable_sla(duty):
    """Only a STANDING duty supports a time-bound SLA to a client."""
    return duty == STANDING


def preserves_history(duty):
    """Does the jurisdiction's own correction route keep the record continuous?
    REREGISTRATION does not: it closes one identity and opens another, so the
    entity's history cannot be followed across the event."""
    return duty != REREGISTRATION


# ------------------------------------------------------------------ sizing ---


def addressable_errors(n_records, correct_rate_low, correct_rate_high):
    """Band of erroneous records implied by a published accuracy rate.
    AEMO published 75-85% correct serial numbers for the DER Register; that
    converts the duty from a legal abstraction into a sized remediation."""
    for r in (correct_rate_low, correct_rate_high):
        if not 0.0 <= r <= 1.0:
            raise ValueError("rate must be a fraction in [0,1], not a percent")
    if correct_rate_low > correct_rate_high:
        raise ValueError("low rate must not exceed high rate")
    if n_records < 0:
        raise ValueError("record count cannot be negative")
    return (round(n_records * (1 - correct_rate_high)),
            round(n_records * (1 - correct_rate_low)))


def ratio(numerator, denominator):
    """Never returns inf: a zero denominator has twice been read downstream as
    a measurement. Returns a STRING in that case, on purpose."""
    if denominator == 0:
        return "UNDEFINED (zero denominator)"
    return numerator / denominator
