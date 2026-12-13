# Data flow

1. Load pre-trained 7B model in FP16.
2. Run Baseline FFT for 1 epoch (capture VRAM peak).
3. Reload model with `load_in_4bit=True` and `bnb_4bit_quant_type='nf4'`.
4. Apply PEFT LoRA configuration.
5. Run QLoRA fine-tuning for 1 epoch (capture VRAM peak).
6. Evaluate both checkpoints on the same test set.
7. Generate comparative report (Memory Savings vs. Performance Delta).

```mermaid
flowchart LR
    client([Client]) --> api[HTTP / CLI adapter]
    api --> bus[[Message bus]]
    bus --> orch{{Orchestrator}}
    orch --> s0["QLoRA Adapter<br/><i>ingest</i>"]
    s0 --> s1["Corpus Retrieval<br/><i>retrieve</i>"]
    s1 --> s2["Baseline Controller<br/><i>enrich</i>"]
    s2 --> s3["Memory Profiler<br/><i>enrich</i>"]
    s3 --> s4["Ranking Cache<br/><i>cache</i>"]
    s4 --> s5["Evaluation Engine<br/><i>score</i>"]
    s5 --> s6["Graceful Fallback<br/><i>fallback</i>"]
    s6 --> s7["Access Policy<br/><i>policy</i>"]
    s7 --> s8["Token Budget Governor<br/><i>budget</i>"]
    s8 --> s9["Answer Assembly<br/><i>answer</i>"]
    s9 --> out([Outcome: answer or abstain])
    orch -.-> obs[(Metrics / traces / audit)]
    orch -.-> store[(Run repository)]
```

The `PipelineContext` is the only mutable object in a run. Stages read the request,
mutate candidates, and append decisions. Nothing else carries run state.
