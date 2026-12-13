# QLoRA Adapter

Implements the winning architecture using 4-bit NormalFloat (NF4) quantization and Double Quantization.

| Property | Value |
|---|---|
| Stage name | `qlora_adapter` |
| Role | `ingest` |
| Interface | `process(ctx) -> None` |
| Critical | Yes. A failure stops the run. |
| Origin | architecture specification |

## Files

| File | Purpose |
|---|---|
| `config.py` | Frozen configuration dataclass and defaults |
| `service.py` | `QloraAdapterService` (role strategy plus contract checks) and metric recording |
| `validators.py` | Pre/post conditions (bounded input, no duplicate or unknown ids, ordering) |
| `models.py` | Input snapshot and per-run report |
| `errors.py` | Component error types (all `StageError` subclasses) |
| `adapter.py` | Port protocol and the factory registered in the stage registry |

## Behaviour

Validates, normalises, de-duplicates, and bounds the incoming candidate set.

See also [`docs/components/qlora_adapter.md`](../../../../docs/components/qlora_adapter.md).
