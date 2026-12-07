# Execution base-fee update

Prepared December7,2026. AI-assisted educational model, negative control, regression tests and separated exercise/solution. No exploit replay or production patch.

## Invariant and threat model
For the selected ordinary post-activation EIP1559 update, upward change is at least1 while downward change may be0.

Untrusted values are synthetic fixtures. A negative-control method demonstrates the precise omitted boundary; the corrected method provides only the scoped invariant above.

## Reproduce
Hosted workflow is pinned to CPython3.12.14, standard library only; local validation records the actual available CPython3.12.16 separately. No third-party dependencies, RPC, credentials or financial transactions.

```sh
cd labs/64-execution-basefee-update
python3 -m unittest -v test_model
```

See [dated validation](../../docs/VALIDATION_20261207.md) for actual commands/results; local success is not hosted CI. [Exercise](EXERCISE.md) and [solution](SOLUTION.md) include explain-it-yourself questions and design trade-offs.

## Scope and limitations
Selected elasticity2 and change denominator8 are explicit exercise constants. The activation block special case, complete header/gas-limit validation, integer field limits, transaction admission, fee-market forecasting and chain/fork selection are excluded. Small positive fee/gas-limit fixtures are arithmetic tests, not valid production block claims. Distinct from Lab47 transaction settlement and Lab63 blob-price recurrence. Formula follows the attributed CC0 reference.

## Primary references and provenance
EIP1559 block validation reference (Buterin, Conner, Dudley, Slipper, Norden, Bakhta; CC0 specification).

https://eips.ethereum.org/EIPS/eip-1559

References inspected December7,2026. Attribution does not select this repository's license; it remains unselected. The EIP formulas in Labs63/64 are derived from the identified CC0 reference algorithms. Other models are original synthetic examples; no cloud, Rust or SLSA implementation is copied. No sole-human authorship, live attack, on-chain transaction or actual cloud experiment is asserted.
