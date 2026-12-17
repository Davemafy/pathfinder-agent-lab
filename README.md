# Pathfinder Agent Lab

A controlled research lab for testing how autonomous agents select actions, generate alternatives, recover from failure, and improve task outcomes.

## Research question

Does adaptive planning with explicit alternative generation and recovery outperform:
1. a fixed workflow;
2. adaptive tool selection without lookahead;
3. adaptive planning with lookahead, evaluation, and recovery?

The key distinction is measured task performance, not how sophisticated an agent's explanations sound.

## Experimental conditions

| Condition | Policy | Purpose |
|---|---|---|
| A — Fixed | Predefined workflow | Baseline |
| B — Adaptive | Select next action from available tools and observations | Measure value of dynamic tool choice |
| C — Pathfinder | Generate candidate plans, estimate consequences, select one, verify outcomes, recover when needed | Measure value of lookahead and recovery |

## Initial environment

Use a deterministic, local task world with:
- a finite set of states and actions;
- explicit action preconditions and effects;
- deterministic action costs and failure cases;
- task goals that can be checked mechanically;
- a fixed random seed where randomization is introduced.

Initial task families should include navigation, resource constraints, ordering dependencies, and recoverable action failures. No external websites, real accounts, or destructive operations are needed for the first benchmark.

## Metrics

Record per task and per run:
- success rate;
- objective completion score;
- total action/tool calls;
- wall-clock duration;
- simulated cost;
- recovery success rate;
- invalid action count;
- redundant action count;
- plan length;
- verification accuracy.

Report aggregate results and per-task breakdowns. Compare conditions on identical task instances and seeds. Include multiple repetitions where stochastic model behavior is involved.

## Design principles

- Separate planning from execution.
- Keep the environment deterministic for the first benchmark.
- Log every observation, candidate plan, decision, action, and result.
- Verify task completion against environment state, not the model's self-report.
- Preserve failed runs; do not silently discard them.
- Store model name, prompt/config version, seed, and timestamp with every run.
- Do not let a condition receive extra tools or privileged information.
- Treat generated alternatives as hypotheses until tested.

## Proposed architecture

```text
Task specification
      |
      v
Environment / state observer
      |
      v
Planner condition (A / B / C)
      |
      +----> Candidate plans (C only)
      |             |
      |             v
      |        Consequence estimator
      |             |
      |             v
      +--------> Action selector
                    |
                    v
               Executor
                    |
                    v
              State verifier
                    |
          success / failure / recovery
                    |
                    v
              Trace + metrics
```

## Repository layout

```text
pathfinder-agent-lab/
  README.md
  pyproject.toml
  configs/
  docs/
    EXPERIMENT_PROTOCOL.md
  src/pathfinder/
    __init__.py
    core/
    environments/
    planners/
    evaluation/
  tests/
  runs/
  scripts/
```

## Initial implementation milestones

1. Implement typed state, action, task, and result models.
2. Build a deterministic environment and task fixtures.
3. Implement the fixed and adaptive baselines.
4. Implement candidate-plan generation and consequence scoring.
5. Add execution traces, verification, and recovery.
6. Run matched benchmark trials and export JSONL/CSV.
7. Analyze results and document limitations.

## What counts as evidence?

Pathfinder demonstrates an improvement only when it produces better measured outcomes on held-out or previously unseen task instances under matched budgets. A planner that merely produces more candidate plans has not demonstrated better reasoning.

## Status

**Stage:** Research specification and environment design.

No benchmark results are claimed yet.
