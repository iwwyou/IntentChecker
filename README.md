# IntentChecker

**IntentChecker** is a development-time, value-level numeric intent
validation tool for Solidity. Developers state the numeric relationship
they intend as `@During` / `@Post` annotations. IntentChecker checks
these annotations against interval states produced by abstract
interpretation. For each annotation it reports **Satisfied**,
**Warning**, or **Violated**, together with interval-based diagnostics.

This repository contains the reference implementation and the benchmark,
evaluation scripts, and experimental results for the paper:

> Inseong Jeon, Sundeuk Kim, Hyunwoo Kim, Hoh Peter In.
> **IntentChecker: An Intent-Model-Based Debugging Assistant for Mitigating
> Numeric Logic Errors in Solidity.**
> *Automated Software Engineering* 34(1), Article 15 (2027).
> Published online 9 December 2026.
> https://doi.org/10.1007/s10515-026-00705-x

IntentChecker builds on **SolQDebug** ([Jeon et al., *Automated Software
Engineering* 33(3), 86 (2026)](https://doi.org/10.1007/s10515-026-00618-9)).
It reuses SolQDebug's incremental, partial-fragment interval analysis and
extends it from a single contract to a multi-contract, single-transaction
scope.

---

## Overview

| | |
| :--- | :--- |
| **Target** | Numeric logic errors: transactions that complete without compile-time or runtime exceptions but violate an intended numeric relationship |
| **Scope** | One target function at a time, within a multi-contract deployment unit (inherited contracts and libraries). Single transaction only. |
| **Input** | Solidity source fragments (incremental source-code events), intent annotations, and debug annotations |
| **Output** | One judgment per intent annotation, plus a Violated Region and, for `Warning`, a Warning Shape |
| **Positioning** | An awareness tool, not an autonomous bug detector. It checks the intent the developer supplies; it does not infer what is buggy. |

### Intent annotations

| Annotation | Evaluated at | Snapshot qualifiers |
| :--- | :--- | :--- |
| `// @During <clause>` | the annotated statement (a program point) | `x(Before)`, `x(After)`, `x(Assign)` |
| `// @Post <clause>` | normal function exit | `x(Entry)`, `x(Exit)` |

Each annotation expresses one atomic numeric obligation. Clause forms
include:

- **Comparisons**: `a <op> b` with `< > <= >= == != in` and `not in`.
  Operands are arithmetic expressions over variables, struct fields,
  mapping/array accesses, numbers, and `[lo, hi]` intervals.
- **Return values**: `returnExpression <op> v` and `return[n] <op> v`.
- **Call arguments** (`@During` only): `f.arg[n] <op> v`.
- **Feasibility** (`@During` only): `require feasible` and `assert feasible`.
- **Implication**: `a => b`.
- **State change**: `changed(x, true|false)`.
- **Helpers**: `PercentOf(v, p)`, `ceil(v, d)`, `floor(v, d)`.

The full grammar and its denotational semantics are given in §3.3 of the
paper.

### Debug annotations (analysis inputs)

Debug annotations supply bounded abstract inputs where the analyzer would
otherwise lack information. They are given as a batch between
`// @Debugging BEGIN` and `// @Debugging END`.

| Annotation | Supplies |
| :--- | :--- |
| `// @LocalVar x = [lo, hi]` | function parameters |
| `// @StateVar x = [lo, hi]` | contract state variables |
| `// @GlobalVar block.timestamp = [lo, hi]` | transaction/block context, e.g. `msg.value` or `address(this).balance` |
| `// @IReturn I(addr).f()[k] = [lo, hi]` | return values of `view`/`pure` interface calls |

### Judgments and diagnostics

- **Satisfied**: every concrete state represented by the abstract state
  satisfies the annotation.
- **Violated**: every represented concrete state violates it.
- **Warning**: the interval abstraction is not precise enough to decide.
- **Violated Region**: the sub-intervals that witness a violation.
- **Warning Shape**: for a `Warning`, whether the potentially violating
  values are overlap-only, one-sided, or two-sided.

Violated Region and Warning Shape are diagnostics only. They are not
severity, exploit-likelihood, or probability estimates.

### Example

From `evaluation/RQ1/cases/greedy_contract/SwordCrowdsale_input.json`
(the Greedy Contract finding). `refundMoney` pays the contributor back but
never decreases the aggregate `weiRaised`:

```solidity
function refundMoney(address payable _address) public onlyOwner {
    // @Debugging BEGIN
    // @StateVar contributorList[_address].contributionAmount = [100, 100]
    // @StateVar weiRaised = [1000, 1000]
    // @Debugging END
    uint256 amount = contributorList[_address].contributionAmount;
    if (amount > 0 && _address.send(amount)) {
        contributorList[_address].contributionAmount = 0;
        contributorList[_address].tokensIssued = 0;
    }
    // @Post weiRaised(Entry) > weiRaised(Exit)
}
```

IntentChecker reports `Violated`: `weiRaised` is unchanged at function
exit.

---

## Repository layout

```
.
├── main.py                 # CLI entry point: replays a case JSON (source + annotation events)
├── run_case.py             # same, with per-annotation result printing
├── WebSocketServer.py      # FastAPI WebSocket bridge for the VS Code extension (ws://localhost:8000/ws)
├── requirements.txt / install.sh
│
├── Parser/                 # ANTLR-generated Solidity parser (partial-fragment grammar + annotations)
├── Analyzer/               # ContractAnalyzer, GuardianVerificationEngine (validation engine), RecordManager
├── Interpreter/            # Engine: fixpoint + transfer functions + intent processing
├── Domain/                 # interval / boolean / address abstract domains
├── Utils/                  # CFG helpers, SnapshotManager
├── Dependencies/           # pre-analyzed interface/library/contract CFGs (.pkl) + generator
├── Libraries/              # built-in library models (e.g. SafeMath)
├── intent-checker/         # VS Code extension front-end
│
├── evaluation/
│   ├── RQ1/                # benchmark + expressibility/validation (RQ1)
│   ├── RQ2/                # specification requirements + validation cost (RQ2)
│   ├── RQ3/                # comparison with ScType / GPTScan / NumScout (RQ3)
│   ├── paper_stats.py      # recomputes every number reported in the paper (+ Figs. 7–9)
│   ├── validation_soundness/       # supplementary: brute-force check of the interval comparison
│   └── DappSCAN_contract_analysis/ # numeric-type statistics quoted in the Introduction
│
├── Dataset/                # raw source corpora collected before benchmark curation
└── paper/                  # figures used in the paper (the article itself: see the DOI above)
```

Appendix A.3 (Table 14) of the paper maps the architectural components
(Annotation Dispatcher, Fixpoint Engine, Relation Verifier, Region
Analysis, Result Recorder, Snapshot Manager, …) to the classes and
methods in this implementation.

---

## Installation

Requires **Python 3.10+**.

```bash
git clone https://github.com/iwwyou/IntentChecker.git
cd IntentChecker
bash install.sh        # creates ./.venv and installs requirements.txt
```

`install.sh` auto-detects `python3.10` through `python3.12`. To force a
specific interpreter, use `PYTHON=python3.11 bash install.sh`.
Then activate the venv:

```bash
source .venv/bin/activate          # macOS / Linux
.venv\Scripts\activate             # Windows (cmd or PowerShell)
```

> **Always run with the `./.venv` interpreter.** IntentChecker requires
> `networkx>=3.4` (pinned in `requirements.txt`). An older `networkx`
> (e.g. `2.5.x` in a system Python) **silently** breaks loading of the
> pre-analyzed dependency CFGs. Analysis then aborts with errors such as
> `member 'sub' is not a recognised global-member` or
> `Modifier 'nonReentrant' is not defined`.
>
> The evaluation drivers spawn `main.py` via `sys.executable`, so they
> inherit the interpreter that launched them. Check your version with
> `python -c "import networkx; print(networkx.__version__)"`.

---

## Running IntentChecker

### On a case file

A case file is a JSON list of source-code events
(`{"code", "startLine", "endLine", "event"}`) that replays how a contract,
its intent annotations, and its debug annotations are entered into the
editor:

```bash
python main.py evaluation/RQ1/cases/web3bugs_5_H_07/web3bugs_5_H_07.json
```

The output lists the judgment (`SATISFIED` / `WARNING` / `VIOLATED`) for
each intent annotation, with its interval diagnostics and the analysis
time (`[TIMING]`).

### From VS Code

```bash
uvicorn WebSocketServer:app --port 8000
```

Then open `intent-checker/` in VS Code and launch the extension
(F5, *Run Extension*). The extension streams editor changes to
`ws://localhost:8000/ws`.

<!-- TODO: intent-checker/README.md is still the VS Code template; add usage notes there or remove it. -->

---

## Benchmark

| Source | Patterns | Collected |
| :--- | :--- | ---: |
| NumScout (95-sample release) | Div In Path, Exchange Problem ×2, Operator Order Issue, Precision Loss Trend ×2, Minor Amount Retention | 7 |
| Fly-in-the-Ointment | Greedy Contract | 1 |
| Web3Bugs | Erroneous Accounting (S6-1–S6-4) 72, Inconsistent State Updates (S3-1) 9 | 81 |
| **Total** | | **89** |

The pipeline narrows this set in three steps:

1. **89 collected.** 15 are excluded (patched source, overflow under
   checked arithmetic, duplicates, not a bug, missing dependency,
   multi-transaction, language semantics, misidentified target; see §4.1
   of the paper).
2. **74 eligible.**
3. **48 expressible** and **26 inexpressible.**

| Path | Contents |
| :--- | :--- |
| `evaluation/RQ1/dataset.csv` | Manifest of all 89 instances (id, source, contract, function, bug line, pattern, status) |
| `evaluation/RQ1/target_contracts_original/` | The 89 benchmark sources, with their `dependencies/` |
| `evaluation/RQ1/target_contracts_contraction/` | Retained (contracted) sources used to build the 48 annotated cases |
| `evaluation/RQ1/cases/<case>/` | The 48 annotated case JSONs: target intent plus debug annotations |

> **Status labels in `dataset.csv`** predate the paper's terminology:
> `annotated` = Expressible (48), `not_detectable` = Inexpressible (26),
> and `excluded` / `excluded_fixed_code` = the 15 excluded instances.

<!-- TODO: per-instance exclusion codes (E1–E8) are not in the manifest yet; add a column if it should be public. -->

---

## Reproducing the paper

Run all commands from the repository root with the `.venv` interpreter.
Reported latencies were measured on an Intel Core i7-11390H with 16 GB RAM
under Windows 10, using Python 3.10.

| Paper artifact | Source data | How it is produced |
| :--- | :--- | :--- |
| Table 5 (dataset) | `evaluation/RQ1/dataset.csv` | curated manually |
| Tables 6 and 8 (expressibility, defect level × value availability) | `evaluation/RQ2/rq2a_specification_profile.xlsx` (`raw_profile` sheet) | manual per-finding analysis |
| Table 7 (annotation form by relation type) | <!-- TODO: per-case relation-type labels --> | manual per-finding analysis |
| Table 9 (validation judgments: 33 Violated / 14 Warning / 1 Satisfied) | `evaluation/RQ1/rq1_results.csv`, `evaluation/RQ2/rq2b_validation.json` | `run_all.py`, `collect_rq2b.py` |
| Fig. 7 and Table 10 (local dependency size, program-context reach) | `evaluation/RQ2/rq2a_summary.csv` | manual per-finding analysis |
| Table 11 (annotation length, debug-input lines) | case JSONs under `evaluation/RQ1/cases/` | `paper_stats.py` |
| Fig. 8 (validation latency, 10 runs; loop and call-scope split) | `evaluation/RQ2/rq2b_latency.csv`, retained sources under `evaluation/RQ1/` | `collect_rq2b.py`, `paper_stats.py` |
| Table 13 and Fig. 9 (RQ3 execution coverage and runtime) | `evaluation/RQ3/outputs/{gptscan,numscout,sctype}/run{1,2,3}/summary.json` | `evaluation/RQ3/run_*.py` |

### Recomputing every reported number

```bash
python evaluation/paper_stats.py                    # prints Tables 5, 9, 10, 11, 13 and Figs. 7–9 statistics
python evaluation/paper_stats.py --figures figs/    # also redraws Figs. 7–9 (.pdf/.png)
```

This script only reads the committed data; it executes nothing.

### RQ1: expressibility and validation

```bash
python evaluation/RQ1/run_all.py                 # all 48 expressible findings
python evaluation/RQ1/run_all.py --case 5_H_07   # one case (substring match)
```

This runs each case through `main.py` and writes
`evaluation/RQ1/rq1_results.csv`. The CSV holds the per-case judgment
(`VIOLATED` / `WARNING` / `SATISFIED`), the number of annotations of each
form, and the analysis time. The expected outcome is **33 / 14 / 1**; the
single `Satisfied` case is EthereumGod, discussed in §4.2.3 of the paper.

`evaluation/RQ1/z3_solvers/` contains the Z3 scripts used to choose
debug-annotation values that pass every `require` for two cases
(`45_H_01`, `70_H_10`). They need `pip install z3-solver`.

### RQ2: specification requirements and validation cost

```bash
python evaluation/RQ2/collect_rq2b.py --runs 10
```

This executes every expressible case 10 times. It writes:

- `rq2b_latency.csv`: per-run latencies and the median/IQR
- `rq2b_cumulative_median.csv`: median after 1, 3, 6, and 10 runs
- `rq2b_validation.json`: case-level and per-annotation judgments

The contextual measures (relevant statements, unique relevant variables,
program-context reach) come from a manual, rule-based analysis. The final
per-finding values used in the paper are in `rq2a_summary.csv`.

`rq2a_specification_profile.xlsx` (`raw_profile` sheet) holds the
per-finding classification behind Tables 6 and 8: expressibility, defect
level, and value availability, with analysis notes. Its context columns
and summary sheets predate the final recount; use `rq2a_summary.csv` for
those values.

### RQ3: comparison with ScType, GPTScan, and NumScout

The three baselines are **not vendored**. A setup script clones them at
the commits used for the paper, applies our local patches, and creates
one virtualenv per tool:

```bash
bash evaluation/RQ3/setup_rq3_tools.sh            # gptscan + numscout + sctype
bash evaluation/RQ3/setup_rq3_tools.sh web3bugs   # also clone the Web3Bugs dataset
bash evaluation/RQ3/setup_dependencies.sh         # npm/yarn install per Web3Bugs project
```

Then run all three tools three times each over the applicable findings.
GPTScan and NumScout cover all 74 eligible findings; ScType covers the 10
findings for which type annotations can be supplied:

```bash
export OPENAI_API_KEY=sk-...                      # GPTScan uses GPT-4; no key is bundled
python evaluation/RQ3/run_all_eligible.py         # runs run1..run3 for all three tools
python evaluation/RQ3/run_numscout_patched.py --run run1   # library-inlined 51_H_02 / 77_H_01
python evaluation/RQ3/run_numscout_patched.py --run run2
python evaluation/RQ3/run_numscout_patched.py --run run3
```

Outputs are written to `evaluation/RQ3/outputs/<tool>/run{1,2,3}/`. The
results we report are committed there.

| Tool | Applicable | Completed | Unsupported | Median runtime |
| :--- | ---: | ---: | ---: | ---: |
| IntentChecker (10 runs) | 48 | 48 | 0 | 2.25 s |
| ScType | 10 | 10 | 0 | 20.9 s |
| GPTScan | 74 | 74 | 0 | 272.3 s |
| NumScout | 74 | 63 | 11 | 313.7 s |

These figures describe the runtime profiles of different workflows over
different applicable sets. They are not a detection-effectiveness
ranking (see §4.4).

#### Host-side prerequisites

| Need | What for | How to get it |
| ---: | :--- | :--- |
| `solc-select` | versioned Solidity binaries | `pipx install solc-select`, then `solc-select install <version>` for each version listed in `case_mapping.csv` |
| Node + `npm` / `yarn` | hardhat compilation of Web3Bugs projects | https://nodejs.org/, then `bash evaluation/RQ3/setup_dependencies.sh` |
| Web3Bugs clone | per-contest source contracts | `bash evaluation/RQ3/setup_rq3_tools.sh web3bugs` |
| OpenAI API key | GPTScan | `--key sk-...` or `OPENAI_API_KEY` |

| Env var | Default | Used by |
| ---: | :--- | :--- |
| `SOLC_ARTIFACTS` | `~/.solc-select/artifacts` | all RQ3 drivers |
| `WEB3BUGS_CONTRACTS` | `evaluation/RQ3/web3bugs/contracts` if present, else `~/Web3Bugs/contracts` | all RQ3 drivers |

Per-tool setup notes, pinned commits, and patch descriptions:
[GPTScan](evaluation/RQ3/patches/gptscan/README.md) ·
[NumScout](evaluation/RQ3/patches/numscout/README.md) ·
[ScType](evaluation/RQ3/patches/sctype/README.md).

**Why NumScout needs patched variants.** `51_H_02` and `77_H_01` call
`public`/`external` library functions. These compile to unresolved
library placeholders, which NumScout's bytecode parser rejects.
`workdir_numscout_patched/` contains library-inlined variants of the two
contracts, and the NumScout results for these cases come from those
variants.

### Supplementary material (not in the paper)

```bash
python evaluation/validation_soundness/algorithm_soundness.py --summary
```

This brute-forces 11 interval-topology layouts × 5 width profiles × 8
comparison operators (440 combinations) and checks each one against the
validation engine's analytic interval comparison.

---

## Citing

```bibtex
@article{jeon2027intentchecker,
  author  = {Jeon, Inseong and Kim, Sundeuk and Kim, Hyunwoo and In, Hoh Peter},
  title   = {{IntentChecker}: An Intent-Model-Based Debugging Assistant for Mitigating Numeric Logic Errors in {Solidity}},
  journal = {Automated Software Engineering},
  volume  = {34},
  number  = {1},
  pages   = {15},
  year    = {2027},
  doi     = {10.1007/s10515-026-00705-x}
}
```

If you build on the underlying interval analysis, please also cite
SolQDebug (https://doi.org/10.1007/s10515-026-00618-9).

## License

IntentChecker is released under the [MIT License](LICENSE).

**Patent notice.** Some of the techniques implemented in IntentChecker are
the subject of Korean patent application No. 10-2024-0052599
(https://doi.org/10.8080/1020240052599).

Third-party material in this repository keeps its original license:

| Path | Origin | License |
| :--- | :--- | :--- |
| `evaluation/RQ1/target_contracts_*/`, `Dataset/` | Web3Bugs (Code4rena contests), NumScout, Fly-in-the-Ointment | Per file (SPDX header): MIT, GPL-3.0, AGPL-3.0, BUSL-1.1, … |
| `Parser/Solidity.g4` | solidity-antlr4 (F. Bond, G. Sá) | MIT |
| `evaluation/RQ3/patches/gptscan/`, `evaluation/RQ3/patches/sctype/` | patches against GPTScan / ScType | AGPL-3.0 (as the upstream tools) |
| `evaluation/RQ3/patches/numscout/` | patch against NumScout | Apache-2.0 (as the upstream tool) |
