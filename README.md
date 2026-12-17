# Pathfinder Agent Lab

A lean autonomous problem-solving agent. v0.1 focuses on one measurable capability: navigate an observable environment, respond to failed actions, and verify goal completion.

## v0.1 scope

- One bounded agent loop: observe → decide → act → verify.
- Dahl chat-completions adapter, with model ID configured by environment.
- Deterministic local grid world.
- Small allowlisted tool surface: observe and move.
- Hard action budget and traceable tool results.
- Programmatic completion predicate.
- Tests for environment rules and recovery after a blocked action.

Out of scope: browser automation, multi-agent orchestration, vector databases, dashboards, arbitrary shell execution, autonomous code modification.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
# Set DAHL_API_KEY and DAHL_MODEL in .env
python -m pathfinder
pytest -q
```

Dahl base URL: `https://inference.dahl.global/v1`. Use a currently listed model ID. Never commit `.env` or API keys.

## Acceptance scenario

Pathfinder starts at a known grid coordinate and must reach a destination through obstacles. The environment rejects invalid moves. The agent must observe the rejection, revise its route, and reach the goal. Completion is checked against actual environment state, never the model's claim.

## Safety

Only registered tools execute. Each run has a hard action budget. The first environment is local and deterministic. No arbitrary shell or external account access.

## Status

Initial implementation scaffold. Environment and recovery tests pass in the development workspace. Live Dahl inference and end-to-end model-driven runs are not yet verified.
