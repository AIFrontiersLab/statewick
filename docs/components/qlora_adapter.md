# QLoRA Adapter

Implements the winning architecture using 4-bit NormalFloat (NF4) quantization and Double Quantization.

| Property | Value |
|---|---|
| Stage | `qlora_adapter` |
| Role | `ingest` |
| Interface | `process(ctx) -> None` |
| Critical | yes |
| Source | `src/qlora_memory_lab/components/qlora_adapter/` |
| Tests | `tests/unit/components/test_component_qlora_adapter.py` |

## Behaviour

Validates, normalises, de-duplicates, and bounds the incoming candidate set.

## Contract

- Input is bounded by `max_input_candidates`.
- Output contains no duplicate ids.
- May introduce new candidate ids.
- Ordering is preserved or intentionally changed per role.

## On failure

Run fails; the request never reaches retrieval.

## Metrics

- `component_qlora_adapter_runs_total`
- `component_qlora_adapter_candidates_out` (histogram)
- `component_qlora_adapter_removed_total`
