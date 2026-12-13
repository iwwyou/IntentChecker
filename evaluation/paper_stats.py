"""
Recompute the numbers reported in the IntentChecker paper
(Automated Software Engineering 34(1), 15, 2027) from the committed
evaluation data, and optionally redraw Figs. 7-9.

Usage:
    python evaluation/paper_stats.py                      # print all statistics
    python evaluation/paper_stats.py --figures <out_dir>  # also write fig7/8/9 .pdf/.png

Data sources (nothing is re-executed):
    evaluation/RQ1/dataset.csv                       Table 5   (89 -> 74 -> 48)
    evaluation/RQ2/rq2b_validation.json              Table 9   (33 / 14 / 1)
    evaluation/RQ2/rq2a_summary.csv                  Fig. 7, Table 10
    evaluation/RQ1/cases/**.json + rq2a_specification_profile.xlsx
                                                     Table 11
    evaluation/RQ2/rq2b_latency.csv                  Fig. 8 (10-run medians)
    evaluation/RQ1/target_contracts_{contraction,original}/
                                                     Fig. 8 loop / call-scope split
    evaluation/RQ3/case_mapping.csv + outputs/<tool>/run{1,2,3}/summary.json
                                                     Table 13, Fig. 9
"""

import argparse
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

import numpy as np
import openpyxl

EVAL = Path(__file__).resolve().parent
RQ1 = EVAL / "RQ1"
RQ2 = EVAL / "RQ2"
RQ3 = EVAL / "RQ3"
CONTRACTION = RQ1 / "target_contracts_contraction"
ORIGINAL = RQ1 / "target_contracts_original"

sys.path.insert(0, str(RQ2))
from collect_rq2b import resolve_case_list  # noqa: E402  (48 expressible case JSONs)

INTENT_RE = re.compile(r"//\s*@(During|Post)\b")
DEBUG_RE = re.compile(r"//\s*@(StateVar|LocalVar|GlobalVar|IReturn)\b")
LOOP_RE = re.compile(r"\bfor\s*\(|\bwhile\s*\(")
IFACE_DECL_RE = re.compile(r"\bI[A-Z][A-Za-z0-9_]*\b")
IMPORT_RE = re.compile(
    r"import\s+['\"]([^'\"]+)['\"]|import\s+\{[^}]*\}\s+from\s+['\"]([^'\"]+)['\"]")
RQ3_TOOLS = [("ScType", "sctype"), ("GPTScan", "gptscan"), ("NumScout", "numscout")]


# ── helpers ──────────────────────────────────────────────────────────

def describe(values):
    v = np.asarray(values, dtype=float)
    q1, q3 = np.percentile(v, [25, 75])
    return {"n": len(v), "median": float(np.median(v)), "q1": float(q1),
            "q3": float(q3), "min": float(v.min()), "max": float(v.max())}


def fmt(d, unit=""):
    return (f"n={d['n']:<3} median={d['median']:.2f}{unit}  "
            f"IQR={d['q1']:.2f}-{d['q3']:.2f}{unit}  range={d['min']:.2f}-{d['max']:.2f}{unit}")


def read_csv(path):
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def read_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def defect_levels():
    """case_id -> 'Value' | 'Algorithm' (raw_profile sheet)."""
    wb = openpyxl.load_workbook(RQ2 / "rq2a_specification_profile.xlsx", read_only=True)
    rows = list(wb["raw_profile"].iter_rows(values_only=True))
    header = rows[0]
    return {r[0]: dict(zip(header, r))["value_or_algorithm"] for r in rows[1:] if r[0]}


def source_text(case_id, base):
    """Retained/original source of a case: <id>.sol, else the code of <id>.json events."""
    sol = base / f"{case_id}.sol"
    if sol.exists():
        return sol.read_text(encoding="utf-8", errors="replace")
    # the Greedy Contract case is stored under its NumScout-era file name
    stem = "numscout_SwordCrowdsale" if case_id == "flyinointment_SwordCrowdsale" else case_id
    records = read_json(base / f"{stem}.json")
    return "\n".join(r.get("code", "") for r in records if isinstance(r, dict))


def call_scope(case_id):
    """'external' if the retained code reaches an interface or a separately imported
    (non-interface, non-library, non-OpenZeppelin) contract, else 'internal'."""
    retained = source_text(case_id, CONTRACTION)
    if {name for name in IFACE_DECL_RE.findall(retained) if len(name) > 2}:
        return "external"
    for m in IMPORT_RE.finditer(source_text(case_id, ORIGINAL)):
        path = m.group(1) or m.group(2)
        if ("/interfaces/" in path or path.startswith("interfaces/")
                or "/libraries/" in path or path.startswith("libraries/")
                or "openzeppelin" in path.lower()):
            continue
        name = path.rsplit("/", 1)[-1].replace(".sol", "")
        if re.search(r"\b" + re.escape(name) + r"\b", retained):
            return "external"
    return "internal"


# ── sections ─────────────────────────────────────────────────────────

def benchmark():
    rows = read_csv(RQ1 / "dataset.csv")
    status = Counter(r["status"] for r in rows)
    excluded = status["excluded"] + status["excluded_fixed_code"]
    print("== Table 5: benchmark")
    print(f"collected={len(rows)}  excluded={excluded}  eligible={len(rows) - excluded}  "
          f"expressible={status['annotated']}  inexpressible={status['not_detectable']}")


def rq1_validation():
    outcomes = Counter(v["case_level_outcome"] for v in read_json(RQ2 / "rq2b_validation.json").values())
    print("\n== Table 9: validation judgments (48 expressible)")
    print("  ".join(f"{k}={outcomes[k]}" for k in ("Violated", "Warning", "Satisfied")))


def rq2_context():
    rows = read_csv(RQ2 / "rq2a_summary.csv")
    groups = {"All": rows,
              "@During": [r for r in rows if r["during_or_post"] == "During"],
              "@Post": [r for r in rows if r["during_or_post"] == "Post"]}
    print("\n== Fig. 7: local dependency size")
    stats = {}
    for metric in ("relevant_statements", "unique_variables"):
        for g, rs in groups.items():
            stats[(metric, g)] = describe([float(r[metric]) for r in rs])
            print(f"{metric:<20} {g:<8} {fmt(stats[(metric, g)])}")
    reach = Counter(int(r["breadth"]) for r in rows)
    print("\n== Table 10: program-context reach")
    for level in range(4):
        print(f"Level {level}: {reach[level]:>2} ({100 * reach[level] / len(rows):.1f}%)")
    return stats


def rq2_spec_size():
    levels = defect_levels()
    length, debug, level = {}, {}, {}
    for case_id, path in resolve_case_list():
        codes = [str(r.get("code", "")).strip() for r in read_json(path)]
        # representative annotation = longest intent annotation line ("// @During ...")
        length[case_id] = max(len(c) for c in codes if INTENT_RE.match(c))
        debug[case_id] = sum(1 for c in codes if DEBUG_RE.match(c))
        level[case_id] = levels[case_id]
    print("\n== Table 11: specification artifact size")
    for metric, values in (("intent annotation length (chars)", length),
                           ("debugging-input lines", debug)):
        for g in ("All", "Value", "Algorithm"):
            ids = [c for c in values if g == "All" or level[c] == g]
            print(f"{metric:<33} {g:<9} {fmt(describe([values[c] for c in ids]))}")


def rq2_latency():
    latency = {r["case_id"]: float(r["median"]) for r in read_csv(RQ2 / "rq2b_latency.csv")}
    has_loop = {c: bool(LOOP_RE.search(source_text(c, CONTRACTION))) for c in latency}
    scope = {c: call_scope(c) for c in latency}
    groups = {
        "Overall": list(latency.values()),
        "Loop": [t for c, t in latency.items() if has_loop[c]],
        "No loop": [t for c, t in latency.items() if not has_loop[c]],
        "Internal only": [t for c, t in latency.items() if scope[c] == "internal"],
        "External call": [t for c, t in latency.items() if scope[c] == "external"],
    }
    print("\n== Fig. 8: validation latency (per-finding median of 10 runs)")
    for g, v in groups.items():
        print(f"{g:<14} {fmt(describe(v), 's')}")
    return groups


def rq3_runtime(ic_times):
    eligible = {r["case_id"] for r in read_csv(RQ3 / "case_mapping.csv")
                if r["status"] in ("annotated", "not_detectable")}
    print("\n== Table 13 / Fig. 9: execution coverage and runtime")
    print(f"{'IntentChecker':<14} appl=48 compl=48 timeout=0 unsup=0  {fmt(describe(ic_times), 's')}")
    times = {"IntentChecker": ic_times}
    for label, tool in RQ3_TOOLS:
        runs, outcomes = {}, {}
        for run in ("run1", "run2", "run3"):
            for e in read_json(RQ3 / "outputs" / tool / run / "summary.json"):
                if e["case_id"] not in eligible:
                    continue
                outcomes.setdefault(e["case_id"], []).append(e["outcome"])
                if e["outcome"] == "completed":
                    runs.setdefault(e["case_id"], []).append(e["time"])
        status = Counter("completed" if "completed" in o else o[0] for o in outcomes.values())
        times[label] = [float(np.mean(t)) for t in runs.values()]
        print(f"{label:<14} appl={len(outcomes)} compl={status['completed']} "
              f"timeout={status['timeout']} unsup={status['unsupported']}  "
              f"{fmt(describe(times[label]), 's')}")
    return times


# ── figures ──────────────────────────────────────────────────────────

def draw_figures(out_dir, local_stats, latency_groups, runtimes):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    out_dir.mkdir(parents=True, exist_ok=True)

    def save(fig, name):
        fig.tight_layout()
        fig.savefig(out_dir / f"{name}.pdf", bbox_inches="tight")
        fig.savefig(out_dir / f"{name}.png", dpi=300, bbox_inches="tight")
        plt.close(fig)
        print(f"[OK] {out_dir / name}.pdf")

    # Fig. 7: dot = median (labeled), thick bar = IQR, thin whisker = min-max
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.2))
    for ax, metric, title in zip(axes, ("relevant_statements", "unique_variables"),
                                 ("Relevant statements", "Unique relevant variables")):
        for y, g in enumerate(("All", "@During", "@Post")):
            d = local_stats[(metric, g)]
            ax.hlines(y, d["min"], d["max"], color="0.5", linewidth=1)
            ax.hlines(y, d["q1"], d["q3"], color="#2196F3", linewidth=7)
            ax.plot(d["median"], y, "o", color="black")
            ax.annotate(f"{d['median']:g}", (d["median"], y), textcoords="offset points",
                        xytext=(0, 8), ha="center")
        ax.set_yticks(range(3), ["All (n=48)", f"@During (n={local_stats[(metric, '@During')]['n']})",
                                 f"@Post (n={local_stats[(metric, '@Post')]['n']})"])
        ax.set_ylim(2.5, -0.7)  # top-down order, with room for the median labels
        ax.set_title(title)
    save(fig, "fig7_local_dependency")

    # Fig. 8: latency box plots by structural property
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.boxplot(list(latency_groups.values()), whis=(0, 100))
    ax.set_xticks(range(1, len(latency_groups) + 1),
                  [f"{g}\n(n={len(v)})" for g, v in latency_groups.items()])
    ax.set_ylabel("Validation latency (s)")
    save(fig, "fig8_validation_latency")

    # Fig. 9: runtime per tool, log scale, individual findings as dots
    order = ("IntentChecker", "ScType", "GPTScan", "NumScout")
    fig, ax = plt.subplots(figsize=(7, 4.2))
    ax.boxplot([runtimes[t] for t in order], whis=(0, 100))
    for i, t in enumerate(order, start=1):
        ax.plot(np.full(len(runtimes[t]), i), runtimes[t], ".", color="0.4", alpha=0.6)
    ax.set_yscale("log")
    ax.set_xticks(range(1, 5), [f"{t}\n(n={len(runtimes[t])})" for t in order])
    ax.set_ylabel("Execution time (s, log scale)")
    save(fig, "fig9_runtime_comparison")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--figures", type=Path, metavar="OUT_DIR",
                        help="also draw Figs. 7-9 into OUT_DIR")
    args = parser.parse_args()

    benchmark()
    rq1_validation()
    local_stats = rq2_context()
    rq2_spec_size()
    latency_groups = rq2_latency()
    runtimes = rq3_runtime(latency_groups["Overall"])
    if args.figures:
        draw_figures(args.figures, local_stats, latency_groups, runtimes)


if __name__ == "__main__":
    main()
