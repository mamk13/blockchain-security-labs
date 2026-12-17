# Blockchain Security Labs

Practical blockchain security exercises maintained by Mohammad Khezer. Each lab connects a security invariant to a small executable model, a deliberately vulnerable implementation, a correction, and regression tests.

These are educational models. They are not audited production components, deployed protocol patches, or historical exploit reproductions unless a lab explicitly establishes that evidence.

## Start here

| Lab | Question | Runtime |
| --- | --- | --- |
| [01 · Backing and replay](labs/01-backing-and-replay/README.md) | Can two valid mint requests consume the same deposit? | CPython 3.12.14; standard library only |
| [02 · Upgrade intent](labs/02-upgrade-intent/README.md) | Does execution preserve the exact queued action? | CPython 3.12.14; standard library only |
| [03 · Sandbox boundary](labs/03-sandbox-boundary/README.md) | Can guest-controlled execution reach a host-privileged effect? | CPython 3.12.14; standard library only |
| [04 · Runtime version gate](labs/04-runtime-version-gate/README.md) | Does deployment prove the correct patched pair is actually loaded? | CPython 3.12.14; standard library only |
| [05 · Oracle age, skew and units](labs/05-oracle-age-skew-units/README.md) | Are derived-price inputs fresh, synchronized and normalized? | CPython 3.12.14; standard library only |
| [06 · Share accounting and rounding](labs/06-share-accounting-rounding/README.md) | Do previews, rounding and empty-vault accounting protect the caller? | CPython 3.12.14; standard library only |
| [07 · Revocable authorization](labs/07-revocable-authorization/README.md) | Can cached approval outlive current wallet authority? | CPython 3.12.14; standard library only |
| [08 · Initialization boundary](labs/08-initialization-boundary/README.md) | Is an instance fully initialized before it becomes available? | CPython 3.12.14; standard library only |

```sh
cd labs/01-backing-and-replay
python3 -m unittest -v fee_guard_example test_replay
```

See [validation](docs/VALIDATION.md) for dated commands, results, and limits. A local pass is not a GitHub Actions result. The `Educational labs` workflow runs all published suites without chain RPC, wallets or financial transactions; check the Actions tab for its actual status.

## Learn by changing a test

Read the [exercise](labs/01-backing-and-replay/EXERCISE.md), predict the result, run the suite, then compare your reasoning with the [solution](labs/01-backing-and-replay/SOLUTION.md). Explain why the model still fails across restarts before proposing production use.

## Articles and discussion

- [Article index and evidence boundaries](docs/ARTICLES.md)
- [Medium](https://medium.com/@mamk13)
- [LinkedIn](https://www.linkedin.com/in/mamk13/)

Each published article should reference an exact repository commit. New lessons will extend this collection with small, testable examples rather than duplicate projects.

## Contributing

Useful contributions include a failing regression test, a correction backed by primary evidence, or a clearer explanation of an assumption. Include your runtime, command, expected result and actual result. Use synthetic data and local execution; do not submit credentials or live attack instructions.

See [provenance](docs/PROVENANCE.md) and [security scope](SECURITY.md). An open-source license has not yet been selected; public visibility alone does not grant unrestricted reuse rights.



## Additional boundary exercises — October15,2026

| Lab | Learning objective |
|---|---|
| [09 — Authorization epochs](labs/09-authorization-epochs/README.md) | Epoch invalidation must permanently exclude older generations, even when a new permit reuses a nonce. |
| [10 — Domain-separated permits](labs/10-domain-separated-permits/README.md) | A grant for one chain, verifier and schema must not authorize another context. A correct domain still needs local replay consumption. |
| [11 — Callback settlement ordering](labs/11-callback-settlement/README.md) | At a recipient callback, the same claim must no longer be payable. A propagated failure restores the entire modeled ledger. |
| [12 — Payment liveness and failure isolation](labs/12-payment-liveness/README.md) | One rejecting recipient must not prevent another recipient from collecting an independent allocation. |
| [13 — Received-amount credit](labs/13-received-amount-credit/README.md) | Deposit credit must equal the observed positive vault balance increase, subject to the depositor's minimum, under the supported token assumptions. |
| [14 — Merkle claim binding and root rotation](labs/14-merkle-claim-binding/README.md) | The proven leaf must bind campaign, allocation index, recipient and amount; root rotation must preserve consumed indices within the campaign. |

## Execution and upgrade boundaries — October19,2026

| Lab | Learning objective |
|---|---|
| [15 — Transient frame lifetime](labs/15-transient-frame-lifetime/README.md) | Reject nested entry while allowing a later independent call in the same transaction. Reverted frames restore their entry checkpoint, including descendant writes. |
| [16 — Code and storage context](labs/16-code-storage-context/README.md) | A delegated write changes the selected execution owner's storage, not the implementation's storage; sender identity and static context are tracked separately. |
| [17 — Packed layout compatibility](labs/17-packed-layout-compatibility/README.md) | Every preexisting flat unsigned field keeps its slot, bit offset and width across an accepted schema extension, using stable field names as identity. |
| [18 — Atomic upgrade migration](labs/18-atomic-upgrade-migration/README.md) | On migration rejection the complete modeled proxy state is unchanged; on success the new implementation and version agree while owner, balances and total are preserved. |

## Event acceptance and bounded progress — October 29, 2026

- [19 — Canonical finality](labs/19-canonical-finality/README.md): distinguish observed events from trusted canonical/finalized eligibility before consuming replay keys.
- [20 — Bounded progress](labs/20-bounded-progress/README.md): bounded work and atomic prefix checkpoints; permanent poison jobs remain an explicit limitation.

These two models were prepared October 26 and first published October 29; do not count the rerun as two additional labs.

## Acceptance boundaries — November 2, 2026

| Lab | Distinct learning objective |
| --- | --- |
| [21 — Execution price bounds](labs/21-execution-price-bounds/README.md) | Deadline and caller minimum protect different dimensions; rejected trades preserve the selected ledgers. |
| [22 — Rate-limit envelope](labs/22-rate-limit-envelope/README.md) | Refill credit and checkpoint time commit together; bursts differ from rolling-window limits. |
| [23 — Token return boundary](labs/23-token-return-boundary/README.md) | Call success, accepted return data and economic receipt are distinct claims. |
| [24 — Unambiguous intent encoding](labs/24-unambiguous-intent-encoding/README.md) | Preserve dynamic-field boundaries before hashing; encoding does not replace replay policy. |


## State transitions and resource bounds — November 5, 2026

- [Allowance update race](labs/25-allowance-update-race/README.md): A stale allowance replacement must not silently create a fresh spending budget after an intervening spend.
- [Monotone nonce bitmap invalidation](labs/26-nonce-bitmap-invalidation/README.md): Invalidating a nonce repeatedly must never make it usable again; neighboring words and owners remain independent.
- [Timelock readiness snapshots](labs/27-timelock-ready-snapshot/README.md): Changing the delay for future operations must not retroactively accelerate an already scheduled operation.
- [Call gas forwarding bound](labs/28-call-gas-forwarding-bound/README.md): A requested child gas budget is not a delivered budget; check the capped allocation against a required minimum before recording success.

## Quorum and batch accounting — November 9, 2026

- [Distinct signer quorum](labs/29-distinct-quorum/README.md): An accepted bundle contains no repeated signer identity, every attestation matches the intended digest, and its distinct member count reaches the configured threshold.
- [Weighted quorum configuration](labs/30-weighted-config/README.md): Every accepted configuration has positive uint64 weights, a positive reachable threshold and a total weight within uint64. Rejection preserves the previous entire configuration.
- [Batch value budget](labs/31-batch-value-budget/README.md): The total newly credited allocation never exceeds this call's incoming value. Rejected batches leave both modeled ledgers unchanged.
- [Refund ownership after partial failure](labs/32-refund-ownership/README.md): Each payer's new refund equals incoming value minus successful allocated expenditure. Prior funds and other payers' refunds never become the latest payer's refund.

## Arithmetic and historical voting — November 12, 2026

- [Full-precision multiply/divide](labs/33-full-precision-muldiv/README.md): For valid uint256 inputs and nonzero d, the accepted floor q satisfies q*d <= x*y < (q+1)*d. Ceiling has the corresponding upward bound. Reject if the selected result, not merely the intermediate product, exceeds uint256.
- [Signed division semantics](labs/34-signed-division-semantics/README.md): The checked int256 quotient truncates toward zero; a=q*b+r, abs(r)<abs(b), and nonzero r has a's sign. Reject division by zero and MIN/-1. Mathematical floor is a separate explicitly selected policy.
- [Closed checkpoint history](labs/35-checkpoint-history/README.md): For a closed timepoint t, lookup returns the last value whose checkpoint key is <=t, or zero before any checkpoint. Writes use a trusted nondecreasing clock, coalesce within a tick and cannot change already closed historical answers.
- [Proposal-bound voting weights](labs/36-proposal-vote-snapshot/README.md): Every accepted vote reads the same proposal-selected historical timepoint, only after it is closed and using matching clock units. Each voter is counted once per proposal. Source/weight/tally failures leave both tally and voter markers unchanged.



## Result processing and recovery controls — November16,2026

- [Return-data copy bound](labs/37-returndata-copy-bound/README.md): Bound the caller-side copy before allocating the returned bytes, on both success and failure.
- [Canonical dynamic ABI policy](labs/38-canonical-dynamic-abi/README.md): Reject truncated, overlapping-head, gapped, oversized or noncanonical input before accepting exactly one (uint256, bytes) encoding.
- [Two-step owner handover](labs/39-two-step-owner-handover/README.md): Separate nomination from authority: only the current pending candidate can accept; replacement or cancellation invalidates the old candidate.
- [Pause policy matrix](labs/40-pause-policy-matrix/README.md): Enforce every funding path during pause while preserving fixed-claim withdrawal under an explicitly selected escrow policy.


## Token transitions and authenticated inputs — November19,2026

- [Token approval lifetime](labs/41-token-approval-lifetime/README.md)
- [Ordered token batch accounting](labs/42-ordered-token-batch/README.md)
- [Trusted forwarder context](labs/43-trusted-forwarder-context/README.md)
- [Contract signature result validation](labs/44-contract-signature-result/README.md)



## Transaction phases and fee commitments — November23,2026

- [Authorization phase persistence](labs/45-authorization-phase-persistence/README.md): Execution rejection preserves processed delegation and nonce changes while discarding execution storage.
- [Warm access rollback](labs/46-warm-access-rollback/README.md): A reverted child loses access-set additions made inside that child; the CALL target warmed in its caller remains warm unless that caller later reverts.
- [Execution fee settlement](labs/47-execution-fee-settlement/README.md): For admitted fixtures, effective price never exceeds the cap; burned base plus producer priority equals the charged execution fee; maximum-reservation release is nonnegative.
- [Blob fee admission](labs/48-blob-fee-admission/README.md): Admission checks both independent price caps and combined maximum commitments; actual blob charge is unchanged by execution success or failure.



## Account capabilities and contract lifecycle — November26,2026

- [Token account identity](labs/49-token-account-identity/README.md): Accept a debit only from the configured initialized token account, owned by the expected token program, with the expected mint and authority and a present authority signer.
- [CPI capability forwarding](labs/50-cpi-capability-forwarding/README.md): Forward only the accounts and signer/writable privileges required by the selected trusted CPI, within the caller ceiling.
- [SELFDESTRUCT lifecycle](labs/51-selfdestruct-lifecycle/README.md): Under selected EIP-6780 semantics, distinguish balance movement from deletion and defer same-transaction creation deletion until finalization.
- [Creation occupancy and prefunding](labs/52-creation-occupancy/README.md): Admit selected creation when destination nonce is zero and code empty, independently of prefunded balance; establish nonzero nonce before constructor recursion.


## Copy semantics and deployment gates — November30,2026

- [MCOPY overlap and expansion](labs/53-mcopy-overlap/README.md): Snapshot source bytes before an overlapping move; charge selected expansion before allocation; zero-length copies do not expand memory.
- [Return-data source bounds and replacement](labs/54-returndata-source-bounds/README.md): Check the complete source interval even for zero length; a subsequent call replaces the previous return buffer.
- [Initcode size and pre-execution metering](labs/55-initcode-metering/README.md): Reject oversized initcode in the correct selected context and charge rounded words before any constructor marker.
- [Returned runtime-code admission](labs/56-runtime-code-admission/README.md): Validate the returned runtime bytes, their legacy-format prefix and deposit budget before publishing a code artifact.


## Gas-accounting boundaries — December3,2026

- [SSTORE refund transitions](labs/57-sstore-refund-transitions/README.md): Track original/current/new values and signed refund deltas for a prewarmed slot; rejection preserves the whole local fixture.
- [Refund cap settlement](labs/58-refund-cap-settlement/README.md): Apply a selected transaction refund cap after execution; refund units cannot fund the next operation.
- [Access-list occurrence accounting](labs/59-access-list-occurrences/README.md): Charge supplied list occurrences while warming distinct address/key pairs; deduplicating execution sets must not deduplicate the bill.
- [Calldata floor admission](labs/60-calldata-floor/README.md): Distinguish ordinary intrinsic cost, a calldata-dependent reservation floor and post-refund selected gas usage.



## Build trust and deterministic fee updates — December7,2026

- [Build identity reachability](labs/61-build-identity-reachability/README.md): A build identity with no direct sensitive read can still reach one through usable delegation edges.
- [Artifact snapshot promotion](labs/62-artifact-snapshot-promotion/README.md): The bytes promoted must be the same immutable bytes checked against an independently trusted manifest.
- [Blob price integer recurrence](labs/63-blob-price-integer-recurrence/README.md): Compute the selected EIP4844 integer recurrence exactly or raise a model work-limit error; never substitute a real exponential or return a partial price.
- [Execution base-fee update](labs/64-execution-basefee-update/README.md): For the selected ordinary post-activation EIP1559 update, upward change is at least1 while downward change may be0.



## Commitments and history lookups — December 10, 2026

- [Canonical RLP byte strings](labs/65-canonical-rlp-bytes/README.md)
- [Typed execution-request commitments](labs/66-typed-request-commitment/README.md)
- [Beacon-root timestamp identity](labs/67-beacon-root-timestamp-ring/README.md)
- [Execution-history admission window](labs/68-execution-history-window/README.md)



## Proof context and retained data — December 14, 2026

- [SSZ branch position and depth](labs/69-ssz-branch-position/README.md)
- [SSZ list length mixing](labs/70-ssz-list-length/README.md)
- [Scoped record projection](labs/71-scoped-record-projection/README.md)
- [Retained copy expiry](labs/72-retained-copy-expiry/README.md)



## Typed packing and integer envelopes — December 17, 2026

- [SSZ basic vector packing](labs/73-ssz-basic-vector-packing/README.md)
- [SSZ bitlist delimiter](labs/74-ssz-bitlist-delimiter/README.md)
- [SCALE compact u32 canonicality](labs/75-scale-compact-u32/README.md)
- [Bitcoin CompactSize bounds](labs/76-bitcoin-compactsize/README.md)
