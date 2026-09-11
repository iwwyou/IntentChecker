# RQ3: Comparison Analysis Summary

## Overview

Comparison of **IntentChecker** against **GPTScan** and **ScType** on **48 annotated cases**
containing numeric logic errors (erroneous accounting, inconsistent state updates, etc.)
in Solidity smart contracts.

- **IntentChecker**: Symbolic abstract interpretation with Z3 solver, guided by developer-specified intent annotations (pre/post-conditions).
- **ScType**: Static type-checking for financial type consistency, requiring per-contract type annotation files.
- **GPTScan**: LLM-based multi-step analysis pipeline targeting DeFi-specific vulnerability patterns (price manipulation, slippage, etc.).
- **NumScout**: LLM-pruned symbolic execution targeting five numeric defect patterns (Div~In~Path, Operator~Order~Issue, Exchange~Problem, Precision~Loss~Trend, Minor~Amount~Retention).

---

## 1. Detection Rates

| Tool | Detected | Total Evaluated | Rate |
|------|----------|----------------|------|
| IntentChecker | 48 | 48 | 100.0% |
| ScType | 4 | 9 | 44.4% |
| GPTScan (strict) | 0 | 48 | 0.0% |
| GPTScan (loose) | 27 | 48 | 56.2% |
| NumScout | 9 | 48 | 18.8% |

**Definitions:**
- **Strict detection**: The tool identifies the same *type* of bug as the ground truth
  (erroneous accounting / numeric logic error). GPTScan has no rules for this category,
  so strict detection is 0%.
- **Loose detection**: The tool produces *any* finding on the target .sol file, regardless
  of whether the finding matches the actual bug type.
- **ScType applicability**: Only 9 of 48 cases have ScType type annotation files.
  The remaining 39 cases are marked N/A.

---

## 2. Detection Matrix (all 48 annotated cases)

| Case | Contract.Function | IC | ScType | GPTScan (strict) | GPTScan (loose) | NumScout |
|------|-------------------|-----|--------|-------------------|-----------------|----------|
| flyinointment_SwordCrowdsale | SwordCrowdsale.refundMoney | Y | N/A | N | N | N |
| BoostToken_ind | BoostToken.sendETHToTeam | Y | N/A | N | Y | N |
| BoostToken_op | BoostToken.sendETHToTeam | Y | N/A | N | Y | N |
| EthereumGod | EthereumGod.swapAndLiquify | Y | N/A | N | Y | N |
| HIT | HIT.getTokens | Y | N/A | N | N | Y |
| Nokon | Nokon.buy | Y | N/A | N | N | Y |
| WANGMI | WANGMI._transfer | Y | N/A | N | Y | Y |
| 101_H_01 | LenderPool._calculatePrincipalWithdrawable | Y | N | N | Y | N |
| 112_H_01 | StakerVault.transfer | Y | N/A | N | Y | N |
| 113_H_05 | NFTPairWithOracle._lend | Y | N/A | N | N | N |
| 16_H_04 | Balances.applyTrade | Y | N/A | N | N | N |
| 16_H_06 | GasOracle.latestAnswer | Y | N/A | N | N | N |
| 192_H_01 | Lock.extendLock | Y | N/A | N | N | N |
| 29_H_08 | HybridPool._getReserves | Y | N/A | N | Y | N |
| 29_H_11 | ConstantProductPool.burnSingle | Y | N/A | N | Y | N |
| 31_H_01 | MyStrategy.manualRebalance | Y | N/A | N | Y | N |
| 35_H_08 | ConcentratedLiquidityPool.mint;burn | Y | N/A | N | Y | N |
| 35_H_10 | ConcentratedLiquidityPool.burn | Y | N/A | N | Y | N |
| 35_H_11 | Ticks.cross | Y | N/A | N | N | N |
| 35_H_12 | ConcentratedLiquidityPool.mint | Y | N/A | N | Y | N |
| 36_H_02 | Basket.auctionBurn | Y | N/A | N | N | N |
| 3_H_04 | HourlyBondSubscriptionLending.viewHourlyBondAmount | Y | N/A | N | N | N |
| 3_H_05 | CrossMarginAccounts.belowMaintenanceThreshold | Y | N/A | N | N | N |
| 42_H_01 | MochiVault.borrow | Y | N/A | N | Y | N |
| 45_H_01 | UToken.borrow | Y | N/A | N | Y | Y |
| 47_H_02 | WrappedIbbtcEth.transferFrom | Y | Y | N | N | N |
| 51_H_02 | Swap.rampTargetPrice | Y | N/A | N | N | N |
| 52_H_04 | TwapOracle.consult | Y | N/A | N | N | N |
| 52_H_23 | VaderPoolV2.mintSynth | Y | N/A | N | Y | N |
| 52_H_34 | TwapOracle.consult | Y | N/A | N | N | N |
| 56_H_02 | CDP.update | Y | N | N | N | N |
| 58_H_02 | LpIssuer._chargeFees | Y | N/A | N | Y | N |
| 59_H_04 | AuctionBurnReserveSkew.getPegDeltaFrequency | Y | N/A | N | N | N |
| 5_H_07 | Utils.calcAsymmetricShare | Y | Y | N | Y | Y |
| 5_H_08 | Utils.calcLiquidityUnits | Y | Y | N | Y | Y |
| 5_H_12 | Pools.getAddedAmount | Y | N/A | N | Y | N |
| 60_H_01 | Collateral.settleAccount | Y | Y | N | N | N |
| 62_H_03 | Stream.recoverTokens | Y | N/A | N | Y | N |
| 62_H_08 | Stream.updateStreamInternal | Y | N/A | N | N | N |
| 62_H_10 | Stream.recoverTokens | Y | N/A | N | N | N |
| 65_H_01 | Basket.handleFees | Y | N/A | N | Y | N |
| 70_H_04 | LiquidityBasedTWAP.syncVaderPrice | Y | N | N | Y | N |
| 70_H_05 | LiquidityBasedTWAP._calculateUSDVPrice | Y | N | N | Y | N |
| 70_H_10 | LiquidityBasedTWAP.syncVaderPrice | Y | N | N | Y | N |
| 77_H_01 | Exchange.calculateLiquidityTokenQtyForSingleAssetEntry | Y | N/A | N | N | Y |
| 78_H_02 | RebaseProxy.mint | Y | N/A | N | Y | N |
| 79_H_02 | LaunchEvent.createPair | Y | N/A | N | Y | Y |
| 83_H_01 | MasterChef.add | Y | N/A | N | Y | Y |

---

## 3. Analysis Time (flattened per-run observations)

| Metric | IntentChecker | ScType | GPTScan | NumScout |
|--------|---------------|--------|---------|----------|
| Mean | 3.8s | 18.3s | 445s | 597s |
| Median | 1.6s | 18.5s | 248s | 305s |
| Min | 0.3s | 3.0s | 1s | 0s |
| Max | 18.4s | 44.5s | 2226s | 1829s |
| Samples | 57 | 27 | 144 | 125 |

GPTScan is ~115x slower than IntentChecker on average; NumScout is slower still.
IntentChecker and ScType are both local analysis tools that complete in seconds.

---

## 4. GPTScan Detail (per annotated case)

GPTScan detects *price-manipulation*, *no-slippage-limit-check*, *first-deposit*, etc.
These are fundamentally **different bug types** from the numeric logic errors targeted
in this study. Even when GPTScan produces a finding on the target file (loose match),
it is identifying a different vulnerability.

| Case | Loose Match | Patterns on Target File | Time |
|------|-------------|------------------------|------|
| flyinointment_SwordCrowdsale | No match | - | 3s |
| BoostToken_ind | File match | price-manipulation | 71s |
| BoostToken_op | File match | price-manipulation | 72s |
| EthereumGod | File match | price-manipulation | 112s |
| HIT | No match | - | 9s |
| Nokon | No match | - | 24s |
| WANGMI | File match | no-slippage-limit-check | 39s |
| 101_H_01 | File match | price-manipulation; wrong-order-interest | 780s |
| 112_H_01 | File match | wrong-order-checkpoint | 1014s |
| 113_H_05 | No match | - | 243s |
| 16_H_04 | No match | - | 107s |
| 16_H_06 | No match | - | 90s |
| 192_H_01 | No match | - | 194s |
| 29_H_08 | File match | price-manipulation; unauthorized-transfer | 1456s |
| 29_H_11 | File match | price-manipulation | 1621s |
| 31_H_01 | File match | price-manipulation; wrong-order-interest | 273s |
| 35_H_08 | File match | price-manipulation | 1783s |
| 35_H_10 | File match | price-manipulation | 1789s |
| 35_H_11 | No match | - | 1730s |
| 35_H_12 | File match | price-manipulation | 1995s |
| 36_H_02 | No match | - | 42s |
| 3_H_04 | No match | - | 253s |
| 3_H_05 | No match | - | 242s |
| 42_H_01 | File match | approval-not-clear; front-running | 120s |
| 45_H_01 | File match | price-manipulation | 298s |
| 47_H_02 | No match | - | 13s |
| 51_H_02 | No match | - | 125s |
| 52_H_04 | No match | - | 268s |
| 52_H_23 | File match | first-deposit; no-slippage-limit-check | 273s |
| 52_H_34 | No match | - | 280s |
| 56_H_02 | No match | - | 543s |
| 58_H_02 | File match | price-manipulation | 345s |
| 59_H_04 | No match | - | 347s |
| 5_H_07 | File match | price-manipulation | 550s |
| 5_H_08 | File match | price-manipulation; wrong-order-interest | 543s |
| 5_H_12 | File match | no-slippage-limit-check; price-manipulation | 543s |
| 60_H_01 | No match | - | 21s |
| 62_H_03 | File match | price-manipulation | 138s |
| 62_H_08 | No match | - | 92s |
| 62_H_10 | No match | - | 129s |
| 65_H_01 | File match | first-deposit | 45s |
| 70_H_04 | File match | price-manipulation | 640s |
| 70_H_05 | File match | price-manipulation | 603s |
| 70_H_10 | File match | price-manipulation | 497s |
| 77_H_01 | No match | - | 175s |
| 78_H_02 | File match | price-manipulation | 580s |
| 79_H_02 | File match | price-manipulation | 86s |
| 83_H_01 | File match | price-manipulation | 145s |

---

## 5. ScType Detail (per annotated case)

ScType checks financial type consistency. It can only be applied to contracts where
type annotation files exist (9/48 cases overlap). Times reported are averages
over 3 runs (stdev in parentheses where available).

| Case | Result | Avg Time (stdev) |
|------|--------|-----------------|
| flyinointment_SwordCrowdsale | N/A (no type file) | - |
| BoostToken_ind | N/A (no type file) | - |
| BoostToken_op | N/A (no type file) | - |
| EthereumGod | N/A (no type file) | - |
| HIT | N/A (no type file) | - |
| Nokon | N/A (no type file) | - |
| WANGMI | N/A (no type file) | - |
| 101_H_01 | Not detected | 22.8s (1.19) |
| 112_H_01 | N/A (no type file) | - |
| 113_H_05 | N/A (no type file) | - |
| 16_H_04 | N/A (no type file) | - |
| 16_H_06 | N/A (no type file) | - |
| 192_H_01 | N/A (no type file) | - |
| 29_H_08 | N/A (no type file) | - |
| 29_H_11 | N/A (no type file) | - |
| 31_H_01 | N/A (no type file) | - |
| 35_H_08 | N/A (no type file) | - |
| 35_H_10 | N/A (no type file) | - |
| 35_H_11 | N/A (no type file) | - |
| 35_H_12 | N/A (no type file) | - |
| 36_H_02 | N/A (no type file) | - |
| 3_H_04 | N/A (no type file) | - |
| 3_H_05 | N/A (no type file) | - |
| 42_H_01 | N/A (no type file) | - |
| 45_H_01 | N/A (no type file) | - |
| 47_H_02 | Detected | 3.2s (0.24) |
| 51_H_02 | N/A (no type file) | - |
| 52_H_04 | N/A (no type file) | - |
| 52_H_23 | N/A (no type file) | - |
| 52_H_34 | N/A (no type file) | - |
| 56_H_02 | Not detected | 22.9s (2.51) |
| 58_H_02 | N/A (no type file) | - |
| 59_H_04 | N/A (no type file) | - |
| 5_H_07 | Detected | 8.6s (0.06) |
| 5_H_08 | Detected | 8.7s (0.09) |
| 5_H_12 | N/A (no type file) | - |
| 60_H_01 | Detected | 12.0s (1.96) |
| 62_H_03 | N/A (no type file) | - |
| 62_H_08 | N/A (no type file) | - |
| 62_H_10 | N/A (no type file) | - |
| 65_H_01 | N/A (no type file) | - |
| 70_H_04 | Not detected | 33.9s (8.41) |
| 70_H_05 | Not detected | 33.6s (11.26) |
| 70_H_10 | Not detected | 19.1s (1.32) |
| 77_H_01 | N/A (no type file) | - |
| 78_H_02 | N/A (no type file) | - |
| 79_H_02 | N/A (no type file) | - |
| 83_H_01 | N/A (no type file) | - |

---

## 6. Key Findings

### 6.1 Coverage Gap
GPTScan has **no detection rules** for numeric logic errors (erroneous accounting,
operator order issues, precision loss, etc.). Its rule set targets price manipulation,
slippage, and related DeFi-specific patterns. This means GPTScan **structurally cannot
detect** the class of bugs IntentChecker targets, resulting in 0% strict detection rate.

Even in the loose comparison, GPTScan's 27/48 file-level matches all correspond
to *different* vulnerability types (e.g., price-manipulation on the same file), not the
actual numeric logic error.

### 6.2 Complementarity with ScType
- **Detection overlap**: ScType detected **4/9** of the overlapping cases.
  IntentChecker detected all 9/9 of the same cases.
- **Different properties checked**: ScType verifies *financial type consistency*
  (e.g., mixing token types in arithmetic), while IntentChecker verifies
  *developer intent* (pre/post-conditions on numeric values).
- ScType requires type annotation files per contract; IntentChecker requires
  intent annotations (pre/post-conditions). Both need manual specification,
  but check **orthogonal properties**.
- **Non-overlapping cases**: 39 annotated cases cannot be evaluated by ScType
  (no type files), but are all detected by IntentChecker.
- **False negatives in ScType**: 5 cases where ScType has type files
  but fails to detect the bug (e.g., the bug is not a type inconsistency).

### 6.3 Speed Comparison
- IntentChecker (3.8s avg) and ScType (18.3s avg)
  are **local analysis tools** that complete in seconds.
- GPTScan (445s avg, ~115x slower) is significantly
  slower due to its multi-step LLM-based pipeline.
- IntentChecker's speed makes it suitable for CI/CD integration and interactive developer
  workflows.

### 6.4 Annotation Nature
| Aspect | IntentChecker | ScType | GPTScan |
|--------|---------------|--------|---------|
| Annotation needed | Developer intent (pre/post) | Financial types | None |
| Bug types detected | Numeric logic errors | Type inconsistency | Price manipulation, slippage |
| Analysis approach | Abstract interpretation + Z3 | Type inference | LLM + static analysis |
| Avg. time | 3.8s | 18.3s | 445s |
| Coverage | 48/48 (100%) | 4/9 (44%) | 0/48 (strict: 0%) |

---

## 7. Implications for Paper

1. **IntentChecker fills a detection gap**: No existing tool specifically targets
   numeric logic errors via developer intent verification. GPTScan's rule set does
   not cover this category at all.
2. **Complementary to ScType**: The two tools check different semantic properties
   and could be combined for broader coverage. IntentChecker catches all 5
   cases that ScType misses among the overlapping set.
3. **Speed advantage over LLM-based tools**: IntentChecker's symbolic approach
   provides fast (~115x faster than GPTScan), deterministic analysis
   suitable for CI/CD integration.
4. **Annotation trade-off**: While IntentChecker requires intent annotations,
   this is analogous to type annotations for ScType. The annotations serve as
   both specification and documentation of developer intent.
5. **Broader applicability**: IntentChecker works on all 48 cases regardless of
   contract structure, while ScType is limited to the 9 cases with available
   type annotation files.

---

## 8. Threats to Validity

1. **Internal validity -- annotation bias**: IntentChecker's 100% detection rate is
   by design: the 20 cases were annotated with intent specifications that, when
   violated, confirm the known bug. This reflects the tool's purpose (checking
   developer-specified properties) but does not measure the effort or correctness
   of writing annotations.
2. **Construct validity -- strict vs. loose**: The strict/loose distinction for GPTScan
   is important. GPTScan was not designed for numeric logic errors, so its 0% strict
   rate reflects a scope mismatch rather than a quality deficiency.
3. **External validity -- limited ScType overlap**: Only 9/48 cases could be
   evaluated with ScType due to the availability of type annotation files. Results
   may differ with a larger overlap set.
4. **Generalizability**: The 48 annotated cases are drawn from Web3Bugs and NumScout
   datasets. Results may not generalize to all Solidity codebases or vulnerability types.
5. **Single-run GPTScan**: GPTScan was executed once (run1). LLM-based tools may
   produce non-deterministic results across runs, though GPTScan's pipeline includes
   deterministic static analysis steps.

---

## 9. NumScout (Pending)

NumScout results will be added in a future update. The comparison table, heatmap, and
detection rate chart include placeholder columns for NumScout. Once NumScout data is
available, the script can be re-run to produce updated outputs.

---

*Generated by `rq3_comparison.py`*
