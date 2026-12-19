# DT—09 / Works

**Dhairya T. — research and engineering portfolio**

This index records selected work, the question behind each project, the implementation boundary, and the next proof required. It distinguishes implemented behavior from a research direction. Project names are identifiers, not evidence of originality.

## Portfolio thesis

I am interested in systems that make complex structure inspectable:

- How can mathematical structure be represented without erasing its semantics?
- How can software changes be traced through declared dependencies?
- How can autonomous execution remain bounded, auditable and recoverable?
- How can evidence remain connected to the conclusions drawn from it?
- How can a learner move from a question to a defensible understanding?

The common thread is not a single product. It is **explicit models, traceable reasoning and verifiable behavior**.

---

## I. Foundations and computational systems

### [Ortheon](https://github.com/DT-09/Ortheon) — structural computation

**Research question:** Can distinct mathematical structures share a computational substrate without being reduced to one generic graph abstraction?

**Implemented direction:** A Rust-first framework with typed finite structural models, including graphs, hypergraphs and binary relations; deterministic validation and structural analysis; and content fingerprints.

**What makes the question worth pursuing:** The design tension between reuse and semantic fidelity. A common interface is useful only if it does not silently erase the properties that distinguish the structures.

**Next proof:** Formalize invariants for each structure, test transformations against those invariants, and benchmark the cost of generic abstractions against specialized representations.

**Boundary:** The current kernel is a research foundation, not a universal theory of computation.

### [Vectrum](https://github.com/DT-09/Vectrum) — compatibility and impact analysis

**Research question:** Given two machine-readable interface contracts and a declared dependency graph, what compatibility conclusions can be justified—and which consumers may be affected?

**Implemented direction:** A Rust library and CLI for contract normalization, structural change classification, optional transitive dependency impact analysis, and evidence-bearing JSON reports.

**Design principle:** Unknown changes remain review-required. The tool does not infer runtime safety from a static schema comparison.

**Next proof:** Expand reference resolution and contract formats; validate classifications against a deliberately adversarial compatibility corpus; measure false-safe and false-breaking classifications.

**Boundary:** YAML, Protobuf, SQL DDL, complete external-reference resolution and runtime behavior are outside the documented current scope.

### [Vantage](https://github.com/DT-09/Vantage) — bounded workflow execution

**Research question:** How can a dependency graph execute concurrently without losing deterministic planning, bounded authority or a recoverable account of execution?

**Implemented direction:** A Go engine with stable DAG planning, bounded concurrent execution, registered handlers, cooperative cancellation, and an append-only JSONL journal with sequence numbers, checksums and fail-closed recovery.

**Next proof:** Property-based planner tests, crash-injection tests around journal writes, deterministic replay experiments and contention benchmarks.

**Boundary:** The documented handlers are registered Go functions. Workflow files do not execute arbitrary shell commands.

### [Phantom](https://github.com/DT-09/Phantom) — low-level packet-capture analysis

**Research question:** What useful offline network telemetry can be extracted by a small native executable operating directly against the Linux syscall ABI?

**Implemented direction:** An x86-64 Assembly analyzer for classic PCAP files, bounded protocol parsing, directional flow summaries and deterministic JSON output without libc or third-party runtime libraries.

**Next proof:** Differential testing against established packet-analysis tools, malformed-capture fuzzing, and explicit measurement of parser coverage and resource bounds.

**Boundary:** Passive offline analysis only. It does not capture live interfaces, transmit packets or perform active network operations.

---

## II. Intelligence, evidence and inquiry

### [AI Assurance Infrastructure](https://github.com/DT-09/ai-assurance-infrastructure) — authority and runtime assurance

**Research question:** How can a system evaluate whether an AI agent's observed or proposed actions remain within explicit authority, using evidence that can be inspected independently?

**Implemented direction:** A vendor-neutral protocol, deterministic policy evaluation, asset identity and versioning, evidence provenance, trust states, audit events, a benchmark surface and a reference runtime-control layer.

**Next proof:** Independent protocol review, adversarial policy tests, reproducible benchmark results and evaluation against realistic tool-use traces.

**Boundary:** Synthetic evaluation fixtures are not customer assessments or security certification. A protocol and reference implementation do not establish universal AI safety.

### [Vesper](https://github.com/DT-09/Vesper) — inquiry-led learning

**Research question:** Can a learning environment organize itself around a learner's question, while making the path through foundations, sources, hypotheses and revision visible?

**Implemented direction:** An adaptive inquiry workspace with editable learning paths, curated resources, learner-authored recall prompts and transparent heuristic recommendations.

**Next proof:** Evaluate whether learners retain concepts and transfer them to unfamiliar problems better than with a comparison workflow. Publish the study design before interpreting outcomes.

**Boundary:** The documented recommendation rules are heuristics, not validated measures of mastery or automated grading.

### [CommitmentGraph](https://github.com/DT-09/CommitmentGraph) — evidence-linked obligations

**Research question:** Can a business reconstruct what it committed to, what changed, what was delivered and what its records actually support?

**Implemented direction:** A self-hosted workspace linking commitments, dated events, source records and deterministic review findings, with source hashes and a relationship graph.

**Next proof:** Evaluate extraction and review workflows against annotated synthetic and consented real-world records; measure missing links, false findings and reviewer time.

**Boundary:** Findings are investigation leads, not proof of contractual breach, fault or financial loss.

---

## III. Applied engineering

### [STRATA](https://github.com/DT-09/Strata) — local-first visual data engineering

A browser-based visual SQL environment built around DuckDB-Wasm, worker execution and graph-planned pipelines. It supports local analytical files, SQL transformations, multiset comparison and workspace recovery.

**Next proof:** Larger-data benchmarks, query-plan observability, recovery tests and usability evaluation on real analytical tasks.

### [NODUS](https://github.com/DT-09/Nodus) — operational intelligence

A business operations system that turns sales data into evidence-backed priorities, review tasks and approval-gated follow-up drafts. Its documented foundation includes native CSV ingestion, deterministic pipeline analysis, persistent objectives and auditable agent runs.

**Next proof:** A complete end-to-end operating cycle on a realistic dataset, with measured detection quality, user-approved actions and independently inspectable outcomes.

### [LedgerTrace](https://github.com/DT-09/LedgerTrace) — accounts-payable exception evidence

A local-first AP workbench that compares supplier invoice lines with approved purchase orders and goods receipts, and can extend the evidence chain with supported payment, credit and PO-amendment records. It preserves source-row references, rule explanations and reviewable exception cases.

**Next proof:** Validate matching and exception logic against a labelled invoice/PO/receipt corpus, measure false positives and misses, and keep the local-first data boundary explicit.

### [Caseweft](https://github.com/DT-09/Caseweft) — accounts-receivable deduction investigation

A controlled AR workspace for validating deduction-register exports, reconciling linked invoice arithmetic, identifying inconsistent records and preparing evidence checklists.

**Next proof:** Evaluate case classification and reconciliation against manually adjudicated examples. Do not equate a flagged deduction with recoverable cash.

### [DealTie](https://github.com/DT-09/DealTie) — financial document consistency

An analyst workbench that extracts source-linked observations from transaction documents and compares selected metrics across a CIM, QoE report and valuation model.

**Next proof:** Build a labelled corpus of cross-document inconsistencies and measure extraction and review accuracy. It is not an audit or valuation opinion.

### [Migraven](https://github.com/DT-09/Migraven) — migration export verification

A C17 comparison engine for keyed CSV and JSONL exports, with exact selected-field comparisons, source-row references and evidence reports.

**Next proof:** Benchmark large exports, test malformed and adversarial input, and compare findings with known migration defects.

### [DatasheetDelta](https://github.com/DT-09/DatasheetDelta) — engineering revision intelligence

A structured-field comparison tool for supported technical document formats, with conservative unit normalization, source locations and reviewable change registers.

**Next proof:** Validate extraction against annotated engineering documents and quantify missed, duplicated and incorrectly normalized fields.

---

## IV. Research discipline

### Research method

Every project should earn its place through evidence. A repository is not considered a substantial portfolio work merely because it has a name, interface or ambitious description.

### The evidence standard

A serious project should contain:

1. **Problem statement** — a precise question and a reason existing approaches are insufficient.
2. **Prior art** — related work, references and a clear account of what is already known.
3. **Technical thesis** — the proposed mechanism or contribution, stated narrowly.
4. **Executable artifact** — a reproducible implementation, experiment or proof.
5. **Verification** — tests, baselines, adversarial cases or independent comparison.
6. **Results** — measured observations, including negative results.
7. **Limitations** — explicit conditions under which conclusions do not hold.
8. **Next experiment** — the highest-value unresolved question.

### What counts as a contribution?

A contribution may be a new representation, algorithm, invariant, architecture, dataset, measurement, benchmark, implementation technique or unusually clear empirical result. A new name, UI, prompt wrapper or technology combination is not automatically a contribution.

### How to read project status

- **Implemented:** the documented feature exists in the repository.
- **Tested:** an automated or reproducible test exercises it.
- **Measured:** a defined experiment produced reported results.
- **Independently reviewed:** another qualified person or implementation has examined it.
- **Proposed:** a direction, not a completed capability.

These labels should never be conflated.

---

## V. Current research priorities

The most valuable next step is not to start another repository. It is to deepen a small number of existing lines of work:

1. **Ortheon:** specify structural invariants and prove that core operations preserve them.
2. **Vectrum:** create an adversarial compatibility corpus and measure classification errors.
3. **Vantage:** establish crash-recovery and deterministic replay guarantees through fault injection.
4. **AI Assurance Infrastructure:** publish a reproducible benchmark with threat model, baselines and failure analysis.

A portfolio becomes distinctive when its projects accumulate evidence and build on one another—not when its repository count increases.

---

*Dhairya T. · DT—09*  
*Questions first. Models explicit. Results inspectable.*


---

## VI. Complete public repository register

This is the complete first-pass register of the public project repositories visible in the account inventory. It is intentionally blunt: a repository may be an experiment, a product prototype or an unfinished shell. All are not presented as equally mature.

| Repository | Portfolio role | First-pass status |
|---|---|---|
| [ai-continuity](https://github.com/DT-09/ai-continuity) | AI provider dependency and fallback-readiness analysis | Continuity scoring measures fallback readiness only; operator-reported financial exposure is a separate impact finding. Regression tests cover score invariance. Backend tests, Python compilation, frontend lint and production build all pass in CI. Next: calibrate against controlled outage and recovery exercises. |
| [ai-assurance-infrastructure](https://github.com/DT-09/ai-assurance-infrastructure) | Vendor-neutral AI assurance protocol, benchmark and control-plane foundation | Public protocol and benchmark are distinct from a concrete enforcement product. Needs conformance fixtures, independent implementations and adversarial test evidence; no certification claim. |
| [Vesper](https://github.com/DT-09/Vesper) | Inquiry-led adaptive learning environment | Repaired malformed escaped line breaks in the product documentation. Next: evaluate learning outcomes and recommendation usefulness with a defined study protocol, not more feature breadth. |
| [LedgerTrace](https://github.com/DT-09/LedgerTrace) | AP exception evidence control | README, product charter, public site and workbench now consistently identify LedgerTrace. It reconstructs PO-backed parked-invoice exceptions from invoice, PO, receipt and supported payment/credit/amendment exports. Keep its AP scope distinct from Caseweft's AR deduction workflow. |
| [VentureLabs](https://github.com/DT-09/VentureLabs) | Evidence-led venture validation workspace | Working browser-local workflow documented. Needs usability tests with founders and evidence that its experiment discipline improves decisions. |
| [IL-ROSSO](https://github.com/DT-09/IL-ROSSO) | Ferrari history and racing-culture atlas | Working editorial React application documented. Needs claim-by-claim source review and a carefully curated historical corpus. |
| [AurelDesktop](https://github.com/DT-09/AurelDesktop) | Native Windows desktop companion | Standalone desktop widget documented. Needs installation, accessibility, multi-monitor and safe-restore verification. |
| [DealTie](https://github.com/DT-09/DealTie) | Financial document consistency workbench | Defined analyst workflow and deterministic comparison semantics. Needs a labelled test corpus and measured extraction accuracy. |
| [Migraven](https://github.com/DT-09/Migraven) | Data migration export verification | C17 engine, CLI and evidence-reporting workflow documented. Needs benchmark corpus and independent comparison against known defects. |
| [DatasheetDelta](https://github.com/DT-09/DatasheetDelta) | Engineering revision comparison | Structured extraction and unit-aware comparison documented. Needs annotated engineering documents and measured extraction error. |
| [CommitmentGraph](https://github.com/DT-09/CommitmentGraph) | Evidence-linked commitment investigation | Repaired malformed escaped line breaks in the public usage documentation. Needs security review and multi-user isolation before handling external business data. |
| [KERNIQ](https://github.com/DT-09/KERNIQ) | Shopify contribution-aware commerce recommendations | Product analytics and Shopify integration documented. Needs end-to-end development-store verification, reproducible worker deployment and causal measurement of incremental impact. |
| [Vectrum](https://github.com/DT-09/Vectrum) | Structural API/schema compatibility and dependency impact | Added regression cases for type changes, enum narrowing, required fields, deprecation, unknown modifications, additions and removals. CI passed formatting, tests, release build and CLI smoke checks. Next: validate the policy corpus and measure false-safe/false-breaking rates. |
| [Ortheon](https://github.com/DT-09/Ortheon) | Formal structural computation | README now separates implemented graph, hypergraph and relation operations from open research; Rust tests, Clippy and Coq proof compilation pass in CI. Next: formalize invariants and prove/refine core operations. |
| [Strata](https://github.com/DT-09/Strata) | Local-first visual SQL and data engineering | Browser-local DuckDB-Wasm workflow documented. Needs large-file, browser and recovery benchmarks. |
| [Vantage](https://github.com/DT-09/Vantage) | Deterministic, fault-aware workflow runtime | Journal validates event vocabulary and required fields on append and recovery. CI passed formatting, vet, race-enabled tests and builds. SHA-256 checksums detect accidental corruption, not adversarial rewriting. Next: prove crash recovery with fault injection. |
| [Phantom](https://github.com/DT-09/Phantom) | Passive PCAP analysis in x86-64 Assembly | Repaired malformed escaped line breaks in the product and engineering links. Next: add fuzzing and differential validation against independent analyzers. |
| [Aurelis](https://github.com/DT-09/Aurelis) | Agent authority contracts and runtime policy enforcement | Concrete authority evaluator and optional Python wrapper; it is not a universal enforcement point. Needs adversarial evaluation, external identity-backed approvals and a clear deployment boundary. |
| [Aeris](https://github.com/DT-09/Aeris) | Compressed-air utility intelligence | Early software core with synthetic telemetry and transparent calculations. Hardware, field validation and diagnostic accuracy remain unproven. |
| [CRARD](https://github.com/DT-09/CRARD) | Product-security reporting readiness and casework | Repaired malformed escaped line breaks in the case-pack and SBOM utility documentation. Next: source-current regulatory review and independent fixture validation. |
| [Shakespeare](https://github.com/DT-09/Shakespeare) | Esoteric-language programming experiment | Small Shakespeare Programming Language Fibonacci program. Keep as a compact experiment; verify execution against a known interpreter. |
| [Caseweft](https://github.com/DT-09/Caseweft) | Accounts-receivable deduction evidence workbench | README documents CSV deduction intake, invoice-level arithmetic reconciliation, evidence checklists and reviewer handoff. Next: verify those claims against the current implementation and test fixtures; do not claim customer-validated recovery outcomes. |
| [Nodus](https://github.com/DT-09/Nodus) | Business commitment and revenue execution system | Early product. Define one complete user workflow and demonstrate signal-to-evidence-to-action-to-verification before claiming autonomous intelligence. |
| [AVIA](https://github.com/DT-09/AVIA) | Not yet established | Repository was empty in the account inventory. Do not present it as a project until a real problem and first tested artifact exist. |

The profile repository `DT-09/DT-09` is the portfolio index itself and is not counted as a separate project. Private repositories are intentionally not described here.

## VII. Repository identity problems to resolve

Three problems should be fixed before adding more projects:

1. **LedgerTrace / Caseweft differentiation:** this identity collision is now corrected. LedgerTrace is the AP exception evidence workbench; Caseweft is the AR deduction investigation and recovery-preparation workspace. Keep their buyers, data models, workflows and public positioning distinct.
2. **Aurelis / AI Assurance Infrastructure boundary:** keep Aurelis as the concrete authority-assurance product and AI Assurance Infrastructure as the vendor-neutral protocol, benchmark and control-plane foundation. Treat them as separate codebases until a tested integration contract exists.
3. **ai-continuity / AVIA:** AI Continuity now has a deterministic fallback-readiness engine with regression coverage; its next proof is calibration against outage exercises. AVIA remains an empty repository, so its purpose must be defined before implementation rather than invented from the name.

## VIII. What makes each repository a real asset

The next pass should not mass-produce README prose. For each repository, complete these deliverables:

- **One-sentence thesis:** a specific problem and the project's distinct answer.
- **Mechanism diagram:** actual architecture, not decorative clip art.
- **Runnable proof:** clean-checkout commands and a synthetic example.
- **Test evidence:** meaningful unit, integration, boundary and failure tests.
- **Comparative evidence:** baseline, benchmark or competing method where relevant.
- **Artifact:** a CLI, library, working app, dataset, report, protocol, proof or reproducible experiment.
- **Honest maturity label:** experiment, prototype, evaluation-stage or production-ready, supported by evidence.
- **Next research question:** one unresolved technical challenge that would make the work meaningfully better.

Do not add features merely to make repositories look larger. The goal is to make each repository necessary, technically coherent and independently inspectable.
