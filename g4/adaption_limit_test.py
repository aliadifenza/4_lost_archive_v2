"""G4 lead test: does Adaption's Chat Completions endpoint have its own rate limit,
separate from Responses? Tiny prompts; ~110 calls total; cost well under USD 0.05.
Run: python3 g4/adaption_limit_test.py   (asks for the key; nothing is stored)
"""
import getpass, json, time, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

BASE = "https://api.prod.adaptionlabs.ai/api/v1"
MODEL = "gemma-4-31b-it"
KEY = getpass.getpass("Adaption API key: ")


def call(kind, i=0):
    if kind == "resp":
        url, body = f"{BASE}/responses", {"model": MODEL, "input": "Say OK.", "max_output_tokens": 5}
    else:
        url, body = f"{BASE}/chat/completions", {
            "model": MODEL, "messages": [{"role": "user", "content": "Say OK."}],
            "max_tokens": 5, "temperature": 1.0, "top_p": 0.95, "seed": 1000 + i}
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={
        "Authorization": f"Bearer {KEY}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            h = r.headers
            return r.status, h.get("X-RateLimit-Limit"), h.get("X-RateLimit-Remaining")
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("X-RateLimit-Limit"), e.headers.get("X-RateLimit-Remaining")
    except Exception as e:
        return f"ERR {type(e).__name__}", None, None


def burst(kind, n):
    with ThreadPoolExecutor(n) as ex:
        res = list(ex.map(lambda i: call(kind, i), range(n)))
    ok = sum(1 for r in res if r[0] == 200)
    lim = sum(1 for r in res if r[0] == 429)
    other = [r[0] for r in res if r[0] not in (200, 429)]
    return ok, lim, other


print("Step 1: one Responses call ->", call("resp"))
print("Step 2: one Chat call      ->", call("chat"))
print("  (if Chat 'remaining' is one lower than Responses', the limit is SHARED)")
print("Waiting 65 s for the window to reset...")
time.sleep(65)
print("Step 3: 55 Chat calls at once -> ok / 429 / other:", burst("chat", 55))
print("Step 4: right after, 20 Responses calls -> ok / 429 / other:", burst("resp", 20))
print("If step 3 is ~55 ok AND step 4 is ~20 ok, the two endpoints have SEPARATE limits.")
