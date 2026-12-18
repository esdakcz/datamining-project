"""Create compact, reproducible figures for the Solar Pro 4 report handoff."""
import csv
from pathlib import Path
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "experiment" / "figures"
OUT.mkdir(exist_ok=True)

def read(name):
    with open(ROOT / "experiment" / name, encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

# Figure 1: AOP node composition
rows = read("aop_network_evidence.csv")
counts = {}
for r in rows:
    key = (r["aop_id"], r["event_type"])
    counts[key] = counts.get(key, 0) + 1
aops = ["AOP 10 / AO 613", "AOP 3 / AO 896"]
types = ["MIE", "KE", "AO"]
colors = {"MIE":"#59a14f", "KE":"#4e79a7", "AO":"#f28e2b"}
fig, ax = plt.subplots(figsize=(6.5, 3.8), constrained_layout=True)
bottom = [0, 0]
for t in types:
    vals = [counts.get(("10" if i == 0 else "3", t), 0) for i in range(2)]
    ax.bar(aops, vals, bottom=bottom, label=t, color=colors[t])
    bottom = [bottom[i] + vals[i] for i in range(2)]
ax.set_ylabel("Documented nodes")
ax.set_title("AOP mechanistic scaffolds")
ax.legend(frameon=False, ncol=3)
fig.savefig(OUT / "fig1_aop_node_counts.png", dpi=300)
fig.savefig(OUT / "fig1_aop_node_counts.pdf")
plt.close(fig)

# Figure 2: evidence status by candidate
rows = read("ao_candidate_evidence.csv")
names = ["AO 613", "AO 896", "AO 341", "AO 352"]
statuses = ["verified", "provisional", "uncertain"]
colors = {"verified":"#59a14f", "provisional":"#f2cf5b", "uncertain":"#e15759"}
fig, ax = plt.subplots(figsize=(7, 4), constrained_layout=True)
bottom = [0] * 4
for s in statuses:
    vals = [sum(1 for r in rows if r["ao_id"] == n.split()[1] and r["status"] == s) for n in names]
    ax.bar(names, vals, bottom=bottom, label=s, color=colors[s])
    bottom = [bottom[i] + vals[i] for i in range(4)]
ax.set_ylabel("Evidence rows")
ax.set_title("AO candidate evidence status")
ax.legend(frameon=False)
fig.savefig(OUT / "fig2_ao_evidence_status.png", dpi=300)
fig.savefig(OUT / "fig2_ao_evidence_status.pdf")
plt.close(fig)

# Figure 3: pilot identity coverage
rows = []
with open(ROOT / "data" / "pilot_substances.csv", encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))
fig, ax = plt.subplots(figsize=(7, 4), constrained_layout=True)
ax.bar([r["name"] for r in rows], [1] * len(rows), color="#4e79a7")
ax.set_ylim(0, 1.2)
ax.set_ylabel("Rows with CID + InChIKey")
ax.set_title("Pilot identity coverage in supplied INCB–PubChem extract")
ax.tick_params(axis="x", rotation=55)
fig.savefig(OUT / "fig3_pilot_identity_coverage.png", dpi=300)
fig.savefig(OUT / "fig3_pilot_identity_coverage.pdf")
plt.close(fig)

print(f"Created figures in {OUT}")
