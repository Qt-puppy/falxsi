# Adaptive Human-Style Lichess Bot

A Lichess bot that plays at configurable human skill levels (800–2200 Elo)
using a rating-calibrated mistake model and human-derived move sampling.

## Features

- Rating-based strength control
- Human-like blunders & inaccuracies
- Opening diversity via move sampling
- ACPL & blunder evaluation
- Fully deployed Lichess bot
- Dockerized & monitored

## Architecture

- Lichess Bot API (event streaming)
- Stockfish (evaluation only)
- Human-like move selector
- Skill calibration layer

## Human-like Behavior

- Samples from top-N engine moves
- Blunder probability scales with rating
- Limited depth & time
- Avoids engine-only precision

## Metrics

| Rating | ACPL | Blunders / Game |
| ------ | ---- | --------------- |
| 900    | ~140 | 4–6             |
| 1400   | ~65  | 1–2             |
| 1900   | ~30  | <1              |

## Deployment

- Docker
- FastAPI dashboard
- Real-time Lichess play

## What I Learned

- Event-driven systems
- Human error modeling
- Engine integration
- Evaluation-driven calibration
- Production deployment

## Future Work

- Train policy model from human games
- Style transfer (aggressive / solid)
- Online calibration
