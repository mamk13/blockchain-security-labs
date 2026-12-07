# Artifact snapshot promotion

        Prepared December7,2026. AI-assisted educational model, negative control, regression tests and separated exercise/solution. No exploit replay or production patch.

        ## Invariant and threat model
        The bytes promoted must be the same immutable bytes checked against an independently trusted manifest.

        Untrusted values are synthetic fixtures. A negative-control method demonstrates the precise omitted boundary; the corrected method provides only the scoped invariant above.

        ## Reproduce
        Hosted workflow is pinned to CPython3.12.14, standard library only; local validation records the actual available CPython3.12.16 separately. No third-party dependencies, RPC, credentials or financial transactions.

        ```sh
        cd labs/62-artifact-snapshot-promotion
        python3 -m unittest -v test_model
        ```

        See [dated validation](../../docs/VALIDATION_20261207.md) for actual commands/results; local success is not hosted CI. [Exercise](EXERCISE.md) and [solution](SOLUTION.md) include explain-it-yourself questions and design trade-offs.

        ## Scope and limitations
        The approved manifest and expected builder/source are trusted external fixtures, not self-authenticating claims. SHA256 binds bytes; it does not prove a trusted build, safe compiler or correct source. No signature, attestation envelope, SLSA level, Rust build, filesystem atomicity, threads or cloud infrastructure are implemented. The deterministic mutation hook models a check/use boundary. Unlike Lab04 version parity, this tests identity of accepted bytes and rejection integrity.

        ## Primary references and provenance
        SLSA v1.2 artifact verification; Klever December4 report as incident context only.

        https://slsa.dev/spec/v1.2/verifying-artifacts
https://forum.klever.org/t/post-mortem-december-2-2026-security-incident/4626

        References inspected December7,2026. Attribution does not select this repository's license; it remains unselected. The EIP formulas in Labs63/64 are derived from the identified CC0 reference algorithms. Other models are original synthetic examples; no cloud, Rust or SLSA implementation is copied. No sole-human authorship, live attack, on-chain transaction or actual cloud experiment is asserted.
