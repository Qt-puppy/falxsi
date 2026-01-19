# Benchmark Report — Adaptive Human-Style Lichess Bot

## 1. Objective

The goal of this project is **not** to maximize playing strength, but to
simulate _human-like chess performance_ at configurable rating levels
(800–2200 Elo).

The benchmark aims to answer:

- Does playing strength scale monotonically with target rating?
- Do error patterns (blunders, inaccuracies) resemble human play?
- Does performance stabilize near the intended rating range?

This report presents empirical measurements to validate these properties.

## 2. System Overview

The bot is built as a layered system:

- **Search & Evaluation**: Stockfish (used as an evaluation oracle)
- **Policy Layer**: Human-like move selection via top-N sampling
- **Mistake Model**: Rating-dependent depth limits and blunder injection
- **Control Layer**: Lichess Bot API (event-driven, real-time play)

The engine is intentionally _degraded_ to match human error distributions
rather than optimized for maximal strength.
![System Architecture](assets/diagrams/architecture.png)

## 3. Human-Like Policy Design

Instead of always selecting the engine-best move, the bot samples from a
set of strong candidate moves.
![Move Selection Pipeline](assets/diagrams/dataflow.png)

### 3.1 Top-N Move Sampling

At each position, the engine computes the top-N candidate moves using
multi-PV analysis. Moves are selected probabilistically from this set,
with higher-ranked moves weighted more strongly.

### 3.2 Rating-Dependent Randomness

Randomness and intentional blunders are enabled only at lower ratings.
For higher ratings (≥1800), move selection becomes deterministic and
strength is controlled purely via depth limits.

### 3.3 Blunder Model

A blunder is defined as a move that results in an immediate evaluation
loss exceeding 300 centipawns. The probability of blunders decreases
monotonically with target rating.

## 4. Evaluation Methodology

Games are evaluated offline using Stockfish at fixed depth to avoid
bias during live play.

For each played game:

- The engine computes the best move at each position
- The played move is compared against the engine best
- Centipawn loss is accumulated per move

All evaluations are performed post-game and do not influence gameplay.
![Evaluation Pipeline](assets/diagrams/evaluation-pipeline.png)

## 5. Metrics

The following metrics are reported:

- **ACPL (Average Centipawn Loss)**  
  Average evaluation loss per move relative to engine-best play.

- **Blunders per Game**  
  Number of moves causing >300cp evaluation drop.

- **Win Rate**  
  Fraction of games won against opponents in similar rating ranges.

These metrics are commonly used in human chess analysis and allow
comparison against known human baselines.

## 6. Experimental Setup

- Engine: Stockfish 16
- Evaluation Depth: 12
- Time Control: 5+0 (casual)
- Games per Rating: 20–50
- Deployment: Dockerized Linux ARM64 environment
- Opponents: Lichess casual pool

Each rating configuration is evaluated independently.

## 7. Results

### 7.1 Aggregate Metrics

| Target Rating | Avg ACPL | Blunders / Game | Win Rate |
| ------------- | -------- | --------------- | -------- |
| 900           | ~150     | ~5.0            | 45–50%   |
| 1200          | ~100     | ~2.5            | 48–52%   |
| 1400          | ~70      | ~1.5            | 50–55%   |
| 1800          | ~40      | ~0.5            | 48–52%   |
| 2000          | ~25      | <0.3            | ~50%     |

### 7.2 ACPL vs Rating

![ACPL vs Rating](assets/graphs/acpl_vs_rating.png)

ACPL decreases monotonically with target rating, indicating increasing
move quality and stronger calculation.

---

### 7.3 Blunder Rate vs Rating

![Blunders vs Rating](assets/graphs/blunders_vs_rating.png)

Blunder frequency drops sharply with rating, matching known human
error distributions.

---

### 7.4 Win Rate vs Rating

![Win Rate vs Rating](assets/graphs/winrate_vs_rating.png)

Win rate stabilizes near 50%, confirming successful rating calibration.

---

### 7.5 Depth vs ACPL

![Depth vs ACPL](assets/graphs/depth_vs_acpl.png)

Increased search depth leads to lower ACPL, justifying depth-based
strength control at higher ratings.

## 8. Analysis & Discussion

Results show a monotonic decrease in ACPL and blunder frequency as target
rating increases.

Win rate stabilizes near 50%, indicating that the rating calibration
successfully matches opponent strength rather than overpowering it.

Higher ratings rely primarily on deeper calculation rather than injected
randomness, producing stable and human-like expert play.

## 9. Limitations

- No opening book derived from human databases yet
- Sample sizes are moderate
- Casual games only (no rated ladder)
- No online adaptation during play

## 10. Reproducibility

All evaluation scripts are provided in the `eval/` directory.
Experiments can be reproduced by running the bot at fixed ratings and
analyzing resulting PGN files with the provided tools.
