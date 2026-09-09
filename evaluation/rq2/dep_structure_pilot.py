"""Pilot mechanical/structural dependency analysis — see dep_structure_analysis_design.md.

Reuses IntentChecker's own CFG (Analyzer/StaticCFGFactory.py via main.simulate_inputs)
and Domain.IR's Statement/Expression IR to compute, per pilot case:
  - mechanical_dependency_size / mechanical_slice_with_target
  - mechanical_unique_variables
  - target_source_position (@During only)
  - control_dependent_statements (ordinary if/for guards only; require/revert
    reachability gates excluded per design doc §8)

This is PILOT code: run on a handful of cases to validate the approach before
scaling to all 48. Not wired into any CI/paper pipeline.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import networkx as nx

from main import simulate_inputs, contract_analyzer  # noqa: E402


# ---------------------------------------------------------------- IR walk ---

def _walk_expr_identifiers(expr, out: set[str]):
    """Recursively collect canonical value-references from an Expression tree.

    Mirrors README §6's exclusion rules: a bare loop index used only as
    container[index] is not itself counted (only the container, and the
    extracted per-element local if any); everything else that looks like an
    independently-referenceable name (state var, param, local, struct/mapping
    field chain) is counted as one entry, using its own source text as the key
    so `balances[msg.sender]` and `balances[investor]` are distinct entries
    but repeated references to the same expression collapse to one.
    """
    if expr is None:
        return
    # index/member access: container[index] or a.b
    if getattr(expr, "access", None) == "index_access" or getattr(expr, "index", None) is not None:
        # IMPORTANT: use the SAME canonical key (_expr_text, full
        # "container[index]" form) that stmt_def_use() uses for the def
        # side of an indexed assignment (`balances[msg.sender] = ...` defs
        # "balances[msg.sender]", not bare "balances"). An earlier version
        # of this function collapsed every indexed access down to just the
        # container name, which silently broke reaching-definitions for
        # every mapping/array write (def key "balances[msg.sender]" could
        # never match a use key "balances" -- confirmed via web3bugs_112_H_01
        # producing an empty slice despite two on-point assignments in the
        # function body). README §6's loop-index exclusion (don't count the
        # bare index variable itself, e.g. `i` in `arr[i]` inside a `for`)
        # is NOT yet implemented here -- this pilot always keeps the full
        # indexed form. Revisit before scaling to all 48 cases if a
        # container is written/read under many distinct loop-index values
        # within one function (would currently over-count as distinct keys).
        full_text = _expr_text(expr)
        if full_text:
            out.add(full_text)
        else:
            base_name = _expr_text(expr.base)
            if base_name:
                out.add(base_name)
        idx = expr.index
        if idx is not None and getattr(idx, "identifier", None) is None:
            _walk_expr_identifiers(idx, out)
        return
    if getattr(expr, "member", None) is not None and expr.base is not None:
        text = _expr_text(expr)
        if text:
            out.add(text)
        return
    if getattr(expr, "identifier", None) is not None:
        out.add(expr.identifier)
        return
    # "function" (the callee in a call expression) is deliberately NOT
    # walked wholesale -- a called function's own name is not a "value"
    # (README §6 / design doc §2②: atomic dependency, counted separately as
    # "Additional functions required", never folded into Unique relevant
    # program values). BUT for a method-style call (`_borrowedTokens.sub(x)`,
    # `POOLED_CREDIT_LINE.getPrincipal(_id)`), `.function` is itself a member
    # expression whose `.base` is the call's RECEIVER -- and the receiver
    # IS still a value reference (README's own established convention: a
    # call-receiver like `lpGauge` in `ILpGauge(lpGauge).userCheckpoint(...)`
    # is counted even though the callee name isn't, see
    # phase_reviews/35_web3bugs_112_H_01). Excluding `.function` wholesale
    # silently dropped the receiver too -- confirmed via web3bugs_101_H_01,
    # where `_borrowedTokens.sub(POOLED_CREDIT_LINE.getPrincipal(_id))`
    # caused `_borrowedTokens`'s OWN defining statement to be missed
    # entirely from the backward slice, since `_borrowedTokens` only
    # appeared as this call's receiver. Fixed: walk `.function.base` (the
    # receiver) when present; still never walk `.function`'s own
    # identifier/member name.
    fn = getattr(expr, "function", None)
    if fn is not None:
        fn_base = getattr(fn, "base", None)
        if fn_base is not None:
            _walk_expr_identifiers(fn_base, out)
    for attr in ("left", "right", "operand", "base", "index", "condition",
                 "true_expr", "false_expr", "expression"):
        child = getattr(expr, attr, None)
        if child is not None and hasattr(child, "__dict__"):
            _walk_expr_identifiers(child, out)
    for attr in ("arguments", "elements"):
        seq = getattr(expr, attr, None)
        if seq:
            for item in seq:
                if hasattr(item, "__dict__"):
                    _walk_expr_identifiers(item, out)
    named = getattr(expr, "named_arguments", None)
    if named:
        for item in named.values():
            if hasattr(item, "__dict__"):
                _walk_expr_identifiers(item, out)


def _expr_text(expr) -> str | None:
    """Best-effort canonical text for a value reference (for set-identity, not display)."""
    if expr is None:
        return None
    ident = getattr(expr, "identifier", None)
    if ident is not None and getattr(expr, "index", None) is None and getattr(expr, "member", None) is None:
        return ident
    if getattr(expr, "index", None) is not None:
        base_txt = _expr_text(expr.base)
        idx = expr.index
        idx_txt = (getattr(idx, "identifier", None) or getattr(idx, "literal", None)
                   or _expr_text(idx) or "<expr>")
        return f"{base_txt}[{idx_txt}]" if base_txt else None
    if getattr(expr, "member", None) is not None:
        base_txt = _expr_text(expr.base)
        return f"{base_txt}.{expr.member}" if base_txt else expr.member
    lit = getattr(expr, "literal", None)
    if lit is not None:
        return None  # literals are not values
    return None


def stmt_def_use(stmt) -> tuple[set[str], set[str]]:
    """def/use sets for one Statement, per its statement_type."""
    defs: set[str] = set()
    uses: set[str] = set()
    t = stmt.statement_type
    if t == "variableDeclaration":
        if stmt.var_name:
            defs.add(stmt.var_name)
        _walk_expr_identifiers(stmt.init_expr, uses)
    elif t == "assignment":
        left_txt = _expr_text(stmt.left)
        if left_txt:
            defs.add(left_txt)
        else:
            _walk_expr_identifiers(stmt.left, uses)
        if stmt.operator != "=":
            # compound assignment (+=, -=, ...) also uses the LHS's prior value
            if left_txt:
                uses.add(left_txt)
        # base/index of an indexed LHS are uses even though the slot is a def
        if getattr(stmt.left, "index", None) is not None:
            _walk_expr_identifiers(stmt.left.base, uses)
            idx = stmt.left.index
            if getattr(idx, "identifier", None) is None:
                _walk_expr_identifiers(idx, uses)
        _walk_expr_identifiers(stmt.right, uses)
    elif t == "functionCall":
        _walk_expr_identifiers(stmt.function_expr, uses)
    elif t == "return":
        _walk_expr_identifiers(stmt.return_expr, uses)
    elif t == "revert":
        for a in (stmt.arguments or []):
            _walk_expr_identifiers(a, uses)
    elif t == "unary":
        txt = _expr_text(stmt.operand)
        if txt:
            defs.add(txt)
            uses.add(txt)
        else:
            _walk_expr_identifiers(stmt.operand, uses)
    # break/continue: no def/use
    return defs, uses


# ------------------------------------------------------------ CFG helpers ---

def find_intent_nodes(graph):
    return [n for n in graph.nodes if getattr(n, "intents", None)]


def stmt_nodes(graph):
    return [n for n in graph.nodes if getattr(n, "statements", None)]


def region_condition_map(graph):
    """Map each node -> list of (condition_node) it is control-dependent on,
    for ordinary if/for guards only (not require/revert -- those aren't
    modeled as condition_node branch/join structures at all in this CFG, see
    design doc §8, so excluding them is automatic here, not a separate rule).
    """
    cond_nodes = [n for n in graph.nodes if getattr(n, "condition_node", False)]
    node_conditions: dict = {n: [] for n in graph.nodes}
    for cond in cond_nodes:
        name = cond.name
        # find matching true/false and join nodes by naming convention
        suffix = name.split("_")[-1]
        prefix = "if" if name.startswith("if_condition") else (
            "for" if name.startswith("for_cond") else None)
        if prefix is None:
            continue
        true_name = f"{prefix}_true_{suffix}" if prefix == "if" else f"for_body_{suffix}"
        join_name = f"{prefix}_join_{suffix}"
        false_name = f"if_false_{suffix}" if prefix == "if" else None
        true_node = next((n for n in graph.nodes if n.name == true_name), None)
        join_node = next((n for n in graph.nodes if n.name == join_name), None)
        false_node = next((n for n in graph.nodes if n.name == false_name), None) if false_name else None
        if true_node is None:
            continue
        try:
            # Primary definition: nodes strictly between the branch entry and
            # the join point. FALLS BACK when the join node isn't actually
            # reachable from the branch at all -- confirmed real case: a
            # trailing `if` as a function's last statement (nothing follows
            # it) can have an `if_join_N` node that exists structurally but
            # is disconnected from any real path out of the branch (no code
            # after the if to join back into). There, `descendants(true) -
            # descendants(false)` is used instead: nodes reachable from the
            # true branch but NOT also reachable from the false branch,
            # which isolates true-branch-exclusive content without depending
            # on the join node being reachable at all (confirmed via
            # web3bugs_58_H_02's performance-fee `if`, the function's last
            # statement: target had no path to its own `if_join_74`).
            if join_node is not None and nx.has_path(graph, true_node, join_node):
                inside = nx.descendants(graph, true_node) & nx.ancestors(graph, join_node)
            elif false_node is not None:
                inside = nx.descendants(graph, true_node) - nx.descendants(graph, false_node)
            else:
                inside = nx.descendants(graph, true_node)
            inside.add(true_node)
        except nx.NetworkXError:
            continue
        for n in inside:
            node_conditions.setdefault(n, []).append(cond)
        if prefix == "if" and false_node is not None:
            try:
                if join_node is not None and nx.has_path(graph, false_node, join_node):
                    inside_f = nx.descendants(graph, false_node) & nx.ancestors(graph, join_node)
                else:
                    inside_f = nx.descendants(graph, false_node) - nx.descendants(graph, true_node)
                inside_f.add(false_node)
            except nx.NetworkXError:
                inside_f = set()
            for n in inside_f:
                node_conditions.setdefault(n, []).append(cond)
    return node_conditions


# ------------------------------------------------------------ slicer core ---

def backward_slice(graph, target_node, target_clauses):
    """Intraprocedural backward slice: fixpoint over data + control dependence.

    Returns (included_stmt_nodes, control_cond_nodes, unique_values).
    `included_stmt_nodes` excludes target_node itself (caller adds +1).
    """
    node_conditions = region_condition_map(graph)
    by_def: dict[str, list] = {}
    node_du: dict = {}
    for n in stmt_nodes(graph):
        stmt = n.statements[0]
        d, u = stmt_def_use(stmt)
        node_du[n] = (d, u)
        for name in d:
            by_def.setdefault(name, []).append(n)

    # seed: values referenced by the intent's own clauses. Clause shape
    # varies by kind ({'kind':'direct','lhs':...,'rhs':...} for comparisons,
    # {'kind':'changed','var':...,'expect_changed':...} for changed/unchanged,
    # and others not yet seen in the pilot) -- rather than hardcoding each
    # kind's field names, walk every Expression-valued field generically so
    # a clause shape we haven't hand-checked yet still seeds correctly
    # instead of silently producing an empty slice (the bug found for
    # web3bugs_112_H_01's 'changed' clauses, which only has a 'lhs'/'rhs'-
    # shaped extractor previously and produced zero seeds).
    seed_uses: set[str] = set()
    for clause in target_clauses:
        for key, val in clause.items():
            if key == "kind" or not hasattr(val, "__dict__"):
                continue
            _walk_expr_identifiers(val, seed_uses)

    included_stmt: set = set()
    included_cond: set = set()
    unique_values: set[str] = set(seed_uses)
    frontier = set(seed_uses)
    seen_frontier: set[str] = set()

    def ancestors_of(node):
        try:
            return nx.ancestors(graph, node)
        except nx.NetworkXError:
            return set()

    # @Post intents attach to the function's generic exit_node -- but for a
    # function that ends via an explicit `return`/`revert` on every path,
    # exit_node has ZERO predecessors (the real sink for those paths is the
    # separate return_exit/error_exit node FunctionCFG creates alongside it;
    # see Utils/CFG.py's FunctionCFG.__init__). nx.ancestors(graph, exit_node)
    # is then the empty set, so every candidate definition gets rejected by
    # the `cand not in target_ancestors` check below and the slice comes back
    # completely empty -- confirmed concretely via web3bugs_70_H_05 (a @Post
    # case whose own analysis.md explicitly lists a `for` loop as a relevant
    # statement, yet backward_slice found 0 included statements before this
    # fix). Fix: when the target is one of a function's exit-type sink nodes
    # (exit_node / return_exit / error_exit), a @Post's "ancestors" should be
    # the UNION of ancestors of ALL such sinks in this function -- the intent
    # is meant to hold at whichever exit point execution actually takes, and
    # statically we don't know which one that is.
    is_exit_sink = (getattr(target_node, "function_exit_node", False)
                    or getattr(target_node, "return_exit_node", False)
                    or getattr(target_node, "error_exit_node", False))
    if is_exit_sink:
        exit_sinks = [n for n in graph.nodes if (getattr(n, "function_exit_node", False)
                                                  or getattr(n, "return_exit_node", False)
                                                  or getattr(n, "error_exit_node", False))]
        target_ancestors = set()
        for sink in exit_sinks:
            target_ancestors |= ancestors_of(sink)
    else:
        target_ancestors = ancestors_of(target_node)
    # Scope guard: a candidate def is only a legitimate binding for the
    # target's reference if every branch/loop condition gating the candidate
    # ALSO gates the target -- i.e. the candidate's declaring scope structurally
    # contains (or equals) the target's own scope. Without this, `by_def` keyed
    # on bare name alone conflates same-named locals declared in disjoint
    # sibling blocks as if they were one variable (confirmed real bug via
    # web3bugs_58_H_02: three separate `uint256 toMint = ...;` declarations,
    # one each inside three mutually-exclusive sibling `if` blocks -- management
    # fee, protocol fee, performance fee -- were all being pulled into the
    # performance-fee target's backward slice merely by sharing the name
    # "toMint", even though CFG ancestry alone doesn't distinguish "on some
    # path before the target" from "in a scope actually visible at the
    # target"). This is a coarse approximation (branch-condition-set
    # containment, not true lexical scoping) but correctly rejects the
    # sibling-block case above and any equivalent shape.
    target_conditions = set(node_conditions.get(target_node, []))

    changed = True
    while changed:
        changed = False
        new_frontier = set()
        for val in list(frontier):
            if val in seen_frontier:
                continue
            seen_frontier.add(val)
            for cand in by_def.get(val, []):
                if cand is target_node or cand not in target_ancestors:
                    continue  # only predecessors of the target are candidates
                cand_conditions = set(node_conditions.get(cand, ()))
                # Comparable in EITHER direction is fine: cand_conditions
                # subset of target's (cand is at the same or an outer scope)
                # OR target's subset of cand's (cand is nested deeper within
                # the same scope chain the target is also inside -- e.g. a
                # for-loop computing a value the target uses later in the
                # very same if-block; a one-directional-only check here
                # wrongly excluded exactly this shape, dropping
                # web3bugs_58_H_02's minLpPriceFactor-computing loop entirely).
                # Reject only when NEITHER is a subset of the other, i.e. the
                # two sit in genuinely incompatible sibling branches (the
                # three-separate-toMint-declarations shape this check exists
                # to catch).
                if not (cand_conditions <= target_conditions or target_conditions <= cand_conditions):
                    continue  # declared in a mutually-exclusive sibling scope not visible at the target
                if cand not in included_stmt:
                    included_stmt.add(cand)
                    changed = True
                    _, u = node_du[cand]
                    new_frontier |= u
                    unique_values |= u
                    for cond in node_conditions.get(cand, []):
                        if cond not in included_cond:
                            included_cond.add(cond)
                            changed = True
                            cexpr = getattr(cond, "condition_expr", None)
                            cond_uses: set[str] = set()
                            _walk_expr_identifiers(cexpr, cond_uses)
                            new_frontier |= cond_uses
                            unique_values |= cond_uses
        frontier = new_frontier

    return included_stmt, included_cond, unique_values


# ------------------------------------------------ pretty-print + orig-line ---

def pretty_print_expr(expr) -> str:
    """Best-effort reconstruction of Solidity-like source text from the
    Expression IR. Not guaranteed to byte-match the original source (e.g.
    parenthesization/whitespace may differ) -- used only to (a) show a human-
    readable statement in this pilot's output and (b) as a text anchor to
    locate the corresponding line in target_contracts_original/. """
    if expr is None:
        return "?"
    lit = getattr(expr, "literal", None)
    if lit is not None and getattr(expr, "identifier", None) is None:
        return str(lit)
    if getattr(expr, "index", None) is not None:
        return f"{pretty_print_expr(expr.base)}[{pretty_print_expr(expr.index)}]"
    if getattr(expr, "member", None) is not None and expr.base is not None:
        return f"{pretty_print_expr(expr.base)}.{expr.member}"
    if getattr(expr, "function", None) is not None:
        fn = pretty_print_expr(expr.function)
        args = ", ".join(pretty_print_expr(a) for a in (expr.arguments or []))
        return f"{fn}({args})"
    if getattr(expr, "typeName", None) is not None and getattr(expr, "expression", None) is not None:
        return f"{expr.typeName}({pretty_print_expr(expr.expression)})"
    if getattr(expr, "condition", None) is not None:
        return (f"{pretty_print_expr(expr.condition)} ? {pretty_print_expr(expr.true_expr)} "
                f": {pretty_print_expr(expr.false_expr)}")
    if getattr(expr, "operator", None) is not None and (expr.left is not None or expr.right is not None):
        if expr.left is not None and expr.right is not None:
            return f"{pretty_print_expr(expr.left)} {expr.operator} {pretty_print_expr(expr.right)}"
        operand = expr.right if expr.right is not None else expr.left
        return f"{expr.operator}{pretty_print_expr(operand)}"
    if getattr(expr, "identifier", None) is not None:
        return expr.identifier
    if getattr(expr, "elements", None):
        return "[" + ", ".join(pretty_print_expr(e) for e in expr.elements) + "]"
    return "<expr>"


def pretty_print_stmt(stmt) -> str:
    t = stmt.statement_type
    if t == "variableDeclaration":
        return f"{stmt.var_name} = {pretty_print_expr(stmt.init_expr)}"
    if t == "assignment":
        return f"{pretty_print_expr(stmt.left)} {stmt.operator} {pretty_print_expr(stmt.right)}"
    if t == "functionCall":
        return pretty_print_expr(stmt.function_expr)
    if t == "return":
        return f"return {pretty_print_expr(stmt.return_expr)}"
    if t == "revert":
        return f"revert {stmt.identifier or ''}({stmt.string_literal or ''})"
    if t == "unary":
        return f"{pretty_print_expr(stmt.operand)}{stmt.operator}"
    return f"<{t}>"


import re as _re


def load_original_lines(case_id: str) -> list[str] | None:
    p = (Path(__file__).resolve().parents[2] / "evaluation" / "RQ1"
         / "target_contracts_original" / f"{case_id}.sol")
    if not p.exists():
        return None
    return p.read_text(encoding="utf-8", errors="replace").splitlines()


def find_function_span(lines: list[str], function_name: str) -> tuple[int, int] | None:
    """1-based [start,end] line span of a function's body via brace matching."""
    pat = _re.compile(r"\bfunction\s+" + _re.escape(function_name) + r"\s*\(")
    start = None
    for i, line in enumerate(lines):
        if pat.search(line):
            start = i
            break
    if start is None:
        return None
    depth = 0
    seen_open = False
    for i in range(start, len(lines)):
        depth += lines[i].count("{") - lines[i].count("}")
        if "{" in lines[i]:
            seen_open = True
        if seen_open and depth <= 0:
            return (start + 1, i + 1)
    return (start + 1, len(lines))


def find_original_line(lines: list[str], span: tuple[int, int] | None, def_name: str | None,
                        text_hint: str, operator: str | None = None) -> int | None:
    """Best-effort: within `span` (or whole file if None), find the line most
    likely corresponding to a statement defining/using `def_name`, preferring
    one that also shares tokens with `text_hint`. Returns a 1-based line
    number, or None if no reasonable candidate is found.

    A plain token-overlap score is NOT enough to disambiguate a read from a
    write of the same name -- e.g. `require(balances[msg.sender] >= amount, ...)`
    (a read-only reachability guard) and `balances[msg.sender] -= amount;`
    (the actual mutation) share every token (`balances`, `msg`, `sender`,
    `amount`) and tie under token overlap alone, and since ties resolved to
    the first/earlier candidate this previously mis-resolved an assignment's
    original line to an unrelated earlier `require(...)` guard on the same
    value (confirmed via web3bugs_112_H_01: `balances[msg.sender] -= amount`
    at the real L112 was reported as L107, the `require` two lines above).
    Fixed by scoring an exact operator match (e.g. the line containing `-=`
    when the statement itself is a `-=` assignment) far above plain token
    overlap, and by penalizing lines that are themselves a `require(...)`/
    `if (...)` guard when the statement being searched for is not itself a
    call/guard.
    """
    lo, hi = span if span else (1, len(lines))
    if not def_name:
        return None
    bare = def_name.split("[")[0].split(".")[0]
    word_re = _re.compile(r"\b" + _re.escape(bare) + r"\b")
    candidates = [i + 1 for i in range(lo - 1, min(hi, len(lines))) if word_re.search(lines[i])]
    if not candidates:
        return None
    if len(candidates) == 1:
        return candidates[0]
    hint_tokens = set(_re.findall(r"[A-Za-z_][A-Za-z0-9_]*", text_hint))
    guard_re = _re.compile(r"^\s*(require|if)\s*\(")
    # anchor on "<def_name> <operator>" together, NOT the operator alone --
    # `operator in line` alone false-matched web3bugs_29_H_11's "amount0 +="
    # target to line 175 (`amount1 += ...(amount0, ...)`), because that line
    # also contains "+=" (for a *different* LHS, amount1) and "amount0" (as
    # an argument), even though the real "amount0 +=" statement is line 183.
    lhs_op_re = None
    if operator and operator != "=":
        lhs_op_re = _re.compile(r"\b" + _re.escape(bare) + r"\s*" + _re.escape(operator))
    best, best_score = candidates[0], -1
    for ln in candidates:
        line = lines[ln - 1]
        line_tokens = set(_re.findall(r"[A-Za-z_][A-Za-z0-9_]*", line))
        score = len(hint_tokens & line_tokens)
        if lhs_op_re is not None and lhs_op_re.search(line):
            score += 100  # "<name> <op>" together: this line assigns to `bare` with this exact operator
        elif operator == "=" and _re.search(r"\b" + _re.escape(bare) + r"\s*(?<![=!<>+\-*/%^&|])=(?!=)", line):
            score += 100  # "<name> =" together (plain assignment/declaration)
        if guard_re.match(line):
            score -= 50  # a require(...)/if(...) guard is a read, not the def/use site we want
        if score > best_score:
            best, best_score = ln, score
    return best


def target_source_position(graph, target_node):
    nodes = sorted(stmt_nodes(graph), key=lambda n: getattr(n, "src_line", 0) or 0)
    lines = [getattr(n, "src_line", None) for n in nodes]
    if getattr(target_node, "src_line", None) not in lines:
        return None, None, None
    ordinal = lines.index(target_node.src_line) + 1
    total = len(lines)
    return ordinal, total, ordinal / total


# --------------------------------------------------------------- runner -----

def run_pilot_case(case_id: str, case_json_path: str, contract_name: str, function_name: str):
    print(f"\n=== {case_id} ===")
    records = json.loads(Path(case_json_path).read_text(encoding="utf-8"))
    simulate_inputs(records, silent=True)

    ccfg = contract_analyzer.contract_cfgs.get(contract_name)
    if ccfg is None:
        print(f"  [SKIP] contract {contract_name!r} not found")
        return None
    sigmap = ccfg.functions.get(function_name)
    if not sigmap:
        print(f"  [SKIP] function {function_name!r} not found")
        return None
    fcfg = list(sigmap.values())[0]
    graph = fcfg.graph

    targets = find_intent_nodes(graph)
    if not targets:
        print("  [SKIP] no intent-bearing node found in this function's CFG")
        return None

    orig_lines = load_original_lines(case_id)
    orig_span = find_function_span(orig_lines, function_name) if orig_lines else None
    if orig_lines is not None and orig_span is None:
        print(f"  [WARN] could not locate function {function_name!r} in target_contracts_original/{case_id}.sol "
              f"-- original-line lookup will be skipped")

    def _describe_node(n):
        """(pretty statement text, best-guess original-file line number).

        Original-line lookup is anchored on a def'd name when available; for
        def-less statements (a bare call, e.g. `userCheckpoint(msg.sender);`)
        there is nothing in `d`, so fall back to a use-side name, and failing
        that to the first identifier-looking token in the printed text --
        display/lookup convenience only, does not affect any counted metric.
        """
        stmt = n.statements[0]
        text = pretty_print_stmt(stmt)
        d, u = stmt_def_use(stmt)
        search_name = next(iter(d), None) or next(iter(u), None)
        if search_name is None:
            m = _re.search(r"[A-Za-z_][A-Za-z0-9_]*", text)
            search_name = m.group(0) if m else None
        operator = getattr(stmt, "operator", None) if stmt.statement_type in ("assignment", "unary") else (
            "=" if stmt.statement_type == "variableDeclaration" else None)
        orig_ln = None
        if orig_lines is not None:
            orig_ln = find_original_line(orig_lines, orig_span, search_name, text, operator)
        return text, orig_ln

    results = []
    for target_node in targets:
        for intent in target_node.intents:
            clauses = intent.get("clauses", [])
            included_stmt, included_cond, unique_values = backward_slice(graph, target_node, clauses)

            mech_dep_size = len(included_stmt)
            mech_slice_with_target = mech_dep_size + 1

            # target's own def/use folded into unique_values too
            if target_node.statements:
                d, u = stmt_def_use(target_node.statements[0])
                unique_values |= d | u

            ordinal, total, ratio = (None, None, None)
            if intent.get("type") == "during":
                ordinal, total, ratio = target_source_position(graph, target_node)

            target_text, target_orig_ln = (
                _describe_node(target_node) if target_node.statements else ("<no-statement / intent-only node>", None)
            )
            included_described = []
            for n in included_stmt:
                text, orig_ln = _describe_node(n)
                included_described.append((orig_ln, n.name, text))
            included_described.sort(key=lambda t: (t[0] is None, t[0] if t[0] is not None else 0))

            print(f"  intent line_no={intent.get('line_no')} type={intent.get('type')}")
            print(f"    target statement: [orig L{target_orig_ln}] {target_text}")
            print(f"    mechanical_dependency_size (excl. target) = {mech_dep_size}")
            print(f"    mechanical_slice_with_target              = {mech_slice_with_target}")
            print(f"    mechanical_unique_variables                = {len(unique_values)}  {sorted(unique_values)}")
            print(f"    control_dependent_statements (if/for only) = {len(included_cond)}  "
                  f"{[c.name for c in included_cond]}")
            if ordinal is not None:
                print(f"    target_source_position (@During only)     = {ordinal}/{total} = {ratio:.2f}")
            else:
                print("    target_source_position                     = N/A (@Post or unresolved)")
            print("    included statements (orig line, node name, text):")
            for orig_ln, name, text in included_described:
                print(f"      [orig L{orig_ln}] {name}: {text}")

            results.append({
                "case_id": case_id,
                "intent_line_no": intent.get("line_no"),
                "target_statement_text": target_text,
                "target_statement_orig_line": target_orig_ln,
                "included_statements": [
                    {"orig_line": orig_ln, "node_name": name, "text": text}
                    for orig_ln, name, text in included_described
                ],
                "mechanical_dependency_size": mech_dep_size,
                "mechanical_slice_with_target": mech_slice_with_target,
                "mechanical_unique_variables": len(unique_values),
                "mechanical_unique_variable_ids": sorted(unique_values),
                "control_dependent_statements": len(included_cond),
                "target_source_ordinal": ordinal,
                "target_function_statement_count": total,
                "target_source_position": ratio,
            })
    return results


PILOT_CASES = [
    ("web3bugs_58_H_02", "evaluation/RQ1/cases/web3bugs_58_H_02/web3bugs_58_H_02.json", "LpIssuer", "_chargeFees"),
    ("web3bugs_112_H_01", "evaluation/RQ1/cases/web3bugs_112_H_01/web3bugs_112_H_01.json", "StakerVault", "transfer"),
    ("web3bugs_45_H_01", "evaluation/RQ1/cases/web3bugs_45_H_01/web3bugs_45_H_01.json", "UToken", "borrow"),
    ("web3bugs_29_H_11", "evaluation/RQ1/cases/web3bugs_29_H_11/web3bugs_29_H_11.json", "ConstantProductPool", "burnSingle"),
    ("web3bugs_101_H_01", "evaluation/RQ1/cases/web3bugs_101_H_01/web3bugs_101_H_01.json", "LenderPool", "_calculatePrincipalWithdrawable"),
]

def _run_one_and_print(case_id: str):
    entry = next((c for c in PILOT_CASES if c[0] == case_id), None)
    if entry is None:
        print(f"[ERROR] unknown case_id {case_id!r}")
        sys.exit(2)
    _, path, contract, func = entry
    try:
        r = run_pilot_case(case_id, path, contract, func)
    except Exception as e:
        import traceback
        traceback.print_exc()
        r = None
    print("RESULT_JSON_START")
    print(json.dumps({case_id: r}, default=str))
    print("RESULT_JSON_END")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--single":
        # Run exactly one case in this (fresh) process -- main.py's
        # contract_analyzer/sa/batch_mgr are process-global singletons not
        # designed to be reset between cases (confirmed empirically: running
        # multiple cases in one process accumulates state across dependency
        # loads and hangs). Mirror run_case.py's one-case-per-process design.
        _run_one_and_print(sys.argv[2])
    else:
        import subprocess
        all_results = {}
        for case_id, path, contract, func in PILOT_CASES:
            print(f"\n=== {case_id} (subprocess) ===")
            proc = subprocess.run(
                [sys.executable, __file__, "--single", case_id],
                cwd=str(Path(__file__).resolve().parents[2]),
                capture_output=True, text=True, encoding="utf-8", errors="replace",
                timeout=180,
            )
            out = proc.stdout
            # surface the human-readable part (everything before the JSON marker)
            human = out.split("RESULT_JSON_START")[0]
            print(human.strip())
            if proc.returncode != 0:
                print(f"  [subprocess exit={proc.returncode}] stderr tail:\n{proc.stderr[-2000:]}")
            if "RESULT_JSON_START" in out:
                blob = out.split("RESULT_JSON_START", 1)[1].split("RESULT_JSON_END", 1)[0].strip()
                try:
                    all_results.update(json.loads(blob))
                except json.JSONDecodeError:
                    print("  [WARN] could not parse result JSON for this case")
        print("\n\n==== SUMMARY (JSON) ====")
        print(json.dumps(all_results, indent=2, default=str))
