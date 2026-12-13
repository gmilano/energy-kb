"""Self-test for p49. `python3 -I rectification_trail_test.py`; exit 0 == green.

`python3 -I` removes the script's own directory from `sys.path`, so the
two-file harness cannot import its module without this insert. Same convention
as `p47` and `p48` of this KB.
"""
import os
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from rectification_trail import (  # noqa: E402
    SENTINEL, overlaps, covers_without_gap, find_overlaps, BitemporalRegistry,
    duty_class, sellable_sla, addressable_errors, ratio, preserves_history,
    STANDING, ORDER_ACTIVATED, CONTRACTUAL, UNKNOWN, REREGISTRATION,
)

PASS = FAIL = 0
def ok(cond, label):
    global PASS, FAIL
    if cond: PASS += 1
    else:
        FAIL += 1
        print("FAIL:", label)
def raises(fn, label):
    global PASS, FAIL
    try:
        fn(); FAIL += 1; print("FAIL (no raise):", label)
    except ValueError: PASS += 1

D = date

# --- intervals: half-open, thresholds from BOTH sides -----------------------
ok(not overlaps(D(2026,1,1), D(2026,6,1), D(2026,6,1), D(2027,1,1)),
   "adjacent half-open intervals must NOT overlap")
ok(overlaps(D(2026,1,1), D(2026,6,2), D(2026,6,1), D(2027,1,1)),
   "one day of genuine overlap must be detected")
ok(not overlaps(D(2026,1,1), D(2026,6,1), D(2026,6,2), D(2027,1,1)),
   "one day of gap is not an overlap")
raises(lambda: overlaps(D(2026,6,1), D(2026,6,1), D(2026,1,1), D(2027,1,1)),
       "empty interval must raise")
raises(lambda: overlaps(D(2026,7,1), D(2026,6,1), D(2026,1,1), D(2027,1,1)),
       "inverted interval must raise")

ok(covers_without_gap([(D(2026,1,1), D(2026,6,1)), (D(2026,6,1), D(2027,1,1))]),
   "adjacent chain has no gap")
ok(not covers_without_gap([(D(2026,1,1), D(2026,6,1)), (D(2026,6,2), D(2027,1,1))]),
   "one-day gap must be reported")
ok(not covers_without_gap([]), "empty set does not cover")
ok(find_overlaps([(D(2026,1,1), D(2026,6,1)), (D(2026,6,1), D(2027,1,1))]) == [],
   "clean chain reports no overlapping pairs")
ok(find_overlaps([(D(2026,1,1), D(2027,1,1)), (D(2026,6,1), D(2026,7,1))]) == [(0,1)],
   "nested interval is an overlap")

# --- conservation + rectification ------------------------------------------
r = BitemporalRegistry()
r.assert_("SEE900", "net_power_kw", 9.9, D(2026,1,1), SENTINEL, D(2026,1,15))
ok(r.as_of("SEE900","net_power_kw", D(2026,3,1), D(2026,3,1)) == 9.9,
   "plain read before any correction")
ok(not r.is_auditable("SEE900","net_power_kw"),
   "a single version is NOT auditable: no correction to date-stamp")

n = r.rectify("SEE900", "net_power_kw", 9.0, D(2026,1,1), SENTINEL, D(2026,6,1))
ok(n == 1, "rectification supersedes exactly one row")
ok(len(r.history("SEE900","net_power_kw")) == 2,
   "CONSERVATION: the wrong value is still readable after correction")
ok(r.as_of("SEE900","net_power_kw", D(2026,3,1), D(2026,3,1)) == 9.9,
   "as-known-then still returns the WRONG value -- that is the audit trail")
ok(r.as_of("SEE900","net_power_kw", D(2026,3,1), D(2026,7,1)) == 9.0,
   "as-known-now returns the corrected value for the same valid day")
ok(r.is_auditable("SEE900","net_power_kw"),
   "two transaction versions of one valid interval ARE auditable")
raises(lambda: r.rectify("SEE900","net_power_kw", 8.0, D(2026,1,1), SENTINEL,
                         D(2026,1,1)),
       "transaction time must advance, never go backwards")

# --- PARTIAL retroactive correction (the case that decides the model) ------
p = BitemporalRegistry()
p.assert_("SEE901", "tariff", "A", D(2026,1,1), D(2027,1,1), D(2026,1,1))
p.rectify("SEE901", "tariff", "B", D(2026,6,1), D(2026,7,1), D(2026,8,1))
ok(p.as_of("SEE901","tariff", D(2026,6,15), D(2026,9,1)) == "B",
   "the corrected month reads as corrected")
ok(p.as_of("SEE901","tariff", D(2026,3,1), D(2026,9,1)) == "A",
   "a month OUTSIDE the correction must still read 'A' -- not be destroyed")
ok(p.as_of("SEE901","tariff", D(2026,9,1), D(2026,9,1)) == "A",
   "the remainder AFTER the corrected window must survive too")

# --- duty classing ----------------------------------------------------------
ok(duty_class(True, 5, False) == STANDING, "BR: standing 5-business-day duty")
ok(duty_class(True, None, True) == ORDER_ACTIVATED, "DE: activated by order")
ok(duty_class(False, None, False) == CONTRACTUAL, "US: no registry")
ok(duty_class(True, None, False) == UNKNOWN, "registry, no deadline found")
raises(lambda: duty_class(True, 5, True),
       "an order-activated duty cannot also carry a standing deadline")
ok(sellable_sla(STANDING) and not sellable_sla(ORDER_ACTIVATED),
   "only a STANDING duty supports a time-bound SLA")
ok(not sellable_sla(CONTRACTUAL) and not sellable_sla(UNKNOWN),
   "contractual and unknown do not support an SLA either")
ok(duty_class(True, None, False, correction_allowed=False) == REREGISTRATION,
   "NL: approved entry cannot be amended -- re-registration is its own class")
raises(lambda: duty_class(True, None, True, correction_allowed=False),
       "cannot be order-activated AND forbid correction")
ok(not preserves_history(REREGISTRATION),
   "re-registration breaks record continuity across the event")
ok(preserves_history(STANDING) and preserves_history(ORDER_ACTIVATED),
   "a correction-in-place route keeps the record continuous")
ok(not sellable_sla(REREGISTRATION), "re-registration carries no SLA either")

# --- sizing -----------------------------------------------------------------
ok(addressable_errors(1000, 0.75, 0.85) == (150, 250),
   "AEMO 75-85% correct => 150-250 bad records per 1000")
ok(addressable_errors(0, 0.75, 0.85) == (0, 0), "zero records, zero errors")
raises(lambda: addressable_errors(1000, 75, 85),
       "percent passed as a rate must raise, not silently 100x the band")
raises(lambda: addressable_errors(1000, 0.85, 0.75), "inverted rates must raise")
raises(lambda: addressable_errors(-1, 0.75, 0.85), "negative records must raise")
ok(isinstance(ratio(3, 0), str), "zero denominator returns a STRING, never inf")
ok(ratio(3, 6) == 0.5, "ordinary ratio still arithmetic")

print(f"PASS={PASS} FAIL={FAIL}")
raise SystemExit(1 if FAIL else 0)
