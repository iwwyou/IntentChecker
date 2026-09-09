# Annotation Heuristic Evidence Table (raw data, not analysis)

Per-case evidence for all 48 RQ1-expressible findings, gathered for re-deriving
`main.tex` §sec:disc:guidelines (Intent Annotation Guidelines). This file is a
plain evidence table only — no grouping/heuristic derivation, no discussion
prose. Sources: `evaluation/RQ1/rq1_results.csv` (form tag for the 20 baseline
cases, columns `during_BeforeAfter/during_RelationalCmp/during_FunctionArg/
during_Implication/during_Feasible/post_EntryExit/post_RelationalCmp/
post_ReturnExprCmp/post_VarChanged`), `First Revision/phase_reviews/<N>_<case_id>/
analysis.md`'s R1-5 section (form tag + reasoning for the 28 phase_reviews cases),
case JSON `@During`/`@Post` lines (intent text), `evaluation/RQ1/dataset.csv`'s
`description` column (one-line bug), and `evaluation/RQ2/rq2a_case_analyses.md`
(for the 7 cases with a completed RQ2-A entry there).

## ⚠️ Discrepancy vs. `main.tex` Table~\ref{tab:rq1-annotation-form} (flagging, not fixing)

`main.tex` L1550-1572 currently reports **Return-value relation = 0 During / 3
Post (total 3)**. Tallying this evidence table gives **7 Post** cases whose
selected relation is explicitly the `returnExpression`/`(C_ret)` grammar form
per their own R1-5 section or literal `returnExpression == ...` annotation
text: `web3bugs_5_H_12`, `web3bugs_77_H_01` (both already counted in the
published 3), plus `web3bugs_3_H_04`, `web3bugs_3_H_05`, `web3bugs_52_H_34`,
`web3bugs_59_H_04`, `web3bugs_70_H_05` (not reflected in the published table).
Correspondingly my tally has only **9 Post** cases as plain "Equality/bound"
(`RelationalCmp`) where the published table has 16, and the published
**Entry/Exit total of 8** matches exactly (I independently get 8: 3 baseline +
5 phase_reviews, see below) — so the Entry/Exit row looks solid, but the
Return-value/Equality-bound split looks stale, most plausibly because the
published table predates some of the later-added/revised phase_reviews cases
(`web3bugs_35_H_10`/`web3bugs_36_H_02` were added very recently per repo state)
or was drafted before `returnExpression`-form cases like `3_H_04`/`59_H_04`
were finalized under the current grammar. **I did not change any classification
to force-match the published totals** — every row below is tagged from its own
primary source (R1-5 doc or rq1_results.csv column), not backed into an
aggregate. Recommend regenerating `tab:rq1-annotation-form` from this table
before using it for guideline-derivation, or reconciling the two by hand.

My full tally (48 cases, corrected after finding `web3bugs_83_H_01` had been
dropped from an earlier draft of this table): Equality/bound 13D+12P=25,
Entry/Exit 0D+8P=8, Return-value 0D+7P=7, Call-argument 3D+0P=3, State-change
1D+1P=2, Before/After 1D+0P=1, Conditional-implication 1D+0P=1,
Feasibility/reachability 1D+0P=1. Total 20D+28P=48 (case count matches; only
the Equality-bound/Return-value split differs from the published table, and by
more than initially stated — 12 not 9 Post Equality/bound cases, since
`83_H_01` adds one more).

One more flagged uncertainty: `web3bugs_42_H_01`'s case JSON (`evaluation/RQ1/
cases/web3bugs_42_H_01/web3bugs_42_H_01.json:460`) literally contains
`// @During debts >= increasingDebt + 800`, but that case's phase_reviews
analysis.md (`05_web3bugs_42_H_01/analysis.md`) R1-5/R1-6 describes a
different, more refined relation: `@Post debts == debts(Entry) +
increasingDebt`. I used the phase_reviews version below (Post, RelationalCmp,
snapshot-arithmetic Yes) as the authoritative/final one since it's the later,
more deliberated analysis, but flagging that the case JSON on disk may not
have been updated to match — worth confirming which one the actual build uses
before citing this case's During/Post status.

---

## Columns

`case_id | during/post | form_tag | intent_text | snapshot_qualified_arithmetic | one_line_bug`

`snapshot_qualified_arithmetic` = Yes only when an Entry/Exit/Before/After
reference is composed *inside* a larger arithmetic expression (e.g.
`x(Entry) + y`, `a(Entry) - a(Exit)`), not when two bare snapshots (or a
snapshot and nothing else) are directly compared with a single relational
operator (e.g. `x(Entry) < x(Exit)` → No).

---

## Equality / inequality / bound (22 total: 13 During, 9 Post)

| case_id | D/P | intent_text | snapshot arith | one-line bug |
|---|---|---|---|---|
| numscout_Nokon | During | `amountToBuy * ethRateFix >= msg.value * 250000` | No | msg.value/ethRateFix*calculateRate() division-first causes precision loss |
| web3bugs_5_H_07 | During | `returnExpression == u*A*(2*U*U - 2*U*u + u*u) / (U*U*U)` | No | Wrong calcAsymmetricShare calculation |
| web3bugs_5_H_08 | During | `_units == P * (t*B + T*b) / ((T*B)*2)` | No | Wrong liquidity units calculation |
| web3bugs_58_H_02 | During | `toMint < baseSupply` | No | LpIssuer._chargeFees: performance-fee mint check |
| web3bugs_60_H_01 | During | `self.shortfall == 150` | No | Wrong shortfall calculation |
| web3bugs_101_H_01 | During | `_principalWithdrawable <= _totalLiquidityWithdrawable` | No | (RQ2-A entry available) |
| web3bugs_16_H_04 | During | `newQuote <= position.quote - quoteChange` | No | Logic error in fee subtraction |
| web3bugs_35_H_11 | During | `ticks[nextTickToCross].feeGrowthOutside1 == feeGrowthGlobal - ticks[nextTickToCross].feeGrowthOutside1(Before)` | **Yes** | ConcentratedLiquidityPool: incorrect feeGrowthGlobal accounting when crossing ticks |
| web3bugs_29_H_11 (member A) | During | `amount1 == amount1(Before) + (amount0*MAX_FEE_MINUS_SWAP_FEE*(balance1-amount1(Before))) / ((balance0-amount0)*MAX_FEE + amount0*MAX_FEE_MINUS_SWAP_FEE)` | **Yes** | (RQ2-A entry available) |
| web3bugs_31_H_01 | During | `currentLockRatio == balanceInLock` | No | veCVXStrategy.manualRebalance has wrong logic |
| web3bugs_79_H_02 | During | `tokenAllocated == wavaxReserve * 1e18 / floorPrice` | No | Wrong token allocation computation for token decimals != 18 if floor price not reached |
| numscout_EthereumGod | During | `toMarketing == (contractTokenBalance*_marketingFee + (_marketingFee+_liquidityFee) - 1) / (_marketingFee+_liquidityFee)` (+ 2nd instantiation `newBalance==...`) | No | Multiple chained div/mul operations in fee splitting accumulate precision loss |
| web3bugs_113_H_05 | During | `params.ltvBPS <= accepted.ltvBPS` | No | Mistake while checking LTV to lender accepted LTV |
| web3bugs_47_H_02 | Post | `_allowances[sender][msg.sender] == 900` | No | Approved spender can spend too many tokens |
| web3bugs_62_H_08 | Post | `tokensNotYetStreamed[msg.sender].lastUpdate == 1000` | No | ts.tokens sometimes calculated incorrectly |
| web3bugs_78_H_02 | Post | `_balances[to] <= amount` | No | wrong minting amount |
| web3bugs_16_H_06 | Post | `result == (gasPrice*(10**9)*ethPrice*(10**12)) / (10**18)` | No | Wrong price scale for GasOracle (named local `result`, not bare return → RelationalCmp not C_ret) |
| web3bugs_29_H_08 (2 members) | Post | `_reserve0 == reserve0`, `_reserve1 == reserve1` | No | HybridPool's reserve is converted to "amount" twice (named returns, not bare return) |
| web3bugs_52_H_04 | Post | `result == (sumUSD * (10**18)) / sumNative` | No | TwapOracle doesn't calculate VADER:USDV exchange rate correctly (named return `result`) |
| web3bugs_70_H_04 | Post | `totalLiquidityWeight[0] == totalLiquidityWeight[0](Entry)` (+ 2nd `pastLiquidityWeights[0]==...`) | No (bare pairing, R1-5 explicitly says *not* a dedicated Entry-Exit form) | Vader TWAP averages wrong |
| web3bugs_65_H_01 | Post | `lastFee == block.timestamp` | No | Wrong fee calculation after totalSupply was 0 (R1-5: "Entry/Exit-adjacent" but explicitly not a literal Entry-Exit pairing) |
| web3bugs_192_H_01 | Post | `totalLocked[_asset] == totalLocked[_asset](Entry) + _amount` | **Yes** | Lock.sol extendLock does not update totalLocked causing accounting error |
| web3bugs_42_H_01 | Post | `debts == debts(Entry) + increasingDebt` (phase_reviews version; case JSON on disk shows `@During debts >= increasingDebt + 800` — see discrepancy note above) | **Yes** | Vault fails to track debt correctly that leads to bad debt |
| web3bugs_36_H_02 | Post | `ibRatio(Entry) * _totalSupply(Entry) == ibRatio * _totalSupply` | **Yes** | Basket.sol auctionBurn failed auction freezes funds due to missing ibRatio update |
| web3bugs_83_H_01 | Post | `poolInfo[1].accConcurPerShare(Exit) == poolInfo[1].accConcurPerShare(Entry) + 20000000000000` | **Yes** | (was missing from the accrual — accrual formula omitted); R1-5 explicitly notes the *old* grammar could only express this case as a weaker Entry-Exit inequality (`P_ee`), and the revised snapshot-qualified-arithmetic grammar is what let it be upgraded to an exact equality mixing an `(Entry)` term with a literal — a directly citable "newly enabled" example |

## Entry/Exit relation (8 total: 0 During, 8 Post)

| case_id | D/P | intent_text | snapshot arith | one-line bug |
|---|---|---|---|---|
| flyinointment_SwordCrowdsale | Post | `weiRaised(Entry) > weiRaised(Exit)` | No | weiRaised -= amount missing causes Ether to be permanently locked |
| web3bugs_45_H_01 | Post | `borrowIndex(Entry) < borrowIndex(Exit)` | No | (RQ2-A entry available) |
| web3bugs_56_H_02 | Post | `_self.totalCredit(Entry) <= _self.totalCredit(Exit)` | No | CDP.sol update overwrites user's credit on every positive increment |
| web3bugs_35_H_08 (2 members, 2 functions) | Post | `liquidity == liquidity(Entry) - amount` | **Yes** | Wrong inequality when adding/removing liquidity in current price range |
| web3bugs_35_H_10 (2 members) | Post | `reserve0(Entry) - reserve0(Exit) == amount0`, `reserve1(Entry) - reserve1(Exit) == amount1` | **Yes** | ConcentratedLiquidityPool.burn() Wrong implementation |
| web3bugs_35_H_12 (2 members, 2 functions) | Post | `secondsPerLiquidity == secondsPerLiquidity(Entry) + ((block.timestamp - lastObservation(Entry)) << 128) / liquidity(Entry)` | **Yes** | ConcentratedLiquidityPool: secondsPerLiquidity should be modified whenever pool liquidity changes |
| web3bugs_62_H_03 | Post | `rewardTokenAmount == rewardTokenAmount(Entry) - rewardAmt` | **Yes** | Reward token not correctly recovered |
| web3bugs_62_H_10 | Post | `(depositTokenAmount - redeemedDepositTokens) == (depositTokenAmount(Entry) - redeemedDepositTokens(Entry)) - amount` | **Yes** | recoverTokens doesn't work when isSale is true |

## Return-value relation (my tally: 7 total, 0 During, 7 Post — see discrepancy note, published table says 3)

| case_id | D/P | intent_text | snapshot arith | one-line bug |
|---|---|---|---|---|
| web3bugs_5_H_12 | Post | `returnExpression == _balance - mapToken_tokenAmount[_token]` | No | getAddedAmount can return wrong results |
| web3bugs_77_H_01 | Post | `returnExpression >= 363` | No | In the case of Single Asset Entry |
| web3bugs_3_H_04 | Post | `returnExpression == (bond.amount * cumulativeYield) / yieldQuotientFP` | No | (RQ2-A entry available) |
| web3bugs_3_H_05 | Post | `returnExpression == 0` | No | Wrong liquidation logic |
| web3bugs_52_H_34 | Post | `returnExpression == 450000000000000000000000` | No | Incorrect Accrual Of sumNative and sumUSD In Producing Consultation Results (scenario-derived literal constant, Alternative-6 rescue) |
| web3bugs_59_H_04 | Post | `returnExpression == total * 10000 / (count - initialIndex)` | No | (RQ2-A entry available) |
| web3bugs_70_H_05 | Post | `returnExpression == (totalUSD * (10**10) * (10**18)) / totalUSDV` | No | Oracle returns an improperly scaled USDV/VADER price |

## Call-argument relation (3 total: 3 During, 0 Post)

| case_id | D/P | intent_text | snapshot arith | one-line bug |
|---|---|---|---|---|
| numscout_BoostToken_operator | During | `transfer.arg[0] >= amount*5/12` (+ 2nd `>= amount*2/9`) | No | amount.div(12).mul(5) and amount.div(9).mul(2) division-first causes precision loss |
| numscout_BoostToken_indivisible | During | `transfer.arg[0] > 0` | No | amount.div(4), amount.div(12), amount.div(9) produce zero for small amounts |
| web3bugs_52_H_23 | During | `_update.arg[2] == reserveForeign - amountSynth` | No | Synth tokens can get over-minted |

## State-change property (2 total: 1 During, 1 Post)

| case_id | D/P | intent_text | snapshot arith | one-line bug |
|---|---|---|---|---|
| web3bugs_112_H_01 (2 members) | During | `changed(balances[msg.sender], false)`, `changed(balances[account], false)` | No | (RQ2-A entry available) |
| web3bugs_70_H_10 | Post | `changed(previousPrices[0], true)` | No | previousPrices is never updated upon syncing token price |

## Before/After relation (1 total: 1 During, 0 Post)

| case_id | D/P | intent_text | snapshot arith | one-line bug |
|---|---|---|---|---|
| numscout_WANGMI | During | `tokensForLiquidity(Before) < tokensForLiquidity(After)` | No | fees.mul(sellLiquidityFee).div(sellTotalFees) precision loss causes tokensForLiquidity to not increase |

## Conditional (implication) relation (1 total: 1 During, 0 Post)

| case_id | D/P | intent_text | snapshot arith | one-line bug |
|---|---|---|---|---|
| numscout_HIT | During | `toGive => msg.value` | No | Exchange rounding allows receiving tokens without sufficient payment |

## Feasibility / reachability relation (1 total: 1 During, 0 Post)

| case_id | D/P | intent_text | snapshot arith | one-line bug |
|---|---|---|---|---|
| web3bugs_51_H_02 | During | `require feasible` | No | Can not update target price |
