# Mechanical/Structural Dependency Analysis — Design Notes

**Status: design only, nothing implemented yet.** This document reconciles the
existing RQ2-A manual specification-profile rules (`First Revision/phase_reviews/README.md`,
§6) with a new, separate mechanical/structural analysis intended to explain why
the `@During` (n=20) and `@Post` (n=28) local-dependency-size distributions in
`tab:rq2-local` are nearly identical (median 4 vs 4 relevant statements; 5.5 vs
6.5 unique variables), rather than to recompute or replace the manual metric.

## 0. Motivating question

`tab:rq2-local`'s During/Post breakdown shows almost no difference in local
dependency size, which is mildly counter-intuitive (Post sits at function
exit; During sits mid-function). Candidate explanations to investigate:
- source-order position of the `@During` target within its function
- whether `@Post`'s backward dependency is actually function-wide or confined
  to a handful of statements
- whether local dependency size tracks annotation form (During/Post) at all,
  vs. tracking the data/control dependency structure of the values the intent
  references, independent of where the annotation sits

This is a **descriptive/explanatory structural analysis**, not a re-derivation
of ground truth and not a confirmatory hypothesis test.

## 1. Hard boundary: manual metric vs. mechanical metric are different things

`manual_relevant_statements` / `manual_unique_values` (README §6) are
**semantic, load-bearing** judgments: a statement counts only if the *selected
relation's own soundness* depends on it, including independent constraints
whose variables never appear in the annotation text at all (README §6,
category (c)).

`mechanical_dependency_size` (new) is a **structural** quantity: the backward
closure of data dependence (reaching-definitions) and control dependence
(post-dominator-based) from the intent's referenced values, computed on
IntentChecker's own CFG plus a lightweight per-statement def/use extraction.

**These are not interchangeable, and the mechanical number is never reported
as a corrected/true version of the manual number.** The existing README §6
definition is not modified by this work. Every case gets both numbers side by
side, plus a categorized reason when they disagree (§5).

## 2. Five points carried over from the existing manual-counting rules

① **Definitions stay separate in the record.** `manual_relevant_statements`
and `mechanical_dependency_size` are two distinct columns; neither overwrites
the other, and the CSV/sheet that stores this analysis must never collapse
them into one "corrected" figure.

② **Function-call atomicity, applied identically on both sides.** README §6
already excludes a called function's internal statements from
`manual_relevant_statements` ("Additional functions required" counts it once,
atomically). The mechanical slicer must stop at the same boundary: a call
statement (`x = getAmount(a);`) is included in the local slice as one
def/use node (def={x}, use={a}), but the callee body is never expanded. This
also means the mechanical analysis is **intraprocedural only** for ordinary
function calls — it does not need to solve cross-function/cross-contract
aliasing or external-call side effects, because the manual metric's own scope
boundary already excludes all of that.

**Modifiers are not covered by this atomicity rule — confirmed against
README §Step 1.** Unlike a function call, a Solidity modifier is spliced
directly into the annotated function's own body at compile time (the `_;`
placeholder), and README §Step 1 treats a modifier the same as any other
code: *"an unrelated modifier on the same function ... don't count it
anywhere"* — i.e. modifiers are judged by the ordinary load-bearing test, not
auto-excluded as an atomic external dependency the way a called function is.
`annotation_plans.md`'s modifier mentions (`canDistr`, `onlyWhitelist`,
`onlyOwner`) are all reachability-scenario setup, not load-bearing content —
consistent with the general rule (§6, README) that a pure boolean gate
(`require(...)` with no redefinition) is reachability-only and excluded.
Because IntentChecker's own CFG construction almost certainly inlines
modifier bodies into the annotated function's CFG (mirroring Solidity's own
compile-time semantics), the mechanical slicer needs **no special-casing for
modifiers at all**: modifier statements are just ordinary nodes in the same
function's CFG, and the existing reachability-vs-redefinition filter (used
for `require`/`revert` generally, see the control-dependency refinement in §8)
already produces the right answer — included only if a modifier statement
redefines a value the relation depends on.

③ **Independent constraints are an expected mechanical blind spot, not an
error signal.** README §6's category (c) — a statement establishing a fact
the relation's soundness depends on, without its variables appearing in the
annotation text — will generally *not* sit on a data/control dependence path
from the target expression, so a pure reaching-definitions + post-dominator
slice will not find it. When `manual > mechanical` and the missing statement
is this kind, tag the discrepancy `independent_semantic_constraint` (§5), not
`manual_error`.

④ **Generic vs. protocol-specific library semantics stay out of the local
slice comparison.** README §6 Step 2 (SafeMath-style generic arithmetic vs.
protocol-specific library behavior) is part of *Semantic Reach*/Context
breadth, not part of `Relevant statements`/`Unique relevant program values`.
Because ② already treats every call atomically regardless of whether the
callee is generic or protocol-specific, the mechanical slicer does not need
its own generic/protocol-specific classifier — that classification is a
Semantic Reach concern and is out of scope for this local-dependency-size
analysis.

⑤ **Off-by-one on target-statement inclusion.** README §6 always includes the
target/annotated statement itself in `manual_relevant_statements`. Report two
mechanical numbers, not one:
- `mechanical_dependency_size` — backward-slice statements *excluding* the
  target statement itself.
- `mechanical_slice_with_target` — `mechanical_dependency_size + 1`.

Compare `mechanical_slice_with_target` against `manual_relevant_statements`
(both include the target); never compare `manual_relevant_statements` against
the excluding version.

## 3. Sixth point (new, surfaced while writing this up): unique-value exclusion rules must be mirrored

README §6 has several specific exclusion rules for `Unique relevant program
values` that a naive syntactic def/use extractor will not automatically
respect unless they are encoded explicitly:
- a bare, unnamed `return expr;`'s `returnExpression` is not counted as a
  separate value (synonymous with the RHS already counted); a *named* return
  variable (`returns (uint256 result)`) is counted normally.
- a raw loop index/key variable (`i` in `container[i]`) is not counted; the
  container and, if extracted to its own local, the per-element value are
  counted separately.

The mechanical variable-extraction pass must apply the same two exclusions,
or `mechanical_unique_values` will not be comparable to
`manual_unique_values` for reasons that have nothing to do with the
data/control-dependence question this analysis is actually about.

## 4. Aliasing — narrowed scope (per this session's discussion)

**Not** the criterion originally proposed ("the same mapping/array is indexed
by more than one distinct expression somewhere in the file/function"). A
whole-file scan under that criterion found 8/44 cases, but inspection showed
most are not actually ambiguous (`ticks[lowerTick]`/`ticks[upperTick]` are
conventionally distinct; `numscout_HIT`'s `blacklist[investor]` /
`blacklist[msg.sender]` are provably equal in-function via
`address investor = msg.sender;`, and the two accesses are in different
scopes — the modifier vs. the function body — besides).

**Correct criterion**: flag a case `alias_sensitive` only when, within the
function's CFG, there exists a write to storage-aggregate `M[e1]` that is a
**candidate reaching definition** (i.e., CFG-reachable predecessor with no
provably-intervening kill) for a read of `M[e2]` on the intent's dependency
path, where `e1` and `e2` are syntactically different index expressions and
neither provably equal nor provably distinct. Do not pre-count how many of
the 48 cases satisfy this before the slicer exists — the whole-file grep is
not a valid proxy for it. Determine the actual count as a byproduct of
running the pilot (§6).

When this situation is detected, the conservative (may-alias) choice is to
include the candidate write in the slice, and the case's mechanical result
must carry an explicit note (`alias_uncertainty` in the discrepancy taxonomy,
§5) rather than being reported as a plain number with no caveat.

## 5. Discrepancy taxonomy (required field, not a bare number)

**Trigger on set mismatch, not count mismatch.** Comparing bare counts misses
the case where `manual = {A,B,C,D}` and `mechanical = {A,B,E,F}` — same size,
half disjoint. Store the actual statement/variable identifiers on both sides
(§11) and compute `manual_only` / `mechanical_only` as set differences; a
discrepancy exists (and must be tagged) whenever either difference set is
non-empty, **even if `|manual| == |mechanical_slice_with_target|`.** Count
fields are a summary derived from the sets, not the primary comparison.

For every case with a non-empty `manual_only` or `mechanical_only` set (for
either relevant-statements or unique-variables), record one or more of:

| Tag | Meaning |
|---|---|
| `manual_omission` | manual count genuinely missed a statement the mechanical slice correctly includes |
| `mechanical_over_approximation` | mechanical slice includes something not actually load-bearing for the selected relation (e.g. a syntactically-reachable but semantically-irrelevant definition) |
| `alias_uncertainty` | inflated by the may-alias conservative treatment (§4) |
| `independent_semantic_constraint` | manual-only, per README §6(c) — mechanical structurally cannot see this (§2③) |
| `control_dependency_difference` | disagreement traces to which branches/guards are counted as control-relevant |
| `call_treated_atomically` | disagreement traces to where the call boundary was drawn (should be rare if ② is implemented correctly — investigate if it appears) |
| `other` | anything not covered above; must include a one-line explanation, not just the tag |

A case may carry more than one tag if more than one factor contributes.
**Do not default to `manual_omission`** — that is the conclusion of last
resort, only after the other categories have been checked and ruled out.

## 6. Path-insensitivity caveat (label, precisely — don't overclaim a direction)

IntentChecker's engine is path-insensitive, so reaching-definitions computed
on its CFG will merge definitions from different branches — this specific
mechanism pushes toward **over-approximating** path-specific dependencies
(a definition that's only reachable on one branch can still get pulled into
the slice). **This does not mean the mechanical analysis is a sound
over-approximation of dependencies in general.** Incomplete def/use
extraction rules, opaque-call treatment (§2②), and conservative aliasing
(§4) can each independently cause the slice to *miss* a real dependency too.
State the caveat precisely:

> Because reaching definitions are computed path-insensitively, branch
> merging may introduce feasible-on-some-path-only definitions into the
> mechanical slice, over-approximating path-specific dependencies. This does
> not imply the overall mechanical analysis soundly over-approximates every
> dependency an execution could have — its completeness additionally depends
> on the def/use extraction and aliasing rules (§3–4), which can also miss a
> real dependency.

## 7. Position metric

Use **source-order statement ordinal** within the annotated function
(`target statement's position among the function's executable statements,
in program order`), not CFG node index — CFG traversal order for parallel
branches is an artifact of construction order (DFS/BFS/edge-insertion), not a
meaningful "how far into the function" measure. Source order answers the
actual question ("is the `@During` target near the top or the bottom of the
function as written") directly and needs no CFG traversal at all — it is
computable from the source text alone, before touching the CFG.

**`@During`-only; `@Post` is N/A, not a synthetic 1.0.** `@Post` attaches to
function entry/exit/final-state (README R1-4), not to one source statement,
so there is no well-defined ordinal for it. Forcing `position = 1.0` for
every `@Post` case would stack all 28 Post cases at an artificial single
point and distort any later position-vs-dependency-size comparison. Store
`target_source_position = N/A` for `@Post` cases and keep the metric
`@During`-only. Store the raw numerator/denominator alongside the ratio —
`2/4` and `20/40` are the same ratio but structurally different functions,
and only the raw pair preserves that.

## 8. Control dependency — verify CFG exit representation first, and define the closure algorithm explicitly

**The backward slice is a single fixpoint closure, not two separate
computations unioned once.** Starting from the intent-referenced values at
the target observation point: repeatedly (a) add the reaching definitions of
any used value already in the slice, and (b) add the control predicate(s)
each newly-added statement structurally depends on, until no new
intraprocedural statement is added. Data dependence alone would miss, e.g.,
`if (cond) { x = a + b; } y = x;` needing `cond` once `x`'s definition is
pulled in by data dependence on `y`.

**Exclude pure reachability guards from the control-dependency count, to
stay comparable with manual counting.** A `require`/`revert` that does not
redefine any value is, by construction, a control predicate for essentially
every later statement in the function (if it fails, nothing after it
executes) — counting every such guard as a "control dependency" would make
`control_dependent_statements` enormous and uninformative for almost any
real contract, and would be inconsistent with README §6's own established
treatment of bare `require(...)` as reachability-only (excluded, not
counted). Only ordinary branch/loop conditions (`if`/`else`/loop guards whose
predicate is not a pure revert-on-failure gate) count toward
`control_dependent_statements`. If a `require`/`revert` statement also
redefines a value the relation depends on, it is included via the ordinary
data-dependence rule instead — not as a control dependency.

**Before computing anything**, empirically check how
`Analyzer/StaticCFGFactory.py` / `Interpreter/Engine.py` represent
`require`/`revert`/`return`/exceptional control flow as CFG nodes and edges
(do they all funnel to one exit node? are reverts modeled as edges to a
distinct sink, or dropped?). Do not assume "it's a standard algorithm"
implies "automatically correct on this CFG" — verify against this CFG's
actual construction semantics first.

## 9. Statistics policy

**Current `tab:rq2-local` During/Post prose: no formal significance testing.**
Justification is the study-design one, not a population-size one:

> RQ2 characterizes the amount of local program context associated with an
> expressible intent; the During/Post breakdown is a descriptive
> characterization of contextual variation within the benchmark, not a
> confirmatory hypothesis test. Median/IQR/range are reported directly;
> Cliff's delta, bootstrap CIs, and Mann–Whitney U are not needed because they
> would not materially change an already visually-overlapping descriptive
> comparison, and introducing formal testing risks reframing this
> characterization as a During-vs-Post comparative study, which it is not.

**Do not justify this by "48 is the full population, not a sample."** That
claim is contestable (a reviewer can reasonably say the conceptual population
is "real-world Solidity numeric logic errors," of which 48 is a sample) and
should not appear in the paper or in a response to reviewers.

**Mechanical analysis (once it exists): decide statistics after seeing
results, not before.** Do not pre-commit to Spearman correlation or any other
specific test. If the mechanical analysis ends up supporting a specific
explanatory claim (e.g. "dependency depth explains local size better than
annotation form"), a magnitude-of-association number (plain correlation
coefficient, reported descriptively) becomes appropriate *for that specific
claim* — decide this after the pilot, not now.

## 9.5 `dependency_depth` — loop cycles must be collapsed before "longest chain" means anything

A loop such as `while (...) { x = x + y; }` creates a cycle in the def-use
graph (`x` depends on a previous `x`), so "longest backward chain" is
undefined as stated. **Definition**: collapse each strongly connected
component (SCC) of the intraprocedural dependency graph into a single node,
then `dependency_depth` = the longest path (number of edges) from an
intent-referenced value to a source value (parameter, state-variable read,
literal, or opaque call result) in the resulting condensation DAG, which is
guaranteed acyclic.

**Pilot recommendation: defer this metric.** It is the most implementation-
risky of the mechanical metrics (SCC + condensation + DAG longest-path is
more machinery than the rest of §11 combined) and was the least load-bearing
item in the original motivating question (§0). Run the pilot (§10) without
`dependency_depth` first; add it only if slice size and position turn out not
to explain the During/Post pattern on their own.

## 10. Implementation order

1. **Verify, don't assume** (empirical, no code changes yet):
   - CFG branch/exit representation (§8)
   - per-Solidity-statement-type def/use extraction rules (assignment,
     compound assignment, `require`/`revert` as use-only, tuple/multi-return
     assignment, struct/mapping field writes)
   - the aliasing candidate-detection rule (§4) — confirm it's checkable
     against this CFG's structure
2. **Pilot on 3–5 cases** spanning: a pure-@During case, a pure-@Post case, a
   case with a container/mapping access, a case with a call inside the
   relevant statements, and one of the two extreme cases already identified
   (`web3bugs_58_H_02`, 20 relevant statements — largest @During).
   Compare pilot results against the existing manual profile by hand; refine
   the three rules above before scaling.
3. **Run on all 48** expressible cases (not a sample) once the pilot rules are
   stable.
4. **Categorize every discrepancy** using the §5 taxonomy — no case is left as
   a bare number mismatch.
5. **Only then** decide what, if anything, goes into the paper beyond the
   already-agreed descriptive During/Post table, and what (if any) mechanical
   analysis narrative/statistics are warranted.

## 11. Output schema (for the eventual CSV/sheet)

**Terminology note**: the manuscript now says "Unique relevant *variables*"
(RQ2 table text), but the live `rq2a_specification_profile.xlsx` column is
still named `unique_values` and is queried by that name throughout the
existing RQ1/RQ2 tooling. Do not rename the existing xlsx column (would break
every script that already reads it) — keep `manual_unique_values` as the
schema name here (mapped 1:1 to the xlsx's `unique_values` column) and note
in any write-up that it is reported in the manuscript as "Unique relevant
variables."

One row per case:

```
case_id
manual_relevant_statements          # README §6, unchanged
manual_relevant_statement_ids       # set: which statements, not just how many
mechanical_dependency_size          # backward slice, excluding target
mechanical_slice_with_target        # + 1
mechanical_statement_ids            # set, including target
manual_only_statement_ids           # manual_relevant_statement_ids - mechanical_statement_ids
mechanical_only_statement_ids       # mechanical_statement_ids - manual_relevant_statement_ids
manual_unique_values                # README §6, unchanged (xlsx column name; == manuscript's "unique relevant variables")
manual_unique_value_ids
mechanical_unique_values            # mirrors §3's exclusion rules
mechanical_unique_value_ids
manual_only_value_ids
mechanical_only_value_ids
target_source_ordinal               # @During only; N/A for @Post
target_function_statement_count     # @During only; N/A for @Post
target_source_position              # ordinal / count; @During only; N/A for @Post (not 1.0)
dependency_depth                    # SCC-condensation longest path (§9.5); deferred from pilot 1
control_dependent_statements        # ordinary branch/loop guards only, excludes pure require/revert reachability gates (§8)
alias_sensitive                     # bool, per §4's narrowed criterion
discrepancy_tags                    # semicolon-separated, from §5; set-based trigger, not count-based
discrepancy_note                    # one-line free text, required if tags present
```
