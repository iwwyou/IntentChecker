"""RQ2-B structural classification: has_loop / call_scope per case, for
main.tex sec:rq2:cost's latency breakdown (currently one pooled distribution
across all 46 cases -- this adds structural buckets so latency can be shown
per loop-presence / internal-only / external-interface / external-concrete-CFG).

Reuses `dep_structure_pilot`'s backward_slice (same B-rule dependency closure
used for the RQ2-A relevant-statements recount) as the *scope* over which
these structural tags are computed: "does the intent's dependency slice touch
a loop / an internal call / an external-interface call / an external call to
a contract this analysis actually has a CFG for" -- NOT "does the whole
function/file contain a loop anywhere", which would answer a different
question. This mirrors the decision already made for RQ2-A closure counting.

Tag semantics (independent booleans per case, finding-level = OR across
members for multi-annotation cases, matching the RQ2-A aggregation
convention):
  has_loop                   -- any for_cond node appears in the slice's
                                 control-dependency set
  has_internal_call           -- any call in the slice has no receiver (bare
                                 call) or a receiver resolving to the SAME
                                 contract's own type
  has_external_interface_call -- any call's receiver resolves to a name whose
                                 CFG (if any) is InterfaceCFG (cfg_type
                                 'interface'), OR resolves to no CFG at all
                                 (unresolvable external address / raw
                                 .call()/.staticcall() -- the engine treats
                                 this identically to an interface call: no
                                 body to walk into, Top return)
  has_external_concrete_call  -- any call's receiver resolves to a CFG with
                                 cfg_type 'contract' or 'abstract_contract'
                                 (the analyzer actually has a function body to
                                 walk into for this callee)

Engine grounding (see Utils/CFG.py, Analyzer/EnhancedSolidityVisitor.py
L679-697, Analyzer/StaticCFGFactory.py L233-259, Domain/Type.py): a variable
typed as a known interface OR as a known same-file concrete contract both get
SolType.typeCategory='interface' with .interfaceName=<that type's name> at
parse time (the engine does not distinguish them at the type-annotation
level) -- the actual interface-vs-concrete-CFG distinction only exists one
level down, via contract_analyzer.contract_cfgs[interfaceName].cfg_type. This
script performs exactly that same two-step lookup.

Usage:
    .venv/Scripts/python.exe evaluation/RQ2/rq2b_structural_classification.py
    .venv/Scripts/python.exe evaluation/RQ2/rq2b_structural_classification.py --single web3bugs_29_H_11
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import networkx as nx  # noqa: E402

from dep_structure_pilot import (  # noqa: E402
    backward_slice, find_intent_nodes, stmt_def_use, _walk_expr_identifiers,
)
from main import simulate_inputs, contract_analyzer  # noqa: E402

PROJECT_ROOT = Path(__file__).resolve().parents[2]
RQ1_DIR = PROJECT_ROOT / "evaluation" / "RQ1"
RQ2_DIR = PROJECT_ROOT / "evaluation" / "RQ2"
CASES_DIR = RQ1_DIR / "cases"
DATASET_CSV = RQ1_DIR / "dataset.csv"
OUT_CSV = RQ2_DIR / "rq2b_structural.csv"

# Mirrors collect_rq2b.py's BASELINE_CASE_JSONS -- the 6 non-web3bugs cases
# don't live at cases/<case_id>/<case_id>.json like every other case.
NON_STANDARD_JSON_PATHS = {
    "numscout_WANGMI": "div_in_path/WANGMI_input.json",
    "numscout_Nokon": "exchange_problem/Nokon_input.json",
    "flyinointment_SwordCrowdsale": "greedy_contract/SwordCrowdsale_input.json",
    "numscout_BoostToken_operator": "operator_order_issue/BoostToken_input.json",
    "numscout_BoostToken_indivisible": "indivisible_amount/BoostToken_input.json",
    "numscout_HIT": "profit_opportunity/HIT_input.json",
}


# ---------------------------------------------------------------- case list --

def resolve_case_json_path(case_id: str) -> Path | None:
    if case_id in NON_STANDARD_JSON_PATHS:
        p = CASES_DIR / NON_STANDARD_JSON_PATHS[case_id]
        return p if p.exists() else None
    p = CASES_DIR / case_id / f"{case_id}.json"
    return p if p.exists() else None


# ----------------------------------------------------------- call walking ---

def _walk_calls(expr, out: list):
    """Recursively collect every call sub-expression (node with .function set)
    within an Expression tree. Each entry in `out` is the call Expression
    itself (its .function.base, if any, is the receiver)."""
    if expr is None or not hasattr(expr, "__dict__"):
        return
    fn = getattr(expr, "function", None)
    if fn is not None:
        out.append(expr)
        # also walk the receiver/base of a method call, and the callee
        # expression itself, in case of nested calls (a().b())
        _walk_calls(fn, out)
        fn_base = getattr(fn, "base", None)
        if fn_base is not None:
            _walk_calls(fn_base, out)
    for attr in ("left", "right", "operand", "base", "index", "condition",
                 "true_expr", "false_expr", "expression"):
        child = getattr(expr, attr, None)
        if child is not None and hasattr(child, "__dict__"):
            _walk_calls(child, out)
    for attr in ("arguments", "elements"):
        seq = getattr(expr, attr, None)
        if seq:
            for item in seq:
                if hasattr(item, "__dict__"):
                    _walk_calls(item, out)
    named = getattr(expr, "named_arguments", None)
    if named:
        for item in named.values():
            if hasattr(item, "__dict__"):
                _walk_calls(item, out)


def stmt_calls(stmt) -> list:
    """All call sub-expressions anywhere within one Statement."""
    out = []
    t = stmt.statement_type
    if t == "variableDeclaration":
        _walk_calls(stmt.init_expr, out)
    elif t == "assignment":
        _walk_calls(stmt.left, out)
        _walk_calls(stmt.right, out)
    elif t == "functionCall":
        _walk_calls(stmt.function_expr, out)
    elif t == "return":
        _walk_calls(stmt.return_expr, out)
    elif t == "revert":
        for a in (stmt.arguments or []):
            _walk_calls(a, out)
    elif t == "unary":
        _walk_calls(stmt.operand, out)
    return out


# ------------------------------------------------------- receiver typing ----

def _local_decl_types(fcfg) -> dict[str, object]:
    """var_name -> SolType, scanning every variableDeclaration statement in
    this function's CFG (covers locals not present in related_variables)."""
    out = {}
    for n in fcfg.graph.nodes:
        for stmt in getattr(n, "statements", []) or []:
            if stmt.statement_type == "variableDeclaration" and stmt.var_name:
                if stmt.type_obj is not None:
                    out[stmt.var_name] = stmt.type_obj
    return out


def resolve_receiver_type_name(name: str, fcfg, ccfg) -> str | None:
    """Best-effort: the interfaceName (per Domain/Type.py's SolType) declared
    for local variable / parameter / state variable `name`, or None if `name`
    isn't interface/contract-typed (or isn't found at all -- e.g. it's a
    plain uint/bool/etc, or genuinely unresolvable)."""
    var = fcfg.related_variables.get(name)
    if var is not None and getattr(var, "typeInfo", None) is not None:
        iname = getattr(var.typeInfo, "interfaceName", None)
        if iname:
            return iname
    local_types = _local_decl_types(fcfg)
    t = local_types.get(name)
    if t is not None and getattr(t, "interfaceName", None):
        return t.interfaceName
    gv = ccfg.globals.get(name) if ccfg is not None else None
    if gv is not None and getattr(gv, "typeInfo", None) is not None:
        iname = getattr(gv.typeInfo, "interfaceName", None)
        if iname:
            return iname
    return None


def slice_touches_loop(graph, slice_nodes: set) -> bool:
    """Whether any node in `slice_nodes` lies inside a for-loop body,
    checked directly against the CFG's structural for_cond/for_body nodes
    rather than relying on region_condition_map's node_conditions bookkeeping
    (backward_slice.included_cond) -- that bookkeeping has a known gap for
    the same "trailing if / for_join unreachable" shape documented in
    dep_structure_pilot.py (confirmed concretely: web3bugs_58_H_02's
    minLpPriceFactor for-loop IS in the RQ2-A relevant-statements slice, per
    the finalized B-rule recount, yet included_cond alone never surfaces its
    for_cond node for this case, so has_loop was silently coming out False).
    This checks graph reachability from each for-loop's own body node
    instead, which doesn't depend on for_join being reachable at all."""
    for cond in graph.nodes:
        name = getattr(cond, "name", "")
        if not name.startswith("for_cond"):
            continue
        suffix = name.split("_")[-1]
        body_name = f"for_body_{suffix}"
        body_node = next((n for n in graph.nodes if n.name == body_name), None)
        if body_node is None:
            continue
        try:
            reachable = nx.descendants(graph, body_node) | {body_node}
        except nx.NetworkXError:
            continue
        if reachable & slice_nodes:
            return True
    return False


_BUILTIN_NAMESPACES = {"abi", "msg", "block", "tx", "super", "type"}


def classify_call(call_expr, fcfg, ccfg, own_contract_name: str) -> str | None:
    """Return 'internal' | 'external_interface' | 'external_concrete' | None.

    None means "not a real call to classify" -- specifically Solidity's
    built-in pseudo-namespaces (`abi.decode(...)`, `abi.encodeWithSelector`,
    `msg.sender` isn't a call but `type(X).creationCode` etc. can parse as
    one): these have a member-access shape identical to a method call
    (`.function.base` set) but aren't external contract interaction at all,
    so they aren't internal or external-anything -- they'd otherwise
    silently inflate external_interface just because `abi`/`msg`/etc. never
    resolves to any declared contract/interface type.
    """
    fn = getattr(call_expr, "function", None)
    receiver = getattr(fn, "base", None) if fn is not None else None
    if receiver is None:
        return "internal"  # bare call: same-contract function or `using` library call
    recv_name = getattr(receiver, "identifier", None)
    if recv_name in _BUILTIN_NAMESPACES:
        return None
    if recv_name is None:
        return "external_interface"  # can't resolve receiver at all -> opaque, no CFG
    type_name = resolve_receiver_type_name(recv_name, fcfg, ccfg)
    if type_name is None:
        return "external_interface"  # plain address / unresolvable type -> opaque, no CFG
    if type_name == own_contract_name:
        return "internal"
    callee_cfg = contract_analyzer.contract_cfgs.get(type_name)
    if callee_cfg is None:
        return "external_interface"  # named type but no CFG registered for it in this case's source
    cfg_type = getattr(callee_cfg, "cfg_type", None)
    if cfg_type in ("contract", "abstract_contract"):
        return "external_concrete"
    return "external_interface"  # cfg_type == 'interface' (or library, treated as opaque here)


# ------------------------------------------------------------- runner -------

def find_all_intent_functions() -> list[tuple[str, str, object]]:
    """Scan every parsed contract/abstract-contract (skip interfaces/
    libraries) for functions whose CFG carries an intent-bearing node.
    Returns [(contract_name, function_name, fcfg), ...]. Auto-discovering
    the target function this way (rather than trusting dataset.csv's
    `function` column) sidesteps real mismatches found in that column: the
    6 non-web3bugs cases use a different case-JSON layout entirely, one case
    lists two functions separated by ';', and a few function names there
    don't match what the parser actually registered."""
    out = []
    for cname, ccfg in contract_analyzer.contract_cfgs.items():
        # libraries included -- several cases target a library function
        # directly (e.g. web3bugs_51_H_02's SwapUtils.rampTargetPrice); only
        # interfaces (no body/CFG at all) are excluded.
        if getattr(ccfg, "cfg_type", None) not in ("contract", "abstract_contract", "library"):
            continue
        for fname, sigmap in getattr(ccfg, "functions", {}).items():
            for fcfg in sigmap.values():
                if find_intent_nodes(fcfg.graph):
                    out.append((cname, fname, fcfg))
    return out


import re as _re  # noqa: E402

_DECL_RE = _re.compile(r"\b(?:contract|abstract\s+contract|library)\s+(\w+)")

# The 4 baseline cases with no .sol under target_contracts_contraction/ or
# target_contracts_original/ -- their source only exists as a contraction
# JSON's list of {"code": ...} events (see NON_STANDARD_JSON_PATHS above,
# same underlying files, just referenced by their *_contraction.json name).
_FILELEVEL_SOURCE_JSON = {
    "numscout_WANGMI": PROJECT_ROOT / "Dataset/Numscout/contraction/div_in_path/WANGMI_contraction.json",
    "numscout_Nokon": PROJECT_ROOT / "Dataset/Numscout/contraction/exchange_problem/Nokon_contraction.json",
    "flyinointment_SwordCrowdsale": PROJECT_ROOT / "Dataset/Numscout/contraction/greedy_contract/SwordCrowdsale_contraction.json",
    "numscout_BoostToken_operator": PROJECT_ROOT / "Dataset/Numscout/contraction/operator_order_issue/BoostToken_contraction.json",
}


def declared_contract_names(case_id: str) -> set[str]:
    """Names actually `contract`/`abstract contract`/`library` -declared in
    THIS case's own source text -- scopes run_one_case_filelevel() to what's
    really in target_contracts_contraction/ (mirroring the plain-grep
    file-level loop check), not the full shared dependency-CFG pool that
    contract_analyzer accumulates at import time (179 interfaces + assorted
    OpenZeppelin/library implementations, common to every case)."""
    contr = PROJECT_ROOT / "evaluation/RQ1/target_contracts_contraction" / f"{case_id}.sol"
    orig = PROJECT_ROOT / "evaluation/RQ1/target_contracts_original" / f"{case_id}.sol"
    if contr.exists():
        text = contr.read_text(encoding="utf-8", errors="replace")
    elif orig.exists():
        text = orig.read_text(encoding="utf-8", errors="replace")
    elif case_id in _FILELEVEL_SOURCE_JSON:
        recs = json.loads(_FILELEVEL_SOURCE_JSON[case_id].read_text(encoding="utf-8"))
        text = "\n".join(r.get("code", "") for r in recs if isinstance(r, dict))
    else:
        return set()
    return set(_DECL_RE.findall(text))


def run_one_case_filelevel(case_id: str, json_path: Path) -> dict:
    """File-level variant: classify every call in EVERY function of EVERY
    parsed contract/library for this case (not just the intent's backward-
    dependency slice). Mirrors how has_loop was redone at file level (a plain
    grep over the whole contracted .sol) rather than scoped to what a
    specific intent's relation strictly depends on -- the rationale being
    that target_contracts_contraction/ only keeps code the case actually
    needed, and a loop/external-call present there can still matter even if
    it isn't on this one relation's own dependency path (a loop can widen a
    DIFFERENT variable and still cost real validation time; the engine can
    still attempt to walk into an external call even when its result isn't
    load-bearing for this specific relation)."""
    records = json.loads(json_path.read_text(encoding="utf-8"))
    simulate_inputs(records, silent=True)

    declared = declared_contract_names(case_id)

    call_kinds: set[str] = set()
    call_detail: list[str] = []
    functions_seen = []

    for cname, ccfg in contract_analyzer.contract_cfgs.items():
        if cname not in declared:
            continue
        if getattr(ccfg, "cfg_type", None) not in ("contract", "abstract_contract", "library"):
            continue
        for fname, sigmap in getattr(ccfg, "functions", {}).items():
            for fcfg in sigmap.values():
                functions_seen.append(f"{cname}.{fname}")
                for n in fcfg.graph.nodes:
                    for stmt in getattr(n, "statements", []) or []:
                        for call_expr in stmt_calls(stmt):
                            kind = classify_call(call_expr, fcfg, ccfg, cname)
                            if kind is None:
                                continue
                            call_kinds.add(kind)
                            fn = getattr(call_expr, "function", None)
                            fn_name = (getattr(fn, "member", None) or getattr(fn, "identifier", None)
                                       or "<call>") if fn is not None else "<call>"
                            call_detail.append(f"{kind}:{fn_name}")

    if not functions_seen:
        return {"case_id": case_id, "error": "no contract/library functions parsed"}

    return {
        "case_id": case_id,
        "functions_scanned": len(functions_seen),
        "has_internal_call": "internal" in call_kinds,
        "has_external_interface_call": "external_interface" in call_kinds,
        "has_external_concrete_call": "external_concrete" in call_kinds,
        "call_detail": ";".join(sorted(set(call_detail))),
        "error": "",
    }


def run_one_case(case_id: str, json_path: Path) -> dict:
    records = json.loads(json_path.read_text(encoding="utf-8"))
    simulate_inputs(records, silent=True)

    intent_functions = find_all_intent_functions()
    if not intent_functions:
        return {"case_id": case_id, "error": "no intent-bearing function found in any parsed contract"}

    has_loop = False
    call_kinds: set[str] = set()
    call_detail: list[str] = []
    functions_seen = []

    for contract_name, function_name, fcfg in intent_functions:
        functions_seen.append(f"{contract_name}.{function_name}")
        ccfg = contract_analyzer.contract_cfgs.get(contract_name)
        graph = fcfg.graph
        for target_node in find_intent_nodes(graph):
            for intent in target_node.intents:
                clauses = intent.get("clauses", [])
                included_stmt, _included_cond, _unique_values = backward_slice(graph, target_node, clauses)

                slice_nodes = set(included_stmt) | {target_node}
                if slice_touches_loop(graph, slice_nodes):
                    has_loop = True

                for n in slice_nodes:
                    for stmt in getattr(n, "statements", []) or []:
                        for call_expr in stmt_calls(stmt):
                            kind = classify_call(call_expr, fcfg, ccfg, contract_name)
                            if kind is None:
                                continue
                            call_kinds.add(kind)
                            fn = getattr(call_expr, "function", None)
                            fn_name = (getattr(fn, "member", None) or getattr(fn, "identifier", None)
                                       or "<call>") if fn is not None else "<call>"
                            call_detail.append(f"{kind}:{fn_name}")

    return {
        "case_id": case_id,
        "functions": ";".join(functions_seen),
        "has_loop": has_loop,
        "has_internal_call": "internal" in call_kinds,
        "has_external_interface_call": "external_interface" in call_kinds,
        "has_external_concrete_call": "external_concrete" in call_kinds,
        "call_detail": ";".join(sorted(set(call_detail))),
        "error": "",
    }


def _run_one_and_print(case_id: str, filelevel: bool = False):
    json_path = resolve_case_json_path(case_id)
    if json_path is None:
        print(f"[ERROR] no case JSON found for {case_id}")
        sys.exit(2)
    try:
        result = (run_one_case_filelevel(case_id, json_path) if filelevel
                   else run_one_case(case_id, json_path))
    except Exception as e:
        import traceback
        traceback.print_exc()
        result = {"case_id": case_id, "error": f"EXCEPTION: {e}"}
    print("RESULT_JSON_START")
    print(json.dumps(result, default=str))
    print("RESULT_JSON_END")


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--single":
        filelevel = len(sys.argv) > 3 and sys.argv[3] == "--filelevel"
        _run_one_and_print(sys.argv[2], filelevel=filelevel)
        return

    filelevel = "--filelevel" in sys.argv

    lat_ids = []
    lat_csv = RQ2_DIR / "rq2b_latency.csv"
    with open(lat_csv, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            lat_ids.append(row["case_id"])

    import subprocess
    rows = []
    for idx, case_id in enumerate(lat_ids, 1):
        print(f"[{idx}/{len(lat_ids)}] {case_id} ...", end=" ", flush=True)
        import os
        env = os.environ.copy()
        env["PYTHONIOENCODING"] = "utf-8"
        cmd = [sys.executable, __file__, "--single", case_id]
        if filelevel:
            cmd.append("--filelevel")
        proc = subprocess.run(
            cmd, cwd=str(PROJECT_ROOT), capture_output=True, text=True,
            encoding="utf-8", errors="replace", timeout=180, env=env,
        )
        out = proc.stdout
        if "RESULT_JSON_START" in out:
            blob = out.split("RESULT_JSON_START", 1)[1].split("RESULT_JSON_END", 1)[0].strip()
            try:
                r = json.loads(blob)
            except json.JSONDecodeError:
                r = {"case_id": case_id, "error": "JSON parse failure"}
        else:
            r = {"case_id": case_id, "error": (proc.stderr[-500:] or "no output")}
        rows.append(r)
        if r.get("error"):
            print(f"ERROR: {r['error']}")
        else:
            tags = []
            if not filelevel and r.get("has_loop"):
                tags.append("loop")
            if r["has_internal_call"]:
                tags.append("internal")
            if r["has_external_interface_call"]:
                tags.append("ext-iface")
            if r["has_external_concrete_call"]:
                tags.append("ext-concrete")
            print(",".join(tags) or "none")

    if filelevel:
        fieldnames = ["case_id", "functions_scanned", "has_internal_call",
                      "has_external_interface_call", "has_external_concrete_call",
                      "call_detail", "error"]
        out_path = RQ2_DIR / "rq2b_structural_filelevel.csv"
    else:
        fieldnames = ["case_id", "functions", "has_loop", "has_internal_call",
                      "has_external_interface_call", "has_external_concrete_call",
                      "call_detail", "error"]
        out_path = OUT_CSV
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, restval="")
        writer.writeheader()
        writer.writerows(rows)
    print(f"\n[ok] -> {out_path}")


if __name__ == "__main__":
    main()
