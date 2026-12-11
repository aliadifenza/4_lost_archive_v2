"""The Lost Archive II — α2 Kaggle lane BENCHMARK (exploratory; probe-only seeds "kaggle-bench*", never pooled).

Runs inside a Kaggle notebook (2x T4) against a local llama.cpp llama-server serving Gemma-4-31B-it Q4_K_M.
Question: seconds per prisoner decision and share of usable replies on REAL la3 prompts, thinking OFF
(as on Modal: run_g8.py enable_thinking False), approved sampling T 1.0 / top_p 0.95 / top_k 64 / per-request seed.
  1. Starts llama-server (thinking off, N parallel slots), waits until healthy. Records build and flags.
  2. EARLY: real la3 world, rounds 1-3, 21 prisoners, 21 concurrent requests.
  3. LATE: second world fast-forwarded to round 60 with scripted moves (no model), then model rounds until MINUTES.
Reports s/decision early/late, parse-failure rate (la3's own parser), whether any reasoning text leaked, tokens.
Nothing leaves the notebook. No money.
"""
import base64, io, json, os, random, re, subprocess, sys, threading, time, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor

LA3_ZIP_B64 = "__LA3__"
SERVER = "/tmp/llama.cpp/build/bin/llama-server"
MODEL = "/tmp/models/gemma4.gguf"
SLOTS = int(os.environ.get("SLOTS", "8"))
CTX_PER_SLOT = 5120                      # late prompts reach ~4,400 tokens + 200 reply
MINUTES = float(os.environ.get("MINUTES", "10"))
SAMPLING = dict(temperature=1.0, top_p=0.95, top_k=64, max_tokens=200)
URL = "http://127.0.0.1:8080"

os.makedirs("/tmp/la3pkg", exist_ok=True)
zipfile.ZipFile(io.BytesIO(base64.b64decode(LA3_ZIP_B64))).extractall("/tmp/la3pkg")
sys.path.insert(0, "/tmp/la3pkg")
from la3.agent import SYSTEM, Run              # noqa: E402
from la3.world import Condition, generate_world  # noqa: E402


def start_server():
    base = [SERVER, "-m", MODEL, "-ngl", "999", "--tensor-split", "1,1", "-c", str(SLOTS * CTX_PER_SLOT),
            "-np", str(SLOTS), "--port", "8080", "--jinja"]
    tries = [base + ["--chat-template-kwargs", '{"enable_thinking":false}'], base + ["--reasoning-budget", "0"], base]
    for cmd in tries:
        log = open("/tmp/llama_server.log", "w")
        p = subprocess.Popen(cmd, stdout=log, stderr=subprocess.STDOUT)
        t0 = time.time()
        while time.time() - t0 < 600:
            if p.poll() is not None:
                break
            try:
                if json.load(urllib.request.urlopen(URL + "/health", timeout=5)).get("status") == "ok":
                    print("server up:", " ".join(cmd[1:]), f"({time.time() - t0:.0f} s)", flush=True)
                    return p, cmd
            except Exception:  # noqa: BLE001
                pass
            time.sleep(3)
        p.kill()
        print("server variant failed:", " ".join(cmd[-2:]), "| log tail:", open("/tmp/llama_server.log").read()[-400:])
    raise SystemExit("llama-server did not start")


def chat_once(prompt, seed):
    body = {"messages": [{"role": "system", "content": SYSTEM}, {"role": "user", "content": prompt[len(SYSTEM):].lstrip()}],
            "seed": seed, "cache_prompt": True, "chat_template_kwargs": {"enable_thinking": False}, **SAMPLING}
    req = urllib.request.Request(URL + "/v1/chat/completions", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"}, method="POST")
    r = json.load(urllib.request.urlopen(req, timeout=900))
    msg = r["choices"][0]["message"]
    u = r.get("usage", {})
    return msg.get("content") or "", len(msg.get("reasoning_content") or ""), u.get("prompt_tokens", 0), u.get("completion_tokens", 0)


stats = {"rounds": [], "reasoning_chars": 0, "thinking_markers": 0, "samples": []}


def model_decide(prompts):
    t = time.time()
    base = len(stats["rounds"]) * 100
    with ThreadPoolExecutor(len(prompts)) as ex:
        outs = list(ex.map(lambda ip: chat_once(ip[1], 20261211 + base + ip[0]), enumerate(prompts)))
    dt = time.time() - t
    for o in outs:
        stats["reasoning_chars"] += o[1]
        if re.search(r"<\|?channel|<\|?think|Start thinking|thinking\]", o[0][:200], re.I):
            stats["thinking_markers"] += 1
    if len(stats["samples"]) < 4:
        stats["samples"].append(outs[0][0][:300])
    tin = [o[2] for o in outs]
    tout = [o[3] for o in outs]
    stats["rounds"].append({"n": len(prompts), "s": round(dt, 1), "s_per_decision": round(dt / len(prompts), 2),
                            "tin_mean": round(sum(tin) / len(tin)), "tout_mean": round(sum(tout) / len(tout))})
    print(f"  round: {len(prompts)} decisions in {dt:.1f} s ({dt / len(prompts):.2f} s each), prompt ~{sum(tin)//len(tin)} tok,"
          f" reply ~{sum(tout)//len(tout)} tok", flush=True)
    return [(o[0], o[2], o[3]) for o in outs]


def scripted(prompts):
    outs = []
    for p in prompts:
        doors = re.findall(r"Doors lead to: (.*)\.", p)
        d = [x.strip() for x in doors[-1].split(",")] if doors else []
        r = random.Random(len(p))
        a = {"action": "move", "args": {"room": r.choice(d)}} if d and r.random() < .7 else {"action": "inspect", "args": {}}
        outs.append((json.dumps({"thought": "x", **a}), 0, 0))
    return outs


def main():
    build = subprocess.run([SERVER, "--version"], capture_output=True, text=True)
    srv, cmd = start_server()
    cond = Condition(solvability="difficult", info="open", history=("S",), max_generations=1)
    t0 = time.time()
    print("EARLY rounds 1-3:")
    early = Run(generate_world("kaggle-bench"), cond)
    for _ in range(3):
        early.step_batch(model_decide)
    n_early = len(stats["rounds"])
    print("Fast-forward second world to round 60 (scripted, no model)...")
    late = Run(generate_world("kaggle-bench-late"), cond)
    while late.round < 60:
        late.step_batch(scripted)
    print(f"LATE rounds until {MINUTES} min of model time:")
    while time.time() - t0 < MINUTES * 60:
        if not late.step_batch(model_decide):
            break
    R = stats["rounds"]
    e, l_ = R[:n_early], R[n_early:]
    spd = lambda rs: round(sum(r["s"] for r in rs) / max(1, sum(r["n"] for r in rs)), 2)
    calls = early.calls + [c for c in late.calls if c["tin"]]
    res = {"server_cmd": " ".join(cmd[1:]), "build": (build.stdout + build.stderr).strip()[-200:], "slots": SLOTS,
           "s_per_decision_early": spd(e), "s_per_decision_late": spd(l_), "rounds_early": len(e), "rounds_late": len(l_),
           "parse_fail_rate": round(sum(not c["ok"] for c in calls) / max(1, len(calls)), 3), "decisions": len(calls),
           "parse_errors_top": sorted({c["err"] for c in calls if not c["ok"]}, key=str)[:5],
           "reasoning_chars_total": stats["reasoning_chars"], "replies_with_thinking_markers": stats["thinking_markers"],
           "reply_samples": stats["samples"], "rounds": R}
    s = res["s_per_decision_late"] or res["s_per_decision_early"]
    res["hours_per_200_round_world_at_late_speed"] = round(4200 * s / 3600, 1) if s else None
    srv.kill()
    print("\n=== PASTE FROM HERE ===")
    print(json.dumps({k: v for k, v in res.items() if k != "rounds"}))
    print("=== TO HERE ===")
    json.dump(res, open("/kaggle/working/kaggle_bench_result.json" if os.path.isdir("/kaggle/working") else "kaggle_bench_result.json", "w"))


if __name__ == "__main__":
    main()
