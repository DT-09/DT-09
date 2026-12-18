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
