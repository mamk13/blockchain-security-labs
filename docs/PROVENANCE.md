# Provenance

## November 2, 2026 — Labs21–24

Four original synthetic models and tests prepared with AI assistance for this maintained collection, based on main3a39875de60e026b22280a7c92bb7d0d4e991e65. No upstream code copied. Sources: Uniswap v2 router source (conceptual bounds), RFC3290 AppendixA.4 (token buckets), ERC20/OpenZeppelin documentation (return semantics), Solidity ABI documentation/EIP712 (encoding and replay boundaries). Existing owner content and prior lab source/tests retained. No incident discovery, sole-human-authorship, EVM execution or production validation claim.

## October 19, 2026 — Labs 15–18

Four new synthetic Python exercises were developed on remote main `7aec1fadfcee43538de8dfa599e568138e1a2d97`: transient frame lifetime, code/storage context, packed-layout compatibility, and atomic upgrade migration. References: EIP-1153, EIP-7, EIP-1967, Solidity documentation and OpenZeppelin upgrade guidance. No upstream implementation was copied. Existing owner edits and Labs 01–14 source/tests were retained. Documentation separates the specification, tested model, negative controls and exclusions; this is not a claim of incident discovery, sole human authorship, a production patch or bytecode validation.

Maintainer: Mohammad Khezer.

The first lab comes from the September 2026 Blockchain Security Review educational artifact. It uses original synthetic examples, not copied deployed protocol code. The initial repository publication retains the artifact's three Python source files and adds navigation, exercises and a dated validation record.

Claims about incident discoveries, independent exploit reproduction and production validation require their own evidence; maintenance of this repository alone does not establish them.

Preserve source attribution and license notices when adding third-party material. Commit history records actual changes; test records distinguish local runs from hosted CI. The project has not yet adopted an open-source license.

Lab 03 was prepared October 5, 2026 and prepared for publication October 6. It is an original synthetic model inspired by the public CWA-2026-006 advisory. No Wasmer, wasmvm or wasmd code was copied, and no native escape was reproduced.

Lab 04 was prepared October 5, 2026 and published October 7, 2026. It is an original synthetic deployment-policy model based on the public CWA-2026-006 advisory. No Wasmer, wasmvm or wasmd source was copied. The lab is not a production attestation service, updater, upstream patch or exploit replay.

Lab 05 was prepared October 8, 2026. It is an original synthetic oracle-consumer model based on Chainlink's public EVM Data Feeds documentation. No Chainlink contract or deployed protocol source was copied. The lab is not a production feed adapter, oracle recommendation, incident reconstruction or deployed patch.

Lab 06 was prepared October 8, 2026. It is an original synthetic share-accounting model based on EIP-4626 and OpenZeppelin's public ERC-4626 guide. No OpenZeppelin contract or deployed vault source was copied. The lab is not an ERC-4626 implementation, audited vault, deployed patch or exploit replay.

Labs 07 and 08 were developed October 12, 2026 as original synthetic Python models. Sources: ERC-1271 and OpenZeppelin's public SignatureChecker/Initializable documentation. No protocol or library code was copied. Lab 07 tests current authorization policy; Lab 08 tests initialized-instance registration. Neither is an EVM implementation, audited production component or exploit replay.



## October15,2026 — Labs09–14

Added six distinct educational exercises on epochs, authorization domains, callback ordering, payment liveness, received-amount credit and Merkle claim binding. Built on remote main a67ab76a84461239e16279a02de658b48eed117c; existing owner changes and source/test files preserved. Sources are references, not installed dependencies or copied implementations. Individual READMEs distinguish trusted fixtures, negative controls, guarantees and excluded behavior. No incident reconstruction, production patch, sole-authorship claim or live financial testing is asserted.

## November 12, 2026 — Labs33–36

Four original synthetic models, tests and educational articles prepared with AI assistance on main 8d5d02ff383742c4bb0bac11a4f5b1a3341bd155. Primary references inspected: OpenZeppelin v5.4.0 Math, Checkpoints and Governor; Solidity 0.8.30 types; ERC-5805 and ERC-6372. No upstream implementation copied. OpenZeppelin reference code is MIT-licensed (Math credits Remco Bloemen and Uniswap); ERC texts have CC0 notices. Existing repository license status is unchanged. No sole-human-authorship, incident discovery, exploit replay, compiler/VM execution or production-validation claim. Existing owner content and all previous lab sources retained.




## November16,2026 — Labs37–40

Four original AI-assisted synthetic Python exercises built on main2016e1d81fcc7e9fa037e9b628f3f621aa51e3ac. Primary references: EIP211, Solidity0.8.30 ABI specification and OpenZeppelin Contracts v5.4.0 Ownable2Step/Pausable. No upstream implementation copied; MIT/CC0 notices on references are retained as attribution, not adopted as this repository's license. Existing owner content and Labs01–36 remain unchanged. No incident reconstruction, sole-human-authorship, EVM execution, production patch or live financial testing claimed. Article files are prepared for the separate authorized Medium publisher; final publication and URL verification belong to that publisher.


## November19,2026 — Labs41–44

Four original AI-assisted synthetic Python models and tests built on main c223ac542b67cb5fb643a77a22076943604ba260. References inspected: ERC721, ERC1155, ERC2771 and ERC1271 specifications (CC0 notices); no upstream implementation copied. Existing owner text and Labs01–40 sources/tests preserved. No sole-human-authorship, incident discovery, exploit replay, compiler/VM execution or live financial testing claimed. Standard-library CPython3.12.14 only. Receiver hooks, cryptography and complete standard implementations are explicitly excluded. Lab44's strict ABI-padding response policy is selected consumer policy, not a universal interoperability claim. Repository license remains unselected. Medium publisher owns final native scheduling/publication and actual URL verification.



## November23,2026 — Labs45–48

Original AI-assisted Python models and tests built on main1cb8cf93b779abcc117c2c0a7cc6ce20585ba034. Primary references: EIP7702,2929,1559,4844 (CC0 notices). No upstream implementation copied. These are distinct selected protocol-phase and fee-accounting exercises, not extensions counted twice. Existing owner text and Labs01–44 retained. CPython3.12.14, standard library only. No EVM, cryptography, RPC, blob/KZG validation, incident reconstruction or production patch. Repository license remains unselected. Separate Medium publisher owns native publication and actual URL verification.



## November26,2026 — Labs49–52

Four original AI-assisted synthetic Python models built on main57d01af2ba57beb901df6727533bebd7a7c5370b. Primary references: Solana token-account/transfer/CPI documentation; EIP-6780 (Ballet, Buterin, Feist; CC0), EIP-1014 (Buterin) and its EIP-684/EIP-161 clarifications. No upstream implementation copied; reference notices do not select a repository license. Local CPython3.12.14 standard-library validation is distinct from hosted CI. No real signature, PDA derivation, CREATE2 hash, VM/client execution, RPC, exploit reproduction, financial transaction or sole-human-authorship claim. All Labs01–48 and existing owner material retained.


## November30,2026 addition

Labs53–56 are original AI-assisted synthetic Python exercises based on EIP5656, EIP211, EIP3860, EIP170 and EIP3541. Reference authors retain attribution in the linked specifications. No upstream implementation copied; repository license selection remains unchanged. Runtime CPython3.12.14; standard library only. No RPC, real transaction or EVM execution. Validation is separately dated in VALIDATION_20261130.md.


## December3,2026 — Labs57–60

Four original AI-assisted synthetic Python exercises built on main6c592f015ac2c7513ba795201480f332ef5dc8c0. Primary references inspected: EIP2200,2929,3529,2930,7623 (CC0 notices; no upstream implementation copied). Existing owner content and Labs01–56 sources/tests retained. Actual local runtime CPython3.12.16; existing hosted workflow remains pinned to3.12.14. No sole-human authorship, incident discovery, exploit replay, EVM/client validation, cryptography, RPC or financial transactions. Gas quantities are scoped model values rather than measured transaction costs. Existing repository license remains unselected; no tag/release. Separate Medium publisher owns native publication and actual URL verification.



## December7,2026 — Labs61–64

Four AI-assisted educational exercises built on main a14069a4e5828a171673f85595bb0f166006ff1f. Labs61/62 are original finite Python models informed by Klever's December4 primary report, official Cargo build-script documentation, Google Cloud service-account impersonation documentation and SLSA v1.2 artifact verification. No Rust, IAM or SLSA implementation copied. Google documentation retains CC BY4.0/Apache2.0 notices on its own prose/examples; these are linked references, not an adopted repository license. Labs63/64 implement selected algorithms derived from the CC0 EIP4844/EIP1559 reference formulas, with specification authors credited in those sources; they are not claimed as independently invented pricing algorithms. Input checks, work-limit policy, negative controls and tests are educational additions. Existing repository license remains unselected.

All Labs01–60 sources/tests and existing owner text preserved apart from the narrowly verified old Medium cross-link correction and appended current status. Actual local runtime CPython3.12.16; hosted workflow remains pinned to3.12.14. No actual cloud access, credential operations, real build, signature verification, SLSA certification, EVM/client execution, on-chain transaction, incident discovery, exploit replay or production patch. Test evidence is separately dated; article final publication remains publisher-owned.



## December 10, 2026 — Labs65–68

Four original AI-assisted synthetic educational Python models, tests, exercises and solutions. Primary conceptual references inspected: ethereum.org RLP serialization; EIP7685 execution requests; EIP4788 beacon roots; EIP2935 execution hash history. EIP authors/CC0 and ethereum.org contributors credited in each lab. No upstream implementation copied and no repository license selected. The type-group uniqueness and RLP resource limit are selected lab policies, not complete fork rules. Small ring sizes accelerate local fixtures; they are not mainnet configuration claims. No signatures, live RPC, financial transactions, EVM/consensus execution, exploit reproduction, production patch or sole-human authorship. Local CPython3.12.16 evidence is separate from pinned CPython3.12.14 hosted CI.



## December 14, 2026 — Labs69–72

Four original AI-assisted synthetic educational Python models, tests, exercises and solutions. Labs69/70 independently derive selected SHA256 branch and length-mixing behavior from Ethereum consensus-specs v1.4.0 SSZ documentation (Ethereum contributors, CC0); no upstream implementation copied. This pinned snapshot is not a current-fork assertion. Labs71/72 are independent defensive fixtures informed by OWASP authorization/logging guidance; the separately attributed Stacked incident report is context for the article, not implementation provenance or evidence of an export defect. All author/source links appear in the lab READMEs. No repository license selected. The chosen depth/list/page bounds are exercise policies. Trusted root/schema/context, monotonic clock, complete known inventory and truthful deletion acknowledgments are assumptions, not tested infrastructure guarantees. No real records, filesystem deletion, RPC, signatures, deployed exploit, intrusion or financial transaction. Actual local CPython3.12.16 evidence is separate from pinned CPython3.12.14 hosted CI.



## December 17, 2026 — Labs73–76

Original AI-assisted independent educational implementations, tests, exercises and solutions. No upstream code copied. Primary pinned references inspected: Ethereum consensus-specs v1.4.0 SSZ (CC0), Parity Technologies parity-scale-codec v3.7.5 compact.rs (Apache-2.0), Bitcoin Core v28.0 serialize.h (MIT). Authors credited and links provided in each README. Referenced licenses do not choose a license for this repository. Historical reference snapshots are deliberate, not latest-version claims. Selected vector/list caps and exact-envelope policy are explicit. No network, RPC, client conformance, Rust/C++ execution, exploit, production patch or personal discovery claimed.
