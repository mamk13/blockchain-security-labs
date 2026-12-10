# Lab 68 — Execution-history admission window

Apply the current-block window before lookup and preserve activation-time unpopulated slots.

## Reproduce

Pinned CI runtime: CPython 3.12.14, standard library only. Actual local validation uses CPython 3.12.16; see [dated results](../../docs/VALIDATION_20261210.md).

```sh
cd labs/68-execution-history-window
python3 --version
python3 -m unittest -v test_model
```

Read [exercise](EXERCISE.md), predict the negative control, then compare the [solution](SOLUTION.md). Ten regression methods cover boundary vectors, rejection behavior and a deliberately weakened guard. No wallet, RPC, network, financial operation or dependency installation.

## Trust and limits

Trusted sequential post-activation block fixtures with activation>=1. No genesis system call, reorg handling, RPC, EVM gas/warming or root validation. Current height is local trusted state, not caller-selected get input. Untouched in-window activation slots return zero, as modeled storage does; range admission is not proof of populated historical data. EIP-2935 does not extend the BLOCKHASH opcode window.

These are original synthetic educational models, not deployed patches or incident/exploit reproductions. Negative controls are comparisons local to these fixtures, not claims about an upstream defect. No upstream source copied.

## Primary reference

Inspected December 10, 2026: https://eips.ethereum.org/EIPS/eip-2935

EIP texts waive related rights via CC0; ethereum.org material is credited to its contributors. References are not installed libraries. AI assistance was used for implementation, tests and explanations; executable results are reported with actual provenance. No sole-human authorship, personal discovery or production-validation claim. Repository license remains unselected.
