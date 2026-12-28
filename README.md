# Spec-to-RTL Automation Pipeline

A Python pipeline that turns a YAML or plain-text module specification into Verilog and a SystemVerilog testbench, simulates them with Icarus Verilog, and retries with a different generation strategy when a check fails.

Generation and repair are **rule-based**. No language model is called.

## How it works

1. Parse the specification into candidate interpretations
2. Lower each one to an intermediate representation
3. Render Verilog and a testbench
4. Compile and simulate; on failure, diagnose and regenerate
5. Rank the candidates and write a verification report

`run_pipeline.py` extends this to synthesis and place-and-route with OpenROAD-flow-scripts (Sky130).

## Quick start

Needs Python 3.10+ and [Icarus Verilog](https://github.com/steveicarus/iverilog). No Python packages.

```bash
python3 agent.py --spec examples/specs/upcounter16.yaml --verify sim --overwrite
```

Watch the repair loop fix a deliberately injected bug:

```bash
python3 agent.py --spec examples/specs/upcounter16.yaml --verify sim --overwrite --inject-fault counter_hold_when_enabled
```

Output goes to `rtl/`, `tb/` and `build/reports/`.

## Verified examples

| Spec | Design |
|---|---|
| `comb_adder8.yaml` | 8-bit adder |
| `upcounter16.yaml` | 16-bit up counter |
| `text_counter.txt` | 8-bit counter from a plain-text spec |
| `register8.yaml` | 8-bit register |
| `shift_left4.yaml` | 4-bit shift register |
| `fsm_handshake.yaml` | Handshake state machine |
| `pulse_latch.yaml` | Pulse latch |
| `sum_stage.yaml` | Sum stage |

## Current limitations

- Works for small blocks that fit its supported patterns. Richer specs (for example dot product, FIR filter or floating-point multiply) produce placeholder RTL that only passes a smoke test.
- The post-synthesis behavior check is incomplete and did not pass in the saved full-pipeline runs.
- Synthesis and place-and-route need a separate OpenROAD-flow-scripts install (`OPENROAD_FLOW_ROOT`) and are not covered by the tests. Sky130 layouts were generated for simple blocks during development.
- Signoff (DRC/LVS) needs a full Sky130 PDK.

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## Background

Developed as a VLSI Design Automation course project at Arizona State University.
