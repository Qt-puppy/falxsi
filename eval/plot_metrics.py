import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load data
df = pd.read_csv("eval/results/metrics.csv")

# Output directory
out_dir = Path("assets/graphs")
out_dir.mkdir(parents=True, exist_ok=True)

# ---------- ACPL vs Rating ----------
plt.figure()
plt.plot(df["rating"], df["acpl"], marker="o")
plt.xlabel("Target Rating")
plt.ylabel("Average Centipawn Loss (ACPL)")
plt.title("ACPL vs Target Rating")
plt.grid(True)
plt.savefig(out_dir / "acpl_vs_rating.png", dpi=200)
plt.close()

# ---------- Blunders vs Rating ----------
plt.figure()
plt.plot(df["rating"], df["blunders_per_game"], marker="o")
plt.xlabel("Target Rating")
plt.ylabel("Blunders per Game (>300cp)")
plt.title("Blunders per Game vs Target Rating")
plt.grid(True)
plt.savefig(out_dir / "blunders_vs_rating.png", dpi=200)
plt.close()

# ---------- Win Rate vs Rating ----------
plt.figure()
plt.plot(df["rating"], df["winrate"], marker="o")
plt.axhline(0.5, linestyle="--")
plt.xlabel("Target Rating")
plt.ylabel("Win Rate")
plt.title("Win Rate vs Target Rating")
plt.grid(True)
plt.savefig(out_dir / "winrate_vs_rating.png", dpi=200)
plt.close()

# ---------- Depth vs ACPL ----------
plt.figure()
plt.plot(df["depth"], df["acpl"], marker="o")
plt.xlabel("Search Depth")
plt.ylabel("Average Centipawn Loss (ACPL)")
plt.title("Depth vs ACPL")
plt.grid(True)
plt.savefig(out_dir / "depth_vs_acpl.png", dpi=200)
plt.close()

print("Graphs generated in assets/graphs/")
