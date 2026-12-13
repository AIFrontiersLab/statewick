# Baseline Controller

Executes standard full-parameter fine-tuning to establish a performance and memory baseline.

| Property | Value |
|---|---|
| Stage | `baseline_controller` |
| Role | `enrich` |
| Interface | `process(ctx) -> None` |
| Critical | no |
| Source | `src/qlora_memory_lab/components/baseline_controller/` |
| Tests | `tests/unit/components/test_component_baseline_controller.py` |

## Behaviour

Annotates candidates with structural features and collapses exact duplicates.

## Contract

- Input is bounded by `max_input_candidates`.
- Output contains no duplicate ids.
- Never introduces candidate ids that were not in its input.
- Ordering is preserved or intentionally changed per role.

## On failure

Run degrades; candidates continue without annotations.

## Metrics

- `component_baseline_controller_runs_total`
- `component_baseline_controller_candidates_out` (histogram)
- `component_baseline_controller_removed_total`
