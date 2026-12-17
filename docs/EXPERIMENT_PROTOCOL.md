# Pathfinder v0.1 — Acceptance Protocol

## Objective

Prove one narrow capability: an agent can navigate an observable deterministic environment, recover after a failed action, and verify goal completion.

## Environment

Finite grid with walls, traversable cells, start and goal coordinates, observation, and cardinal movement. Invalid moves return explicit errors without changing state. The agent must inspect the map rather than receive hidden state in its prompt.

## Required behaviour

1. Read the task.
2. Inspect the environment.
3. Select a permitted action.
4. Execute through the tool interface.
5. Observe the result.
6. Detect blocked or invalid actions.
7. Revise the route rather than blindly repeating a failed move.
8. Stop only when the environment's goal predicate is true or the budget is exhausted.

## Acceptance criteria

- A valid route is completed.
- A blocked action is detected and followed by a different strategy.
- No false success claim.
- Hard action budget is enforced.
- Tool calls and results are traceable.
- Tests cover movement, invalid actions and recovery.

## Measurements

Record success, actions, invalid actions, model calls, elapsed time and recovery count. Preserve failed runs.

## Limits

This benchmark demonstrates bounded navigation and recovery only. It does not establish general intelligence or broad transfer.
