# Pathfinder v0.1 — Acceptance Protocol

## Objective

Prove one narrow capability: an agent can navigate an observable deterministic environment, respond to failed actions, and verify that it reached a specified goal.

## Environment

A finite grid with walls, traversable cells, start and goal coordinates, an observation action, and movement actions with explicit preconditions and deterministic responses.

The agent must inspect the map rather than receive hidden state in its prompt.

## Required behaviour

1. Read the task and success predicate.
2. Inspect the environment.
3. Choose a permitted action.
4. Execute through the tool registry.
5. Observe the resulting state.
6. Detect invalid moves or lack of progress.
7. Change strategy when necessary.
8. Stop only when the environment's goal predicate is true or the step budget is exhausted.

## Acceptance criteria

- A valid route is completed.
- An invalid action does not cause an infinite retry loop.
- The agent does not claim success before the goal predicate is true.
- Step limits are enforced.
- Every model request, tool call, observation and final verification is traceable.
- Tests cover invalid actions, blocked movement, termination and recovery.

## Measurements

Record success, steps, invalid actions, model calls, elapsed time and recovery count. Preserve failed runs.

## Limits

This benchmark demonstrates only bounded navigation and recovery. It does not establish general intelligence or broad transfer. Expand task families only after this scenario works reliably.
