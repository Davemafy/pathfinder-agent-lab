# Experiment Protocol — Pathfinder v0.1

## Hypothesis

H1: Candidate-plan evaluation plus explicit recovery (Condition C) improves task success and/or reduces total execution cost compared with fixed execution (A) and adaptive tool selection alone (B).

H2: The benefit of Condition C is greatest on tasks with misleading local actions, resource constraints, or recoverable failures.

H3: Lookahead may increase planning overhead; therefore report total cost and wall-clock time, not success rate alone.

## Variables

- Independent variable: planner condition (A, B, C).
- Dependent variables: success, objective score, action count, invalid actions, recovery success, simulated cost, and elapsed time.
- Controlled variables: task instance, available action set, initial state, action costs, environment rules, execution budget, model/configuration where applicable.

## Fair comparison

Run each condition against the same task instances. Use the same action interface and observation schema. Enforce a shared action budget and record planning calls separately from environment actions. If a model is used, record exact model/version and prompt hash. Do not compare unlike model configurations as if planner architecture were the only changed variable.

## Candidate plan evaluation

For Condition C:
1. Generate a bounded set of candidate action sequences.
2. Reject plans that violate known preconditions.
3. Estimate outcomes using a deterministic transition simulator.
4. Score goal progress, cost, risk of dead-end, and remaining resources.
5. Execute only the selected next action or short horizon.
6. Observe actual state and compare with predicted state.
7. Replan after mismatch or failure.

Keep the candidate count and simulation budget bounded and logged.

## Verification

Success is determined by a programmatic goal predicate over the final environment state. The agent's verbal claim is not evidence. Every run should retain initial state, action trace, final state, outcome, and metrics.

## Analysis

Report:
- per-condition totals and confidence intervals where sample size supports them;
- paired comparisons on identical task instances;
- performance by task family;
- overhead introduced by lookahead;
- failure analysis, including cases where additional planning made performance worse.

Do not claim general intelligence or discovery from a small synthetic benchmark. State the tested environment and limitations precisely.
