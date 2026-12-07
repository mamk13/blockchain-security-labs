# Build identity reachability

        Prepared December7,2026. AI-assisted educational model, negative control, regression tests and separated exercise/solution. No exploit replay or production patch.

        ## Invariant and threat model
        A build identity with no direct sensitive read can still reach one through usable delegation edges.

        Untrusted values are synthetic fixtures. A negative-control method demonstrates the precise omitted boundary; the corrected method provides only the scoped invariant above.

        ## Reproduce
        Hosted workflow is pinned to CPython3.12.14, standard library only; local validation records the actual available CPython3.12.16 separately. No third-party dependencies, RPC, credentials or financial transactions.

        ```sh
        cd labs/61-build-identity-reachability
        python3 -m unittest -v test_model
        ```

        See [dated validation](../../docs/VALIDATION_20261207.md) for actual commands/results; local success is not hosted CI. [Exercise](EXERCISE.md) and [solution](SOLUTION.md) include explain-it-yourself questions and design trade-offs.

        ## Scope and limitations
        All edges are trusted, already usable identity-delegation grants in a finite static policy. No real IAM roles, conditions, token exchange, credential theft, network isolation, filesystem or cloud requests are implemented. A passing graph check cannot establish cloud isolation. This is distinct from Lab03 guest-effect filtering: the objective is transitive identity closure and counterexample paths.

        ## Primary references and provenance
        Klever December2 incident report (published December4); Google Cloud service-account impersonation documentation.

        https://forum.klever.org/t/post-mortem-december-2-2026-security-incident/4626
https://docs.cloud.google.com/iam/docs/service-account-impersonation

        References inspected December7,2026. Attribution does not select this repository's license; it remains unselected. The EIP formulas in Labs63/64 are derived from the identified CC0 reference algorithms. Other models are original synthetic examples; no cloud, Rust or SLSA implementation is copied. No sole-human authorship, live attack, on-chain transaction or actual cloud experiment is asserted.
