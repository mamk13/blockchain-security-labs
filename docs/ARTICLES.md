# Article index

## November 2, 2026 — acceptance boundaries

Finished educational articles delivered for manual Medium publication; no published URL claimed:

- **A Deadline Is Not a Price Limit—and a Rate Limit Is Not a Loss Limit** — Labs21/22: execution bounds and refill accounting.
- **The Call Succeeded. Did the Intended Transfer Happen?** — Labs23/24: result semantics and unambiguous field encoding.

AI-assisted educational text and original synthetic models, not incident reconstructions or production patches.

## October 19, 2026 — execution context and upgrade state

Two evergreen educational articles are prepared for manual Medium publication; no publication URL is claimed:

- **The Code Ran. Whose State Changed?** — [Lab15](../labs/15-transient-frame-lifetime/README.md) and [Lab16](../labs/16-code-storage-context/README.md), distinguishing code identity, storage ownership and transient-state lifetime.
- **An Upgrade Can Succeed While the State Becomes Wrong** — [Lab17](../labs/17-packed-layout-compatibility/README.md) and [Lab18](../labs/18-atomic-upgrade-migration/README.md), distinguishing layout compatibility, transition atomicity and semantic postconditions.

These are educational models, not EVM implementations or incident replays. The finished article files are delivered separately for author review and manual publication.

## Valid Yesterday, Revoked Today: Why Cached Authorization Is Not Execution Permission

- [Read the Medium article](https://mamk13.medium.com/valid-yesterday-revoked-today-why-cached-authorization-is-not-execution-permission-29d4030ac1f1). Publication reported and URL supplied by the author; cross-link recorded October 13, 2026.
- Live public title, Mohammad Khezer byline, article body and displayed October13,2026 publication date verified November2,2026. This is an existing article, not a new November completion.
- Evergreen educational review prepared October 12, 2026.
- Companion [Lab 07](../labs/07-revocable-authorization/README.md) tests changing authorization state, rejection integrity and recovery.
- Separate practical exercise: [Lab 08](../labs/08-initialization-boundary/README.md), initialization before instance publication.
- ERC-1271 and OpenZeppelin documentation are conceptual references; these Python models implement neither standard nor library.
- No incident, affected deployment, loss, exploit replay or production remediation is claimed.


## Fresh Is Not Synchronized: The Oracle Checks a Timestamp Alone Cannot Prove

- [Read the Medium article](https://mamk13.medium.com/fresh-is-not-synchronized-the-oracle-checks-a-timestamp-alone-cannot-prove-c8513e30b328). Publication reported and URL supplied by the author October 9, 2026.
- Educational review prepared October 8, 2026.
- Companion: [Lab 05](../labs/05-oracle-age-skew-units/README.md), a synthetic age, cross-feed skew and decimal-normalization model.
- Primary technical reference: [Chainlink's EVM Data Feeds guide](https://docs.chain.link/data-feeds/using-data-feeds).
- This lab does not inspect a live feed or reproduce an incident. Its thresholds are illustrative application policy.
- Related exercise: [Lab 06](../labs/06-share-accounting-rounding/README.md) covers distinct ERC-4626-style preview, rounding and empty-vault accounting invariants.

## A Smart Contract Sandbox Is Only as Strong as Its Compiler Boundary

- [Published Medium article](https://medium.com/@mamk13/a-smart-contract-sandbox-is-only-as-strong-as-its-compiler-boundary-e48ed3c01e61), supplied by the author October 5, 2026.
- Disclosure review of CWA-2026-006, publicly disclosed September 28, 2026.
- Companion: [Lab 03](../labs/03-sandbox-boundary/README.md), a synthetic capability-boundary model.
- Operational exercise: [Lab 04](../labs/04-runtime-version-gate/README.md), a release-pair and runtime-parity gate.
- These educational models do not reproduce the Wasmer defect or replace the upstream patches.

## The Upgrade Path Is Part of Your Security Boundary

- Preliminary review of the September 22, 2026 Neutron incident, drafted September 28.
- [Published Medium article](https://mamk13.medium.com/the-upgrade-path-is-part-of-your-security-boundary-19d45c9b508f). Current title, Mohammad Khezer byline, November16 publication date and public body read December7,2026; this existing publication is not a new December completion.
- Companion: [Lab 02](../labs/02-upgrade-intent/README.md), an independent educational model of action binding and delays.
- Payload substitution is not established as the Neutron root cause. No chain-specific patch or exploit replay is claimed.

## One Deposit, Two Valid Requests: The Backing Invariant an Amount Check Cannot Prove

- Type: educational review, originally prepared September 21, 2026.
- Companion: [Lab 01](../labs/01-backing-and-replay/README.md).
- [Read the Medium article](https://mamk13.medium.com/one-deposit-two-valid-requests-the-backing-invariant-an-amount-check-cannot-prove-917230f79e10). Publication reported by the author on September 28, 2026.
- Scope: fee arithmetic and source-event consumption; no historical exploit replay.

## Symbiosis Bitcoin Bridge: When a Valid Signature Carries an Invalid Amount

- [Published Medium article](https://mamk13.medium.com/symbiosis-bitcoin-bridge-when-a-valid-signature-carries-an-invalid-amount-b84f3b0dd01b).
- Related reading only. Lab 01 is not the protocol's source or an upstream patch and does not assert replay as the incident's root cause.
- Do not treat the article's incident claims as independently verified by these tests.

## Technical reference

[EIP-712](https://eips.ethereum.org/EIPS/eip-712) specifies typed-data signing and leaves replay protection to applications. This Python lab does not implement EIP-712.



## October15,2026 — finished educational article handoffs

Manual publication pending; no published URLs supplied for these new drafts.

- **A Nonce Is Not a Boundary: Separating Replay, Cancellation and Domain Scope** — [Lab09](../labs/09-authorization-epochs/README.md) and [Lab10](../labs/10-domain-separated-permits/README.md).
- **A Payment Can Be Safe to Repeat and Still Impossible to Finish** — [Lab11](../labs/11-callback-settlement/README.md) and [Lab12](../labs/12-payment-liveness/README.md).
- **Prove the Recipient, Measure the Receipt: Two Boundaries in Token Distribution** — [Lab13](../labs/13-received-amount-credit/README.md) and [Lab14](../labs/14-merkle-claim-binding/README.md).

All three are evergreen educational analyses, not reports of newly discovered incidents. Their Python models do not implement EIP-712, ERC-1271, EVM execution, SafeERC20 or OpenZeppelin MerkleProof. The first authorization lifecycle article above retains its author-supplied URL; a browser access restriction on October15 prevented independent live article-content verification.

## November 12, 2026 — arithmetic and historical voting

Finished evergreen educational articles delivered for manual Medium publication. No new published URL claimed:

- **The Answer Fits. The Intermediate Does Not.** — [Lab33](../labs/33-full-precision-muldiv/README.md) and [Lab34](../labs/34-signed-division-semantics/README.md): wide intermediates and signed division semantics.
- **A Vote Needs a Timepoint, Not Just an Address** — [Lab35](../labs/35-checkpoint-history/README.md) and [Lab36](../labs/36-proposal-vote-snapshot/README.md): historical lookup and proposal-selected voting weights.

AI-assisted original synthetic examples, not incident reconstructions or verified production implementations.




## November 16, 2026 — result processing and recovery controls

Two finished evergreen educational source articles prepared for the separate automatic publisher on Mohammad Khezer's own @mamk13 Medium profile. Final publication and actual URL verification are owned by that publisher. No new publication URL claimed:

- **A Successful Call Can Still Hand You an Unsafe Result** — [Lab37](../labs/37-returndata-copy-bound/README.md) and [Lab38](../labs/38-canonical-dynamic-abi/README.md): bounded return-data copying and a deliberately strict dynamic ABI policy.
- **Ownership and Pause Controls Need a State Machine** — [Lab39](../labs/39-two-step-owner-handover/README.md) and [Lab40](../labs/40-pause-policy-matrix/README.md): nomination/acceptance authority and an explicit fixed-claim emergency matrix.

AI-assisted text, original synthetic code and article-specific AI-generated covers. No incident reconstruction, EVM validation or production patch claimed. Prior historical manual-publication entries retain their provenance; current publisher authorization supersedes that older workflow.


## November19,2026 — token transitions and authenticated inputs

Two finished evergreen educational articles prepared for the separate automatic Medium publisher on @mamk13; no publication URL claimed:

- **A Token Transfer Must Update More Than the Owner** — Labs41/42: token-specific approval lifetime, current-owner operator scope and repeated-ID ordered batch accounting.
- **An Address in the Payload Is Not an Authenticated Sender** — Labs43/44: trusted-forwarder suffix extraction and contract-signature response interpretation.

Original AI-assisted synthetic code/text and article-specific generated conceptual covers. No incident reconstruction, complete ERC implementation, cryptographic/EVM validation or production patch. Previous historical publication labels remain for provenance; publisher must reconcile current live state/backlog before scheduling.



## November23,2026 — rollback boundaries and fee commitments

Two finished evergreen educational articles for the separate automatic Medium publisher on @mamk13; no public URL claimed:

- **A Failed Transaction Does Not Tell You What Rolled Back** — Labs45/46: authorization phase persistence and frame-scoped warm access rollback.
- **A Fee Cap Is a Commitment, Not the Final Bill** — Labs47/48: execution settlement and independent blob-fee admission.

Original AI-assisted synthetic code and text. No incident reconstruction, full client/EVM validation, signature or blob/KZG validation. Generated conceptual covers are embedded in local previews; live insertion/preview selection and native scheduling remain publisher-owned after live deduplication and oldest-first daily backlog reconciliation.



## November26,2026 — identity, capability and lifecycle

Two finished educational source articles for the separate automatic Medium publisher; no publication URL claimed:

- **The Account Is Real. Is It the Account You Meant?** — Labs49/50: token identity and CPI capability attenuation.
- **A Zero Balance Does Not Mean an Empty Address** — Labs51/52: EIP-6780 deletion timing and creation occupancy/prefunding.

Original AI-assisted educational models and text, not complete clients, Solana programs, incident reconstructions or production patches. Conceptual image placement verified locally; native Medium insertion, scheduling and actual URLs remain publisher-owned after live reconciliation. Preserve historical article status/provenance and owner edits.


## November30,2026 — copy semantics and deployment gates

Finished source handoffs, with local covers delivered separately. No native Medium date or publication URL claimed. The separate automatic publisher was paused November28 because its required local-browser control was unavailable; this does not remove publication authorization. Existing backlog and ambiguous submissions must be reconciled before scheduling any newer source.

- **Zero Bytes Still Need the Right Boundary** — Labs53/54; overlap, memory expansion, finite return-data source ranges and buffer replacement.
- **A Constructor Finished. Is Its Code Admissible?** — Labs55/56; independent initcode/runtime limits, rounded pre-execution words, selected legacy prefix and atomic artifact admission.

These are educational Python models, not EVM conformance tests, exploit replays or deployment patches. Sources retain primary references, actual November30 tests, assumptions, attribution and AI-assistance disclosure.


## December3,2026 — refund and transaction-cost boundaries

Two finished evergreen source articles are delivered separately to the Medium publisher; no verified public URL:

- **Refund Credit Is Not Execution Gas** — Labs57/58: signed storage-write refund deltas and aggregate settlement caps.
- **The Set Is Unique. The Bill Is Not.** — Labs59/60: access-list occurrence accounting and selected ordinary-call calldata-floor admission.

Original AI-assisted educational code/text and article-specific conceptual covers. Local embedding must be verified separately; no native Medium insertion, schedule or publication is asserted here. Publisher was recorded paused November28; editorial does not independently resume it. No current-chain fork, complete transaction estimator or exploit replay claim.



## December7,2026 — build trust and deterministic fee updates

Two finished source articles are delivered separately to the authorized Medium publisher; no new publication URL or native reservation is asserted:

- **The Compiler Was the Entry Point. The Credentials Made It a Wallet Incident.** — a preliminary attributed review of Klever's December2 incident, using its December4 primary report. Companion Labs61/62 test finite identity reachability and immutable artifact promotion. They do not reconstruct the reported infrastructure or Rust payload.
- **A Fee Quote Is Not a Price-Update Rule** — Labs63/64: the selected EIP4844 integer recurrence and ordinary post-activation EIP1559 base-fee arithmetic. Historical parameters and artificial boundary fixtures are explicit; no current-chain fee quote or client-conformance claim.

Current owner coordination supersedes the older November28 pause statements: Medium publisher is enabled again as freshly read December7, after the December6 recovery. Existing Upgrade Path story19d45c9b508f and Fresh Is Not Synchronized storyc8513e30b328 are live existing items, not backlog candidates. Event-settlement draft14e07a2ffed8 is the sole saved draft reported by the December6 publisher handoff, with no verified reservation then; publisher must reread the existing editor and current queue before acting. Interactive recovery does not prove unattended availability. Local editorial browser bootstrap again failed before tab/account metadata; no Medium or LinkedIn native change was attempted here.

Original AI-assisted text/code and article-specific generated conceptual covers are disclosed. Local embedding and cover inspection are documented in the editorial package; live Medium insertion/preview selection, oldest-first daily backlog scheduling and actual URLs remain owned by the separate publisher. No Rust/compiler execution, cloud experiment, exploit replay, EVM/client validation, financial transaction or sole-human authorship claimed.



## December 10, 2026 — commitments and history identity

Two finished illustrated educational source articles prepared for the separate personal-profile Medium publisher. Native eligibility, insertion/preview, scheduling and actual URL verification remain that publisher's responsibility; no publication URL claimed:

- **A Hash Commits to Bytes. It Does Not Choose Their Meaning.** — Labs65/66: canonical scalar RLP and typed opaque request commitments. These are distinct formats, not a proposal to RLP-encode EIP7685 requests.
- **A Ring-Buffer Position Is Not a Historical Identity** — Labs67/68: exact timestamp tags versus trusted sequential block-number admission and activation-time empty history.

Original AI-assisted articles/models and inspected conceptual AI-generated covers. Python tests only; no client conformance, EVM execution, finality proof, exploit replay or deployed patch claimed. Existing live articles, owner changes, old validation dates and all prior source statuses remain preserved.



## December 14, 2026 — proof context and retained data

Two finished illustrated source articles prepared for the separate personal-profile Medium publisher. No native Medium reservation or publication is asserted:

- **A Valid Merkle Branch Can Still Answer the Wrong Question** — Labs69/70: exact branch depth and independently selected position, plus length mixing for the selected List[Bytes32, limit] schema. References are explicitly pinned to consensus-specs v1.4.0, not asserted to be the latest deployed fork.
- **The Backup Outlived the Task. The Data Exposure Outlived the Boundary.** — attributed preliminary review of Stacked's December3–4 incident, using its December9 report with December11 correction. Labs71/72 independently illustrate record scoping before projection and expiry across known retained copies; they do not reconstruct Stacked's software or demonstrate a defect in its export logic.

Original AI-assisted text/code and conceptual AI-generated covers are disclosed. Local Python tests are distinct from hosted CI. No client conformance, live data retrieval, physical erasure, exploit reproduction, production patch or sole-human authorship claimed. Current Medium publisher is paused as freshly observed December14; editorial preserves its state and source handoff. Existing live stories and the original saved event-settlement draft must be reconciled by that publisher before any native action.



## December 17, 2026 — typed packing and integer envelopes

Two finished source articles for the separate Medium publisher; no native publication or reservation asserted:

- **The Serialized Bytes Are Not Always the Hash Input** — Labs73/74: basic uint16 vector packing and the distinction between bitlist framing and root input. Explicitly pinned SSZ v1.4.0 snapshot; not a current-fork certification.
- **Compact Is a Name, Not a Wire Format** — Labs75/76: selected SCALE Compact<u32> and Bitcoin CompactSize canonical widths, prefix consumption and separate resource admission. No Bitcoin transaction or Polkadot runtime validation.

AI assistance and conceptual cover generation are disclosed. Local Python tests and hosted CI are separate evidence. Publisher must inspect actual Published/Drafts/Scheduled and owner changes before any native action. Existing live stories and original event-settlement editor remain protected against duplicates.
