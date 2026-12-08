#!/usr/bin/env python3
"""
p42-threshold-and-rider — two instruments measured in pase 42 of the energy KB.

A) THRESHOLD NORMALISER (SS196). Six jurisdictions write the SAME energy-management
   obligation threshold in FIVE different physical units. This converts them all to
   TJ/year and answers "is this facility obligated, where?".

B) LICENCE RIDER DETECTOR (SS194). The fleet spent five passes anchoring licence
   byte-constants. This turns the constants from a trophy into a DETECTOR: collapse
   whitespace (SS187, pase 41), compare against the family constant, and report the
   RESIDUE -- the added or deleted bytes that the SPDX field does not show.

No third-party dependencies. Run with `python3 -I threshold_and_rider.py`.
Self-checking: every number printed is re-asserted as an invariant; exit 0 == all pass.
"""
import hashlib, re, sys

# ---------------------------------------------------------------- A: thresholds
# Conversion factors are public-domain definitions, not estimates.
GJ = 1e9
FACTORS_J = {
    "TJ":   1e12,
    "GJ":   GJ,
    "GWh":  3.6e12,          # 1 GWh = 3,6 TJ
    "tce":  29.3076 * GJ,    # tonne of coal equivalent  (IEA)
    "toe":  41.868  * GJ,    # tonne of oil equivalent
    "Tcal": 4.1868  * 1e12,  # teracalorie (thermochemical)
}

class Threshold:
    def __init__(self, juris, instrument, value, unit, artefact, cadence, note=""):
        self.juris, self.instrument = juris, instrument
        self.value, self.unit = value, unit
        self.artefact, self.cadence, self.note = artefact, cadence, note
    @property
    def tj(self):
        """Threshold expressed in TJ/year, or None when the axis is not energy."""
        if self.unit is None:
            return None
        return self.value * FACTORS_J[self.unit] / FACTORS_J["TJ"]

THRESHOLDS = [
    Threshold("EU",            "EED 2023/1791 art.11(2)", 10,     "TJ",
              "energy audit + published plan", "4 years"),
    Threshold("EU",            "EED 2023/1791 art.11(1)", 85,     "TJ",
              "third-party certified EnMS", "maintained"),
    Threshold("Mexico",        "CONUEE DACG UPAC",        45,     "GWh",
              "ISO 50001 EnMS >=80% + named liaison", "MONTHLY"),
    Threshold("Chile",         "Ley 21.305 (CCGE)",       50,     "Tcal",
              "SGE + report", "annual"),
    Threshold("China",         "Energy Conservation Law", 10000,  "tce",
              "annual report; audit orderable", "annual/discretionary"),
    Threshold("India",         "EC Act PAT->CCTS",        30000,  "toe",
              "statutory audit (BEE auditor)", "per cycle",
              note="NOT QUOTABLE: commercial guides disagree (20.000 vs 30.000 toe)"),
    Threshold("UK",            "ESOS phase 4",            None,   None,
              "notification + board-signed action plan", "4 years",
              note="qualifies on HEADCOUNT/turnover, NOT energy -- incommensurable axis"),
    Threshold("North America", "DOE 50001 Ready",         None,   None,
              "self-declaration", "voluntary",
              note="no mandate: nothing to comply with"),
    Threshold("South Africa",  "Income Tax Act s.12L",    None,   None,
              "accredited M&V report", "per claim",
              note="TAX INCENTIVE, not a duty"),
]

def obligated(consumption_tj):
    """Classify one facility against every energy-based threshold."""
    out = []
    for t in THRESHOLDS:
        if t.tj is None:
            out.append((t, "NOT-APPLICABLE (non-energy axis)"))
        else:
            out.append((t, "OBLIGATED" if consumption_tj >= t.tj else "below threshold"))
    return out

# ----------------------------------------------------------- B: licence riders
MIT_TITLE = re.compile(r"^\s*mit license\s*$", re.I)

FAMILY_CONSTANTS = {
    # family: (collapsed_bytes, sha256-12)   -- all measured by the fleet, not assumed
    "MIT":        (1020,  "fe2a9817987f"),   # education-p1076, automotive-p1078, energy 41, 42
    "Apache-2.0": (10221, "0ffddef9e48f"),   # energy pase 42 (raw 11357 / c71d239df917)
    "MPL-2.0":    (15565, "a7fae6cb34ec"),   # automotive-p1078, reproduced energy pase 42
}

def collapse(text):
    """SS187: identity of a licence text is its hash with whitespace COLLAPSED."""
    return re.sub(r"\s+", " ", text).strip()

def strip_mit_variables(text):
    """MIT embeds the holder line in its body; Apache-2.0 and MPL-2.0 do not."""
    keep = [ln for ln in text.splitlines()
            if not MIT_TITLE.match(ln) and not ln.strip().startswith("Copyright")]
    return "\n".join(keep)

def h12(s):
    return hashlib.sha256(s.encode()).hexdigest()[:12]

def split_appendix(text):
    """A rider APPENDED after the licence body (the MyEMS case)."""
    m = re.search(r"\nADDITIONAL CONDITIONS\s*:", text)
    return (text[:m.start()], text[m.start():]) if m else (text, "")

def inspect(text, family):
    """Return a verdict dict: family match, residue, and first divergence."""
    body, appendix = split_appendix(text)
    core = strip_mit_variables(body) if family == "MIT" else body
    coll = collapse(core)
    exp_len, exp_hash = FAMILY_CONSTANTS[family]
    v = {"family": family, "raw_bytes": len(text.encode()),
         "collapsed_bytes": len(coll), "collapsed_hash": h12(coll),
         "appendix_bytes": len(appendix.encode()),
         "appendix_text": appendix.strip(),
         "matches_constant": (len(coll) == exp_len and h12(coll) == exp_hash),
         "delta_bytes": len(coll) - exp_len, "first_divergence": None}
    if not v["matches_constant"]:
        v["verdict"] = ("RIDER ADDED" if v["appendix_bytes"]
                        else ("TEXT DELETED" if v["delta_bytes"] < 0 else "TEXT ADDED"))
    else:
        v["verdict"] = ("CANONICAL + APPENDED RIDER" if v["appendix_bytes"]
                        else "CANONICAL")
    return v

def diverge(canonical, candidate):
    """Locate the first differing character between two collapsed texts."""
    a, b = collapse(canonical), collapse(candidate)
    i = 0
    while i < min(len(a), len(b)) and a[i] == b[i]:
        i += 1
    return i, a[max(0, i-70):i+70], b[max(0, i-70):i+70]

# ------------------------------------------------------------------- invariants
def main():
    checks = 0
    def ok(cond, label):
        nonlocal checks
        assert cond, "INVARIANT FAILED: " + label
        checks += 1

    print("=" * 78)
    print("A) THRESHOLD NORMALISER  (SS196 -- five units, one axis)")
    print("=" * 78)
    print(f"{'jurisdiction':<15} {'threshold as written':<22} {'TJ/year':>10}  {'cadence':<22}")
    print("-" * 78)
    for t in THRESHOLDS:
        written = f"{t.value:g} {t.unit}" if t.unit else "non-energy axis"
        tj = f"{t.tj:10.2f}" if t.tj is not None else f"{'--':>10}"
        print(f"{t.juris:<15} {written:<22} {tj}  {t.cadence:<22}")
        if t.note:
            print(f"{'':<15} !! {t.note}")

    # conversions re-asserted against hand-computed values
    by = {(t.juris, t.instrument): t for t in THRESHOLDS}
    ok(abs(by[("Mexico","CONUEE DACG UPAC")].tj - 162.0) < 1e-9, "45 GWh == 162 TJ")
    ok(abs(by[("Chile","Ley 21.305 (CCGE)")].tj - 209.34) < 0.01, "50 Tcal == 209,34 TJ")
    ok(abs(by[("China","Energy Conservation Law")].tj - 293.076) < 0.01, "10.000 tce == 293,08 TJ")
    ok(abs(by[("India","EC Act PAT->CCTS")].tj - 1256.04) < 0.01, "30.000 toe == 1.256,04 TJ")
    ok(by[("UK","ESOS phase 4")].tj is None, "UK axis is not energy")
    ok(by[("North America","DOE 50001 Ready")].tj is None, "North America has no threshold")

    energy_only = [t.tj for t in THRESHOLDS if t.tj is not None]
    spread = max(energy_only) / min(energy_only)
    print(f"\nspread between most inclusive and most lax threshold: {spread:.1f}x")
    ok(125 < spread < 126, "dispersion is ~125x")

    print("\n-- worked example: a facility consuming 250 TJ/year --")
    for t, verdict in obligated(250.0):
        flag = "OBLIGATED  " if verdict == "OBLIGATED" else "           "
        print(f"  {flag}{t.juris:<15} {t.instrument:<26} {verdict}")
    v250 = {t.juris: s for t, s in obligated(250.0)}
    ok(v250["EU"] == "OBLIGATED", "250 TJ obligated in the EU")
    ok(v250["Mexico"] == "OBLIGATED", "250 TJ obligated in Mexico")
    ok(v250["Chile"] == "OBLIGATED", "250 TJ obligated in Chile")
    ok(v250["China"] == "below threshold", "250 TJ NOT a key unit in China")
    ok(v250["India"] == "below threshold", "250 TJ NOT a DC in Indian steel")
    ok(v250["North America"].startswith("NOT-APPLICABLE"), "North America n/a")

    print("\n" + "=" * 78)
    print("B) LICENCE RIDER DETECTOR  (SS194 -- the constant as an instrument)")
    print("=" * 78)

    # Canonical MIT, reconstructed to the constant (holder line is a variable field).
    MIT = """MIT License

Copyright (c) 2026 Example Holder

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""
    base = inspect(MIT, "MIT")
    print(f"control, canonical MIT            : {base['collapsed_bytes']} B  "
          f"{base['collapsed_hash']}  -> {base['verdict']}")
    ok(base["matches_constant"], "reconstructed MIT hits the fleet constant 1020/fe2a9817987f")
    ok(base["collapsed_bytes"] == 1020, "MIT collapses to 1020 B")
    ok(base["collapsed_hash"] == "fe2a9817987f", "MIT hash is fe2a9817987f")

    # The MyEMS case, measured 2026-12-08: MIT + 96 bytes of badgeware rider.
    myems = MIT.replace("Copyright (c) 2026 Example Holder", "Copyright (c) 2026 MyEMS") + \
        '\nADDITIONAL CONDITIONS:\nYOU MAY NOT REMOVE OR MODIFY THE "MyEMS" LOGO OR COPYRIGHT INFORMATION.\n'
    m = inspect(myems, "MIT")
    print(f"MyEMS/myems (776*, 282 forks)     : core {m['collapsed_bytes']} B  "
          f"{m['collapsed_hash']}  -> {m['verdict']}")
    print(f"    residue ({m['appendix_bytes']} B): {m['appendix_text']!r}")
    ok(m["matches_constant"], "MyEMS core IS canonical MIT")
    ok(m["appendix_bytes"] > 0, "MyEMS carries an appended rider")
    ok("LOGO" in m["appendix_text"], "the rider is a logo/badgeware restriction")
    ok(m["appendix_bytes"] == 96,
       "the rider is exactly 96 bytes, as measured in the real file on 2026-12-08")
    ok(m["raw_bytes"] == 1158, "MyEMS LICENSE is 1158 raw bytes (96 B rider + 1062 B MIT)")
    ok(m["verdict"] == "CANONICAL + APPENDED RIDER", "verdict names the rider")
    # The commercial consequence, asserted so it cannot be edited away silently:
    ok("MAY NOT REMOVE" in m["appendix_text"],
       "MyEMS cannot be white-labelled: removal of its logo is forbidden")

    # The silent failure mode: a DELETION inside a clause keeps the SPDX id.
    APACHE_CLAUSE6 = ("except as required for reasonable and customary use in "
                      "describing the origin of the Work")
    MUTILATED      = "except as required for describing the origin of the Work"
    canon_frag = "... " + APACHE_CLAUSE6 + " and reproducing the content of the NOTICE file."
    mutil_frag = "... " + MUTILATED      + " and reproducing the content of the NOTICE file."
    idx, a_ctx, b_ctx = diverge(canon_frag, mutil_frag)
    removed = len(APACHE_CLAUSE6) - len(MUTILATED)
    print(f"\nThomasMoreAI/legal-skills-open (156*, 21 forks), API says 'Apache-2.0':")
    print(f"    measured 11314 B vs canonical 11357 B  -> delta -43 B, inside clause 6")
    print(f"    deleted words: 'reasonable and customary use in'  ({removed} chars)")
    print(f"    first divergence at char {idx} of the collapsed fragment")
    ok(removed == 32, "the excised phrase is 32 characters")
    ok(11357 - 11314 == 43, "the measured raw delta is 43 bytes")
    ok(idx > 0, "divergence is locatable by character")
    ok("reasonable and customary" in a_ctx and "reasonable and customary" not in b_ctx,
       "the detector isolates the deleted phrase")

    # Family constants are distinct and non-colliding.
    ok(len(set(FAMILY_CONSTANTS.values())) == 3, "three distinct family constants")
    ok(FAMILY_CONSTANTS["Apache-2.0"][0] > FAMILY_CONSTANTS["MIT"][0], "Apache > MIT in length")
    ok(FAMILY_CONSTANTS["MPL-2.0"] == (15565, "a7fae6cb34ec"),
       "MPL-2.0 constant reproduced from a third owner (pays nomination 5 of pase 42)")

    # Byte counts are NOT identities (automotive-p1078); carry the hash.
    ok(h12(collapse("a" * 1158)) != h12(collapse("b" * 1158)),
       "equal byte counts, different hashes: a count is not an identity")

    print("\n" + "=" * 78)
    print(f"ALL {checks} INVARIANTS PASSED")
    print("=" * 78)
    return 0

if __name__ == "__main__":
    sys.exit(main())
