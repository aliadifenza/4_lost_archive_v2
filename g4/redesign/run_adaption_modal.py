"""The Lost Archive II — α2 Adaption lane hosted on a Modal CPU container (keeps the PI's Mac free).

Runs the manifest's "adaption" entries one world at a time through Adaption's Chat Completions API using the same
lane code as run_g8_adaption.py (la3 world, prompts, parser, records). Sampling: T 1.0, top_p 0.95, per-request
seed; top_k omitted under the PI decision of 11 Dec 16:23 (recorded in every world record). Separate configuration,
never pooled with Modal GPU worlds. Spend guard: --cap in Adaption credits; time guard --hours.
CPU hosting cost (1 core, 2 GiB) ≈ USD 0.06/h [MED] → ≈ USD 1 for 15 h; counted inside the PI's USD 40 Modal cap.

The Adaption key is typed once (not shown), passed to the container as a call argument (fix 16:54: conditional secret broke container start), never written
to disk or to the repository.

Run (detached, laptop may close):
  ~/.local/bin/uvx --python 3.12 --from modal==1.7.0 modal run --detach run_adaption_modal.py --manifest a2r1 --cap 10 --hours 15
Results: Modal volume la2-g4-results, folder g8/<manifest>_adaption/ (one .json.gz per world + _lane.json).
"""
import getpass
import json
import os
import time
from datetime import datetime, timezone

import modal

HOURS_MAX = 23.5
app = modal.App("la2-a2-adaption")
results = modal.Volume.from_name("la2-g4-results", create_if_missing=True)
image = (modal.Image.debian_slim(python_version="3.12")
         .add_local_python_source("la3", "g8core", "run_g8_adaption"))

@app.function(image=image, cpu=1.0, memory=2048, volumes={"/results": results},
              timeout=int(HOURS_MAX * 3600) + 600, retries=0)
def lane(manifest: str, worlds: list, cap: float, hours: float, key: str):
    import threading
    import run_g8_adaption as L
    out_dir = f"/results/g8/{manifest}_adaption"
    os.makedirs(out_dir, exist_ok=True)
    results.reload()
    stop = threading.Event()

    def committer():                        # save finished worlds to the volume every 2 minutes
        while not stop.wait(120):
            try:
                results.commit()
            except Exception:  # noqa: BLE001
                pass
    threading.Thread(target=committer, daemon=True).start()
    client = L.Client(key, accept_no_topk=True)
    lines = []
    t0 = time.time()
    done = L.run_lane(client, worlds, out_dir, cap, t0 + hours * 3600, log=lambda m: (print(m, flush=True), lines.append(m)))
    stop.set()
    rep = {"manifest": manifest, "finished_utc": datetime.now(timezone.utc).isoformat(),
           "hours": round((time.time() - t0) / 3600, 2), "credits_est": round(client.credits_est, 3),
           "usd_reported": round(client.usd_reported, 3), "calls": client.calls, "retries": client.retries,
           "failed_calls": client.failed, "sampling_deviation": client.deviation, "worlds": done, "log": lines}
    with open(f"{out_dir}/_lane.json", "w") as f:
        json.dump(rep, f, default=str)
    results.commit()
    return rep


@app.local_entrypoint()
def main(manifest: str = "a2r1", cap: float = 10.0, hours: float = 15.0):
    from g8core import for_provider, load_manifest
    m = load_manifest(f"manifests/{manifest}.json")
    mine = for_provider(m, "adaption")
    hours = min(hours, HOURS_MAX)
    print(f"{manifest}: {len(mine)} Adaption worlds, one at a time (≈ 84 min each), cap {cap} credits, "
          f"time limit {hours} h. Sampling: T 1.0, top_p 0.95, seed; top_k omitted (PI 11 Dec 16:23).")
    key = os.environ.get("ADAPTION_API_KEY") or getpass.getpass("Adaption API key (not shown): ").strip()
    call = lane.spawn(manifest, mine, cap, hours, key)
    print(f"started at {datetime.now(timezone.utc).isoformat()} (call {call.object_id}). "
          f"With --detach it keeps running if the laptop closes.")
    rep = call.get()
    print("\n=== ADAPTION: PASTE FROM HERE ===")
    print(json.dumps({k: v for k, v in rep.items() if k != "log"}, default=str))
    print("=== TO HERE ===")
