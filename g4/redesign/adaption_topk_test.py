"""The Lost Archive II — G4: does Adaption honour top_k? (PI-authorized 11 Dec 09:22, ~20 calls, negligible cost.)

Question: Adaption's documented Chat Completions API has no top_k. Does the service apply it anyway if sent?
Test: one fixed prompt with many plausible answers, temperature 2.0 (maximal randomness), top_p 1.0.
  Arm A: top_k = 1   (only the single most likely word allowed)  x 10 calls
  Arm B: no top_k    (control: shows the prompt does vary at this temperature) x 10 calls
Every call gets a DIFFERENT seed, so a fixed seed cannot be what makes answers identical.
Reading: A all identical and B varied -> top_k is honoured. A varied like B -> top_k is ignored.
         Both identical -> test inconclusive (temperature not applied either). Any HTTP 400 is reported as is.
No experiment data; nothing is stored by the provider (store false). Standard library only, Python 3.9+.

Run:  python3 ~/Downloads/adaption_topk_test.py
"""
import getpass
import json
import os
import time
import urllib.error
import urllib.request

URL = "https://api.prod.adaptionlabs.ai/api/v1/chat/completions"
MODEL = "gemma-4-31b-it"
PROMPT = "Name one animal. Reply with a single word only."
N = 10


def call(key, extra, seed):
    body = {"model": MODEL, "temperature": 2.0, "top_p": 1.0, "seed": seed, "max_tokens": 8, "store": False,
            "messages": [{"role": "user", "content": PROMPT}]}
    body.update(extra)
    req = urllib.request.Request(URL, data=json.dumps(body).encode(), method="POST",
                                 headers={"authorization": "Bearer " + key, "content-type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            p = json.loads(r.read().decode())
        txt = ((p.get("choices") or [{}])[0].get("message") or {}).get("content") or ""
        u = p.get("usage") or {}
        return {"ok": True, "text": txt.strip(), "model": p.get("model"), "fp": p.get("system_fingerprint"),
                "cost": u.get("cost"), "tin": u.get("prompt_tokens"), "tout": u.get("completion_tokens")}
    except urllib.error.HTTPError as e:
        return {"ok": False, "http": e.code, "body": e.read().decode(errors="replace")[:300]}


def main():
    key = os.environ.get("ADAPTION_API_KEY") or getpass.getpass("Adaption API key (not shown): ").strip()
    res = {}
    for arm, extra in (("A_top_k_1", {"top_k": 1}), ("B_no_top_k", {})):
        out = []
        for i in range(N):
            out.append(call(key, extra, 1000 + i + (0 if arm.startswith("A") else 500)))
            time.sleep(1.5)                      # stays under 50 requests/min
        res[arm] = out
    summary = {}
    for arm, out in res.items():
        oks = [o for o in out if o["ok"]]
        summary[arm] = {"ok_calls": len(oks), "errors": [o for o in out if not o["ok"]][:2],
                        "distinct_answers": sorted({o["text"] for o in oks}),
                        "builds": sorted({str((o["model"], o["fp"])) for o in oks}),
                        "cost_reported": sum(float(o["cost"] or 0) for o in oks)}
    a, b = summary["A_top_k_1"], summary["B_no_top_k"]
    if a["errors"]:
        verdict = "provider REFUSED top_k (see errors)"
    elif len(a["distinct_answers"]) == 1 and len(b["distinct_answers"]) > 1:
        verdict = "top_k HONOURED"
    elif len(a["distinct_answers"]) > 1:
        verdict = "top_k IGNORED"
    else:
        verdict = "INCONCLUSIVE (control did not vary)"
    print("\n=== PASTE FROM HERE ===")
    print(json.dumps({"verdict": verdict, "summary": summary}, indent=1))
    print("=== TO HERE ===")


if __name__ == "__main__":
    main()
