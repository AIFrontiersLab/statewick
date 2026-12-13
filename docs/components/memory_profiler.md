# Memory Profiler

Captures peak VRAM usage and active memory allocation at each training step.

| Property | Value |
|---|---|
| Stage | `memory_profiler` |
| Role | `enrich` |
| Interface | `process(ctx) -> None` |
| Critical | no |
| Source | `src/qlora_memory_lab/components/memory_profiler/` |
| Tests | `tests/unit/components/test_component_memory_profiler.py` |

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

- `component_memory_profiler_runs_total`
- `component_memory_profiler_candidates_out` (histogram)
- `component_memory_profiler_removed_total`
