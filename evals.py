"""Run all cases; report field accuracy and bad orders that slipped through."""
import json, time
from extract import extract
from checks import check

def norm(s): return (s or "").lower().strip().rstrip("s")

ok = total = slipped = over = 0
fails = []
cases = [json.loads(l) for l in open("cases.jsonl")]
for c in cases:
    time.sleep(7)  # stay under free tier limits
    try:
        o = extract(c["message"])
    except Exception as e:
        fails.append((c["message"], f"error: {e}")); total += 1; continue
    got = {"is_order": o.is_order}
    want = {"is_order": c["is_order"]}
    if c["is_order"]:
        got.update(supplier=norm(o.supplier), date=norm(o.delivery_date),
                   items=[[norm(i.name), i.quantity, i.unit_price] for i in o.items])
        want.update(supplier=norm(c["supplier"]), date=norm(c["delivery_date"]),
                    items=[[norm(n), q, p] for n, q, p in c["items"]])
    for k in want:
        total += 1
        if got.get(k) == want[k]: ok += 1
        else: fails.append((c["message"], f"{k}: got {got.get(k)!r}, want {want[k]!r}"))
    flagged = o.is_order and bool(check(o)["flags"])
    passed = o.is_order and not flagged
    if passed and (c["flag"] or not c["is_order"]): slipped += 1
    if c["is_order"] and not c["flag"] and not passed: over += 1

for f in fails: print(f)
print(f"\nerrors {sum('error:' in f[1] for f in fails)}")
print(f"cases {len(cases)} | field accuracy {ok/total:.1%} | bad slipped through {slipped} | good held back {over}")
