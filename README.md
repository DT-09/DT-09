# Dhairya T.

I'm a student interested in physics, mathematics and the engineering of reliable software.

I use this account to build things, test ideas and keep a public record of what works. The projects range from small experiments to larger software systems. They are not all at the same stage, and I try to be clear about that.

My main interests are:

- **Mathematics and computation** — representing structures precisely and studying what can be computed from them.
- **Reliable software** — compatibility, execution, recovery and evidence.
- **AI systems** — authority, assurance and bounded tool use.
- **Applied engineering** — turning messy operational data into something people can inspect and act on.

## Projects I spend the most time on

### [Ortheon](https://github.com/DT-09/Ortheon)
A Rust library for finite graphs, hypergraphs and binary relations. It includes validation, traversal, connectivity, relation operations and a small CLI. The larger research question is how to share computational machinery without flattening the mathematics.

### [AI Assurance Infrastructure](https://github.com/DT-09/ai-assurance-infrastructure)
A protocol, benchmark and control-plane foundation for checking AI systems against explicit authority and evidence. The repository includes deterministic policy evaluation and runtime-control interfaces. It is not a safety certification.

### [Vantage](https://github.com/DT-09/Vantage)
A Go workflow engine. It plans task graphs, runs independent tasks with bounded concurrency and records execution events in a checksummed journal. Crash recovery and exactly-once effects remain open problems.

### [Vectrum](https://github.com/DT-09/Vectrum)
A Rust CLI for comparing machine-readable contracts and tracing possible impact through a dependency graph. Unknown changes are marked for review rather than assumed safe.

### [Strata](https://github.com/DT-09/Strata)
A browser-based visual SQL workspace built around DuckDB-Wasm. It runs local data pipelines, compares results and saves projects in the browser.

### [PHANTOM](https://github.com/DT-09/Phantom)
A passive classic-PCAP analyzer written in x86-64 Assembly. It reads capture files and emits protocol and flow summaries without libc or a third-party runtime.

## Other work

These projects address narrower problems. Some are usable prototypes; others are still early.

- **Finance and operations:** [LedgerTrace](https://github.com/DT-09/LedgerTrace) investigates AP invoice exceptions; [Caseweft](https://github.com/DT-09/Caseweft) structures AR deduction reviews; [DealTie](https://github.com/DT-09/DealTie) compares selected figures across transaction documents.
- **Data and engineering:** [Migraven](https://github.com/DT-09/Migraven) compares migration exports; [DatasheetDelta](https://github.com/DT-09/DatasheetDelta) compares structured engineering-document fields; [CommitmentGraph](https://github.com/DT-09/CommitmentGraph) links business obligations, events and evidence.
- **Learning and research:** [Vesper](https://github.com/DT-09/Vesper) is an inquiry-led learning workspace; [VentureLabs](https://github.com/DT-09/VentureLabs) helps structure venture assumptions and experiments.
- **Other experiments:** [AERIS](https://github.com/DT-09/Aeris), [Aurelis](https://github.com/DT-09/Aurelis), [AI Continuity](https://github.com/DT-09/ai-continuity), [KERNIQ](https://github.com/DT-09/KERNIQ), [IL ROSSO](https://github.com/DT-09/IL-ROSSO), [AUREL Desktop](https://github.com/DT-09/AurelDesktop), [CRARD](https://github.com/DT-09/CRARD) and [Shakespeare](https://github.com/DT-09/Shakespeare).

The full register is in [WORKS.md](WORKS.md). It records each project's current boundary and the next piece of evidence it needs.

## How I work

I prefer a small working implementation to a large claim. I try to make assumptions visible, keep outputs connected to their inputs, test failure cases and document what a tool cannot establish. A passing test suite is useful evidence, but it is not proof that a product is finished or that anyone needs it.

Most repositories here are independent experiments. Where two projects overlap, I want the boundary and any future integration to be explicit rather than implied.

## Tools

Python, Rust, Go, C/C++, JavaScript, TypeScript, SQL, Linux and Git.

---

*Dhairya T. · DT—09*
