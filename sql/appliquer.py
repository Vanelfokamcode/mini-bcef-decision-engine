import sys
import pandas as pd

sys.path.insert(0, "src")
from moteur import decider

df = pd.read_csv("data/clients_enrichis.csv")
df = df.astype(object).where(df.notna(), None)

lignes = []
for r in df.to_dict("records"):
    d = decider(r)
    lignes.append({
        "client_id": r["client_id"],
        "decision": d["decision"],
        "canal": d["canal"],
        "motifs_tous": "|".join(d["motifs"]),
        "traces": " ; ".join(d["traces"]),
    })

out = pd.DataFrame(lignes)
out.to_csv("data/decisions.csv", index=False)

total = len(out)
print("== Decisions (motif retenu) ==")
for nom, n in out["decision"].value_counts().items():
    print(f"{nom:20s} {n:>7d}  ({n / total * 100:5.1f} %)")

print("== Canaux des envois ==")
for nom, n in out[out["decision"] == "SEND"]["canal"].value_counts().items():
    print(f"{nom:20s} {n:>7d}")
