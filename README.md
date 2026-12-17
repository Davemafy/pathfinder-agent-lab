# Pathfinder Agent Lab

A lean autonomous problem-solving agent. The first target is a deterministic local world where Pathfinder must reach a goal, use observations, recover from failed actions, and prove completion.

## v0.1 scope

- One agent loop: observe → decide → act → verify → repeat.
- One model provider initially: Dahl, behind a replaceable OpenAI-compatible adapter.
- A small deterministic grid environment with obstacles.
- Strict tool allowlist and bounded execution.
- Traceable decisions, actions and observations.
- Programmatic goal verification.

No browser automation, multi-agent orchestration, vector database, dashboard, or autonomous code modification in v0.1.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
# Set DAHL_API_KEY and DAHL_MODEL in .env
python -m pathfinder
pytest
```

The Dahl endpoint is configurable with `DAHL_BASE_URL`. Never commit `.env` or API keys.

## First acceptance scenario

Pathfinder starts at a known grid coordinate, receives a destination and a map-observation tool, and must reach the destination despite obstacles. The environment rejects invalid moves. Completion is determined from environment state, never from the model's claim.

## Safety boundaries

- Only registered tools can execute.
- Each run has a hard step limit.
- The initial environment is local and deterministic.
- No arbitrary shell execution or external account access.
- Every action and observation is recorded.

## Status

Initial implementation. No benchmark performance is claimed until tests and repeatable runs have been executed.
