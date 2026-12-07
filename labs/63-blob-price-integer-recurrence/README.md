# Blob price integer recurrence

Prepared December7,2026. AI-assisted educational model, negative control, regression tests and separated exercise/solution. No exploit replay or production patch.

## Invariant and threat model
Compute the selected EIP4844 integer recurrence exactly or raise a model work-limit error; never substitute a real exponential or return a partial price.

Untrusted values are synthetic fixtures. A negative-control method demonstrates the precise omitted boundary; the corrected method provides only the scoped invariant above.

## Reproduce
Hosted workflow is pinned to CPython3.12.14, standard library only; local validation records the actual available CPython3.12.16 separately. No third-party dependencies, RPC, credentials or financial transactions.

```sh
cd labs/63-blob-price-integer-recurrence
python3 -m unittest -v test_model
```

See [dated validation](../../docs/VALIDATION_20261207.md) for actual commands/results; local success is not hosted CI. [Exercise](EXERCISE.md) and [solution](SOLUTION.md) include explain-it-yourself questions and design trade-offs.

## Scope and limitations
Selected EIP4844 historical update fraction3338477 is a fixture, not a current-network parameter claim. All numeric inputs are uint256 fixtures, denominator positive. Work cap256 terms is local educational resource policy, not consensus. No KZG, sidecars, headers, fork selection, block validation or network fee prediction. Distinct from Lab48 transaction blob-fee admission. The recurrence follows the attributed CC0 EIP reference, with input checks and an explicit model work cap.

## Primary references and provenance
EIP4844 Helpers and Gas accounting; specification authors credited in the linked EIP (CC0).

https://eips.ethereum.org/EIPS/eip-4844

References inspected December7,2026. Attribution does not select this repository's license; it remains unselected. The EIP formulas in Labs63/64 are derived from the identified CC0 reference algorithms. Other models are original synthetic examples; no cloud, Rust or SLSA implementation is copied. No sole-human authorship, live attack, on-chain transaction or actual cloud experiment is asserted.
