> **최종 숫자만 필요하면 [`rq2a_case_analyses.md`](rq2a_case_analyses.md)를 보세요.** 이 파일은 도출 과정(버그 수정 히스토리, A안/B안 대조, discrepancy 분류 등)을 그대로 담은 작업 로그이고, 그 파일은 최종 규칙(`rq2a_ruleset_current.md`) 기준 결과만 깔끔한 스키마로 모아둔 것 — 새 케이스 분석은 그쪽에 계속 추가합니다.

# Mechanical Dependency Analysis — Pilot Results

**상태: 5개 케이스 pilot, 버그 7개 수정 후 (3개는 이전 라운드, 4개는 이번 라운드).** `dep_structure_analysis_design.md`의 후속 문서입니다.
`dep_structure_pilot.py`로 생성 (재실행: `python evaluation/RQ2/dep_structure_pilot.py`).
아래 각 statement의 "원본 라인"은 `evaluation/RQ1/target_contracts_original/<case_id>.sol` 기준입니다.

## ⚠️ B안(dependency closure) 재도출 요약 — 최상단, 최신

opaque-operand 정지 규칙을 폐기한 B안(`rq2a_fresh_recount_methodology.md` §3)을 아래 케이스들에 적용한 결과입니다. 상세는 각 케이스 섹션 참고.

| 케이스 | relevant statements | unique variables | breadth | 비고 |
|---|---|---|---|---|
| `29_H_11` | 7 → **12** | 11 → **16** | 2 (불변) | 이미 반영됨 (사용자가 직접 손으로 도출) |
| `112_H_01` | 4 → **8** | 6 → **7** (OPEN QUESTION, 8일 수도) | 3 (불변) | reachability gate(L115-116) + require 2개(L106/107, condition이 closure와 겹침) 흡수 — 최신 숫자는 `rq2a_case_analyses.md` 참고 |
| `58_H_02` | 20(xlsx, 근거문서 없음) / 6(구 fresh 재도출) → **27** | 16(xlsx) / 7(구) → **~24-25** (OPEN QUESTION) | 1 (불변) | 가장 큰 변화 — 3개 reachability gate + 그 조건의 자체 의존성 체인(`vg`,`elapsed`,`strategyParams`,`performanceFee`,`thisNft`)까지 흡수 |
| `59_H_04` | 6 → **7** | 6 (불변) | 1 (불변) | `index=_getIndexOfObservation(i)` 호출문 자체가 새로 포함 (callee 내부는 여전히 atomic) |
| `3_H_04` | **5 (변화 없음)** | **9 (변화 없음)** | 2 (불변) | 중요: 이 케이스의 제외는 opaque-operand가 아니라 순수 함수-호출 atomicity였음 — B안과 무관 |
| `45_H_01` | **1 (변화 없음)** | **1 (변화 없음)** | 2 (불변) | 게이트/opaque-operand 자체가 없는 케이스, 재확인만 |
| `101_H_01` | **3 (변화 없음)** | **7 (변화 없음)** | — | 게이트/opaque-operand 자체가 없는 케이스, 재확인만 |

**OPEN QUESTION 2개** (아래 각 케이스 섹션에 상세, 방법론 문서 §3.5에 규칙이 명시적으로 없어서 판단 보류):
1. **Named constant를 mapping index로 쓸 때** (`112_H_01`의 `currentAddresses[_LP_GAUGE]`, `_LP_GAUGE`는 `bytes32 internal constant`) — identifier처럼 특정 인스턴스로 셀지, literal처럼 container만 셀지 §3.5가 명시 안 함.
2. **Loop index로 접근하는 배열/매핑을 어떻게 셀지** (`58_H_02`의 `tvls[i]`/`deltaTvls[i]`/`baseTvls[i]`/`hwms[i]`, `59_H_04`의 이미 해소된 `pegObservations[index]`와 달리 여기 `i`는 loop index라 §3.5의 "loop index 자체는 안 셈" 규칙과 "identifier index는 구체적 인스턴스로 셈" 규칙이 충돌) — container-level로 뭉뚱그렸는데 이게 맞는 해석인지 확정 필요.

**중요한 발견 하나**: `3_H_04`를 검토하다가, 이번 B안 변경이 실제로 영향을 주는 케이스와 안 주는 케이스를 가르는 기준이 명확해졌습니다 — relation이 **직접 참조하는 값의 정의문**(예: `29_H_11`의 `amount0`, `3_H_04`의 `cumulativeYield`)은 원래도 항상 셌고, 그 정의문이 함수 호출이면 callee 내부만 atomic하게 제외하는 건 A/B안 둘 다 동일합니다. B안이 실제로 바꾸는 건 **relation이 직접 참조하지 않는, 한 단계 더 뒤에 있는 값**(`29_H_11`의 `liquidity`/`_totalSupply`, `59_H_04`의 `index`, `58_H_02`의 reachability gate 체인)을 계속 추적하느냐입니다. `3_H_04`의 `cumulativeYield`는 relation이 직접 참조하는 값이라 애초에 opaque-operand 정지 규칙이 적용된 적이 없었고, 그래서 B안 채택으로도 숫자가 안 바뀝니다.

## 이전 라운드에서 고친 버그 3개

1. **함수 호출 이름이 unique_variables에 오염됨.** `_getAmountOut`, `_mintFee`, `balanceOf` 같은 피호출 함수 이름이 마치 값인 것처럼 카운트되고 있었음 — call expression의 `.function` 필드까지 재귀적으로 훑었기 때문. README §6 / design doc §2②에 따르면 호출된 함수 이름 자체는 "값"이 아니라 별도로 atomic하게 세야 하는 대상이라, `.function`은 안 훑고 `.arguments`만 훑도록 수정.
2. **`changed(...)` 형태의 clause가 seed를 하나도 못 잡음.** seed 추출 코드가 `{'kind':'direct','lhs':...,'rhs':...}` 구조만 가정하고 있었는데, `changed` clause의 실제 구조는 `{'kind':'changed','var':...,'expect_changed':...}`. clause dict의 특정 필드명을 하드코딩하지 않고 Expression 타입인 모든 필드를 범용적으로 훑도록 수정.
3. **가장 근본적인 버그: mapping/array 접근에서 def와 use가 서로 다른 키를 씀.** def 쪽(`stmt_def_use`)은 `balances[msg.sender] = ...`을 `"balances[msg.sender]"`라는 전체 키로 저장하는데, use/seed 쪽(`_walk_expr_identifiers`)은 index를 버리고 `"balances"`라는 container 이름만 키로 썼음. 둘이 절대 매칭이 안 되고, mapping/array에 대한 대입문은 전부 backward slice에서 안 잡히고 있었음 — `web3bugs_112_H_01`이 실제로 대입문이 2개나 있는데도 0으로 나온 게 이 버그 때문. 양쪽 다 동일한 "전체 indexed form" 키를 쓰도록 통일.

## 이번 라운드(option 2 작업 중)에서 추가로 발견/수정한 버그 4개

4. **원본 라인 매칭에서 read-only guard와 실제 대입문이 토큰이 같아서 혼동됨** (`112_H_01`: `require(balances[msg.sender] >= amount, ...)`(L107, 읽기)와 `balances[msg.sender] -= amount`(L112, 실제 대입)가 토큰 구성이 완전히 같음). `require(...)`/`if(...)` guard 줄에 감점을 주도록 `find_original_line` 수정.
5. **원본 라인 매칭에서 "연산자가 텍스트 어디에나 있으면" 방식이 오작동** (`29_H_11` member B의 `amount0 += ...`가 우연히 `+=`와 `amount0`을 둘 다 포함한 다른 줄(L175, 실은 `amount1 += ...(amount0, ...)`)로 잘못 매칭). `변수명+연산자`를 붙여서 앵커링(`amount0\s*\+=`)하도록 수정.
6. **가장 심각한 신규 버그: 같은 이름의 지역변수가 서로 다른(겹치지 않는) if 블록에 따로 선언된 경우, 스코프를 구분 못 하고 다 같은 변수로 취급.** `web3bugs_58_H_02`의 `_chargeFees`엔 `uint256 toMint = ...;`가 관리 수수료/프로토콜 수수료/성과 수수료용으로 **서로 다른 if 블록 3개 안에 각각 독립적으로 선언**되어 있는데(Solidity 블록 스코프상 완전히 다른 변수), `by_def`가 bare 이름만으로 매칭해서 target(성과 수수료 toMint)의 backward slice에 나머지 두 블록의 무관한 toMint/protocolFee/elapsed까지 끌려 들어왔음. `region_condition_map`으로 각 statement가 어느 if/for 조건에 종속되는지 계산해서, "target을 감싸는 조건 집합과 candidate를 감싸는 조건 집합이 서로 subset 관계일 때만"(형제 if 블록이면 거부, 같은 분기 안에 중첩된 for/if면 허용) 후보로 인정하도록 수정. **다만 `58_H_02` 자체는 아직 완전히 안 고쳐짐** — 아래 케이스 섹션 참고.
7. **method-call 형태(`x.foo(...)`)에서 receiver 객체까지 같이 제외됨.** 버그 1을 고치면서 `.function` 필드를 통째로 안 훑게 했는데, `_borrowedTokens.sub(...)`처럼 method-call일 땐 `.function`이 `_borrowedTokens.sub`라는 member expression이라, receiver(`_borrowedTokens`)까지 같이 빠짐. manual 컨벤션(`112_H_01`의 `lpGauge` 사례)은 "함수 이름은 제외하되 receiver는 값으로 센다"라서, `.function.base`(receiver)만 따로 훑도록 수정 — `web3bugs_101_H_01`이 이 버그로 `_borrowedTokens`의 정의문 자체를 놓치고 있었음.

**아직 안 고친 것**: README §6의 loop-index 제외 규칙(`arr[i]`에서 루프 변수 `i` 자체는 값으로 안 셈)은 아직 구현 안 함. index가 identifier/literal/member가 아닌 경우(예: `address(this)`) `_expr_text`가 `<expr>`로 표시하는 코스메틱 한계도 남아있음. **버그 6은 `58_H_02`의 특정 구조(함수의 마지막 statement인 trailing if, 그 안에 조기 return이 있는 중첩 for-loop)에서 `if_join` 노드가 실제로는 도달 불가능해서 target의 조건 집합 계산 자체가 빈 집합으로 나오는 경우까지는 못 잡음** — 아래 참고.

## 케이스별 상세 결과

### `web3bugs_58_H_02` — @During, line 85
**Target**: `[원본 L270]` `toMint = (baseSupply * minLpPriceFactor) / CommonLibrary.DENOMINATOR`

| 지표 | 기록된 manual (xlsx) | mechanical (버그 6 수정 후에도 잔존 오염 있음) | **fresh 재도출 (option 2)** |
|---|---|---|---|
| relevant statements | 20 | 9 (여전히 오염됨, 아래 참고) | **6** |
| unique variables | 16 | 13 (여전히 오염됨) | **7** |

**mechanical이 여전히 안 맞는 이유**: `_chargeFees` 함수는 성과 수수료 `if` 블록이 함수의 **마지막 statement**라, 그 if의 `if_join` 노드가 구조적으로 존재는 하지만 실제 control flow상 target에서 도달 불가능합니다(`has_path(target, if_join) == False`) — 그래서 target의 "이 statement가 어느 조건에 종속되는가" 계산 자체가 빈 집합으로 나오고, 버그 6에서 만든 스코프 필터가 무력화됩니다(빈 집합은 뭐든 subset이라 필터링이 안 됨). 좀 더 파봤지만 이 케이스 하나만을 위해 `region_condition_map`을 더 정교하게 고치는 건 지금 pilot 단계에서 투자 대비 효율이 낮다고 판단해 **미해결로 남겼습니다.**

**그래서 README §6 기준으로 직접 새로 판단했습니다** (option 2, 원본 소스 `evaluation/RQ1/target_contracts_original/web3bugs_58_H_02.sol` L195-273 전체를 읽고 재구성):

관계는 `toMint < baseSupply` 딱 이 두 값만 봅니다. `_chargeFees`엔 관리 수수료/프로토콜 수수료/성과 수수료를 처리하는 **완전히 독립적인, 겹치지 않는 세 개의 `if` 블록**이 순서대로 있고, target은 세 번째(성과 수수료) 블록 안에 있습니다.

**Relevant statements (6개, target 포함)**:
1. target 자체 (L270)
2. `baseSupply = supply;` (L206) — 초기값
3. `if (isWithdraw) {` (L207) — baseSupply를 재정의할지 결정하는 control-gating statement (이건 `112_H_01`의 `require`류 순수 reachability gate와 다릅니다 — 이 if는 baseSupply가 **어느 값이 되는지 자체를 결정**하므로 `29_H_11`의 `if(tokenOut==token1)` 패턴과 같은 부류로 판단했습니다)
4. `baseSupply = 0;` (L208) — 재정의
5. `if (supply > deltaSupply) {` (L209) — 중첩된 control-gating statement, 마찬가지 이유로 포함
6. `baseSupply = supply - deltaSupply;` (L210) — 재정의

`minLpPriceFactor`(target 문의 피연산자)를 계산하는 for-loop는 **의도적으로 제외**했습니다 — `29_H_11`의 `_totalSupply`/`liquidity` 처리 선례와 동일한 논리로, `toMint < baseSupply`라는 관계 자체의 타당성은 minLpPriceFactor가 구체적으로 어떻게 계산됐는지와 무관합니다(Step 1 기준: "이 값의 구체적 계산 방식이 바뀌어도 관계의 타당성엔 영향 없음" → 제외, 단 값으로는 카운트).

**Unique relevant program values (7개)**: `toMint`, `baseSupply`, `minLpPriceFactor`, `CommonLibrary.DENOMINATOR`, `supply`, `isWithdraw`, `deltaSupply`.

**놀라운 부분**: mechanical 결과에서 형제 if 블록 오염분(`elapsed`, `lastFeeCharge`, `CommonLibrary.YEAR`, `protocolFee`, `strategyParams.managementFee`, `block.timestamp` — 6개)을 손으로 제외하면, 남는 것이 정확히 `{CommonLibrary.DENOMINATOR, baseSupply, deltaSupply, isWithdraw, minLpPriceFactor, supply, toMint}` = **7개, 제가 방금 독립적으로 재도출한 것과 정확히 일치**합니다. relevant statements도 마찬가지로, mechanical이 놓친 두 `if` 조건(현재 스크립트는 조건을 `included_stmt`가 아니라 별도 `control_dependent_statements`로 세서 최종 집계에 안 넣고 있음 — 스키마상 분리 문제이지 못 찾은 게 아님) 2개를 더하면 3(baseSupply 대입문) + 2(if 조건) + 1(target) = **6, 이것도 정확히 일치**합니다.

**결론**: `mechanical_over_approximation`(형제 if 블록 오염, 버그 6으로 부분 수정, 58_H_02 자체는 미해결)과 스키마상 관행(condition을 별도 필드로 셈) 문제를 빼면, **기록된 manual 숫자(20/16)는 실제로는 근거가 부족해 보입니다.** `29_H_11`/`112_H_01`과 달리 이 케이스는 post-revision 분석 문서(`phase_reviews`)가 없어서, 20/16이 어떻게 나왔는지 추적할 방법이 없습니다. 세 개의 `toMint`/각 블록의 값들을 다 합쳐서 세는 실수(정확히 제 mechanical 슬라이서가 초기에 저질렀던 것과 같은 종류의 스코프 혼동)였을 가능성이 꽤 높아 보입니다 — 이건 세션 초반에 이미 의심했던 `web3bugs_35_H_12`의 unique_values=16 overcount 의심과 같은 패턴입니다. **확정은 아니지만, xlsx의 이 두 숫자(20/16)는 재검토가 필요해 보입니다.**

**⚠️ 위 문단은 A안(opaque-operand 정지, `minLpPriceFactor`/`baseTvls` 추적 안 함) 기준이며 이제 사실 관계가 다릅니다.** `evaluation/RQ2/extracted/web3bugs_58_H_02.json`을 다시 확인해보니, 이 케이스는 **이미 한 차례 더 정교한 재도출을 거쳐서 `minLpPriceFactor`/`baseTvls`의 전체 체인을 추적한 20/16 기록**이 있었습니다 (extraction_note에 baseSupply 체인 + baseTvls 루프 + hwms 스냅샷 + minLpPriceFactor 루프를 명시적으로 나열, "transitively tracing minLpPriceFactor and baseTvls as operands... per the operand-tracing precedent already established for web3bugs_42_H_01"). 즉 20/16은 **근거 없는 숫자가 아니라, 이미 opaque-operand 규칙을 minLpPriceFactor에는 적용하지 않은 상태에서 나온 숫자**였습니다 — 위 "6/7 fresh 재도출"과 "mechanical_over_approximation 의심" 결론은 이 사실을 놓치고 있었던 것으로 보입니다. 다만 이 20/16조차 **3개의 reachability gate(`elapsed<...`, `baseSupply==0`, `performanceFee>0`)는 여전히 제외**하고 있었습니다(extraction_note: "Excluded three pure reachability gates as not redefining any relation-relevant value"). 아래는 B안(reachability gate까지 전부 흡수)으로 처음부터 다시 원본 소스(`web3bugs_58_H_02.sol` L197-274)를 직접 훑어서 도출한 결과입니다 — 20이라는 숫자를 출발점으로 삼지 않고 독립적으로 재구성했습니다.

#### ⚠️ B안(dependency closure) 재도출 — 최신

Target: L270 `toMint = (baseSupply * minLpPriceFactor) / CommonLibrary.DENOMINATOR;` (`performanceFee>0` 블록 안). Relation: `@During toMint < baseSupply`.

| 지표 | 기록된 xlsx (근거문서 없음) | A안 fresh 재도출(6/7, minLpPriceFactor 미추적) | **B안(신, full closure)** |
|---|---|---|---|
| relevant statements | 20 | 6 | **27** |
| unique variables | 16 | 7 | **~24-25** (OPEN QUESTION, 아래) |
| context breadth | 1 | 1 | **1** (변화 없음) |

**전체 relevant statements 27개** (원본 라인 기준, `baseSupply`/`baseTvls`/`minLpPriceFactor` 체인은 기존 20-count와 동일하되 아래 7개가 새로 추가):

| # | 라인 | 내용 | 상태 |
|---|---|---|---|
| 1 | 205 | `vg = ILpIssuerGovernance(address(_vaultGovernance));` | **신규** — L207 게이트의 call-receiver |
| 2 | 206 | `elapsed = block.timestamp - lastFeeCharge;` | **신규** — L207 게이트 조건의 피연산자 |
| 3 | 207 | `if (elapsed < vg.delayedProtocolParams().managementFeeChargeDelay) { return; }` | **신규** — reachability gate, closure에 흡수 |
| 4 | 211 | `baseSupply = supply;` | 기존 |
| 5 | 212 | `if (isWithdraw) {` | 기존 |
| 6 | 213 | `baseSupply = 0;` | 기존 |
| 7 | 214 | `if (supply > deltaSupply) {` | 기존 |
| 8 | 215 | `baseSupply = supply - deltaSupply;` | 기존 |
| 9 | 219 | `if (baseSupply == 0) { ...; return; }` (조건만, 분기 본문은 target에 도달 못 하는 경로라 제외) | **신규** — reachability gate |
| 10 | 226 | `baseTvls = new uint256[](tvls.length);` | 기존 |
| 11 | 227 | `for (uint256 i = 0; i < baseTvls.length; i++) {` (baseTvls 채우는 루프) | 기존 |
| 12 | 228 | `if (isWithdraw) {` (루프 내부) | 기존 |
| 13 | 229 | `baseTvls[i] = tvls[i] - deltaTvls[i];` | 기존 |
| 14 | 231 | `baseTvls[i] = tvls[i];` | 기존 |
| 15 | 235 | `strategyParams = vg.delayedStrategyParams(thisNft);` | **신규** — L251 게이트 조건(`performanceFee`)의 소스 |
| 16 | 249 | `performanceFee = strategyParams.performanceFee;` | **신규** — L251 게이트 조건 |
| 17 | 250 | `hwms = _lpPriceHighWaterMarks;` | 기존 |
| 18 | 251 | `if (performanceFee > 0) {` | **신규** — reachability gate |
| 19 | 252 | `minLpPriceFactor = type(uint256).max;` | 기존 |
| 20 | 253 | `for (uint256 i = 0; i < baseTvls.length; i++) {` (minLpPriceFactor 루프) | 기존 |
| 21 | 254 | `hwm = hwms[i];` | 기존 |
| 22 | 255 | `lpPrice = (baseTvls[i] * CommonLibrary.PRICE_DENOMINATOR) / baseSupply;` | 기존 |
| 23 | 256 | `if (lpPrice > hwm) {` (else의 `return`은 target 도달 실패 경로라 제외) | 기존 |
| 24 | 257 | `delta = (lpPrice * CommonLibrary.DENOMINATOR) / hwm;` | 기존 |
| 25 | 258 | `if (delta < minLpPriceFactor) {` | 기존 |
| 26 | 259 | `minLpPriceFactor = delta;` | 기존 |
| 27 | 270 | target 자체 | 기존 |

관리 수수료(L236-241)/프로토콜 수수료(L242-248) 블록은 여전히 **형제 if로 target과 무관** — 제외 유지 (기존 20-count와 동일 판단).

**Unique variables**: 기존 16개(`toMint`, `baseSupply`, `minLpPriceFactor`, `CommonLibrary.DENOMINATOR`, `CommonLibrary.PRICE_DENOMINATOR`, `supply`, `isWithdraw`, `deltaSupply`, `tvls`, `deltaTvls`, `baseTvls`, `hwms`, `hwm`, `lpPrice`, `delta`, 나머지 breakdown "state:1, local:13, global:2" 참고)에 다음 9개가 새로 추가됩니다: `vg`(local), `elapsed`(local), `_vaultGovernance`(state), `block.timestamp`(global), `lastFeeCharge`(state), `vg.delayedProtocolParams().managementFeeChargeDelay`(호출-체인 값), `strategyParams`(local), `performanceFee`(local), `thisNft`(parameter) → **16+9 = 25**.

**OPEN QUESTION**: `tvls[i]`/`deltaTvls[i]`/`baseTvls[i]`/`hwms[i]`처럼 인덱스가 **loop 변수**인 배열 접근을 방법론 문서 §3.5가 명시적으로 다루지 않습니다. §3.5는 "index가 identifier면 구체적 인스턴스로 셈, literal이면 container만 셈"이라고만 되어 있고 "index가 loop 변수(그 자체는 안 셈)인 경우"는 없습니다. 여기서는 loop 변수가 unique variable로 안 세지는 규칙과 일관되게 **container 이름만 셈**(`tvls`, `deltaTvls`, `baseTvls`, `hwms` — 4개, 위 25에 이미 포함)으로 처리했는데, 만약 "그래도 identifier index니까 구체적 인스턴스로 세야 한다"는 해석을 택하면 이 4개가 아니라 원칙적으로 무한(반복마다 다른 인스턴스)에 가까워져서 말이 안 되므로, container-only 해석이 사실상 유일하게 말이 되는 선택지로 보이지만 — 방법론 문서에 명시적으로 규칙을 추가해야 합니다(§3.5에 "index가 loop 변수인 경우 container만 셈" 한 줄 추가 제안).

**결론**: 기존에 의심했던 "xlsx 20/16이 overcount"라는 판단은 **철회**합니다 — extraction_note를 다시 보니 20은 이미 minLpPriceFactor/baseTvls를 제대로 추적한 숫자였고, 단지 reachability gate 3개(+그 체인)를 제외했을 뿐입니다. B안 적용 결과(27)가 20보다 오히려 더 크며, xlsx의 20은 "reachability gate 제외" 버전 기준으로는 정확했던 것으로 보입니다.

### `web3bugs_112_H_01` — @During, line 24 (multi-member: clause 2개)
**Target**: `[원본 L117]` `ILpGauge(lpGauge).userCheckpoint(msg.sender)`

| 지표 | manual (finding 전체) | mechanical (clause당) |
|---|---|---|
| relevant statements | 4 | **2** (clause 1) / **2** (clause 2) |
| unique variables | 6 | **5** (clause 1, `lpGauge` 이제 포함) / **5** (clause 2) |

버그 7 수정으로 `lpGauge`(call-receiver)가 이제 정상적으로 잡혀서 4→5로 개선됐습니다. manual의 6과는 아직 1 차이인데, 원인은 아직 안 봤습니다(우선순위가 낮다고 판단 — 이미 finding-level 집계 단위 차이까지 감안하면 사실상 거의 일치하는 케이스라서).

- Clause 1 (`balances[msg.sender]`이 `changed`인지 체크): `[원본 L112]` `balances[msg.sender] -= amount`
- Clause 2 (`balances[account]`이 `changed`인지 체크): `[원본 L113]` `balances[account] += amount`

버그 수정 전엔 이 케이스가 아예 0을 냈던 걸 감안하면 크게 개선됐고, **아래 "Discrepancy 분류" 섹션에서 실제로 대조해보니 이 케이스는 사실상 완전히 맞아떨어집니다** — manual의 4는 finding 전체(두 clause 합산) 기준, mechanical의 2+2는 clause별 개별 기준이라 집계 단위만 다를 뿐입니다.

#### ⚠️ B안(dependency closure) 재도출 — 최신

`phase_reviews/35_web3bugs_112_H_01/analysis.md`가 명시적으로 "L115-116(`lpGauge` 조회+guard)는 순수 reachability gate라서 제외, `require(...)`-gate 패턴과 동일 취급"이라고 적어놨습니다(Review Notes 섹션에서 5→4로 정정한 근거이기도 함). B안은 이 gate를 closure에 흡수합니다.

| 지표 | A안(구, gate 제외) | **B안(신, full closure)** |
|---|---|---|
| relevant statements | 4 | **6** |
| unique variables | 6 | **7** (OPEN QUESTION, 아래) |
| context breadth | 3 | **3** (변화 없음) |

새로 포함된 statement (원본 라인):
| 라인 | 내용 | 포함 이유 |
|---|---|---|
| L115 | `address lpGauge = currentAddresses[_LP_GAUGE];` | `lpGauge`의 정의문 (이미 unique value로는 셌지만 statement로는 제외돼 있었음) |
| L116 | `if (lpGauge != address(0)) {` | target(L117/118) 도달의 control dependency, reachability-gate가 closure에 자동 흡수 |

**OPEN QUESTION**: `currentAddresses[_LP_GAUGE]`의 index `_LP_GAUGE`는 `bytes32 internal constant _LP_GAUGE = "lpGauge";`로 선언된 **named constant**입니다. 방법론 문서 §3.5는 index가 "identifier/variable"인지 "literal"인지만 구분하는데, named constant는 문법적으로는 identifier지만 의미상 literal에 가깝습니다(값이 고정되어 런타임에 안 변함). 두 해석의 결과가 다릅니다:
- **Literal 취급(권장)**: container만 셈 → `currentAddresses` 1개 추가 → unique variables **7**
- **Identifier 취급**: 구체적 인스턴스 + index 값 둘 다 셈 → `currentAddresses[_LP_GAUGE]`와 `_LP_GAUGE` 2개 추가 → unique variables **8**

**Breadth가 그대로 3인 이유**: `ILpGauge.userCheckpoint`가 이미 Step1=Yes(cross-contract accrual formula가 load-bearing)로 Level 3를 만들고 있었고, 이건 gate 처리 방식과 무관하게 원래부터 그랬습니다 — 즉 `29_H_11`과 달리 이 케이스는 reachability-gate 뒤집기가 breadth에 실제로 영향을 주는 사례는 **아니었습니다**(이전 세션에서 가능성으로 언급했던 것과 달리, 이미 다른 이유로 Level 3가 확정돼 있어서 gate 처리 방식 변경이 breadth를 더 못 올림).

### `web3bugs_45_H_01` — @Post, line 236
**Target**: 없음 — `@Post`는 함수 종료 지점(entry/exit)에 붙는 관측이라 특정 statement 노드 자체가 없습니다 (design doc §7에서 이미 예상했던 부분).

| 지표 | manual | mechanical |
|---|---|---|
| relevant statements | 1 | **1** ✅ 정확히 일치 |
| unique variables | 1 | **1** ✅ 정확히 일치 |

가장 단순한 케이스지만, 파이프라인 전체(CFG 재사용 → 문장별 def/use 추출 → fixpoint backward slice)가 처음부터 끝까지 정상 작동한다는 걸 보여주는 케이스입니다.

**B안 재확인**: `borrow()` 함수에서 `borrowIndex`를 건드리는 유일한 statement(`require(accrueInterest(), ...)`, L413)가 함수 최상위에 무조건적으로 있고 어떤 if/for에도 안 감싸여 있어서, 추적할 control dependency 자체가 없습니다. opaque-operand 정지 규칙도 애초에 적용된 적이 없는 케이스(accrueInterest 자체가 additional function으로 이미 atomic 처리)라 **B안 적용해도 1/1/breadth 2 그대로**입니다.

### `web3bugs_29_H_11` — @During, line 161 & 168 (multi-annotation set, clause 2개)
**Target 1**: `[원본 L175]` `amount1 += _getAmountOut(amount0, _reserve0 - amount0, _reserve1 - amount1)`
**Target 2**: `[원본 L183]` `amount0 += _getAmountOut(amount1, _reserve1 - amount1, _reserve0 - amount0)`

| 지표 | manual | mechanical (두 clause 동일) |
|---|---|---|
| relevant statements | 7 | **8** |
| unique variables | 11 | **13** |

두 clause 다 같은 7개 statement를 찾았습니다 (target이 서로 다른데도 의존하는 앞부분 코드는 동일):
| 원본 라인 | 내용 |
|---|---|
| L158 | `(_reserve0, _reserve1) = getReserves()` (튜플 대입이라 텍스트 재구성이 `?`로 나옴 — 아래 한계 참고) |
| L159 | `(balance0, balance1) = ...` (마찬가지) |
| L160 | `_totalSupply = totalSupply` |
| L161 | `liquidity = balanceOf[address(this)]` |
| L164 | `_totalSupply += _mintFee(_reserve0, _reserve1, _totalSupply)` |
| L167 | `amount0 = (liquidity * balance0) / _totalSupply` |
| L168 | `amount1 = (liquidity * balance1) / _totalSupply` |

manual(7)보다 mechanical(8)이 약간 많습니다 — 아래 "Discrepancy 분류" 섹션에서 원인(opaque-operand 정지 규칙 vs mechanical의 완전 추적)을 분석했었습니다. **이 분석은 A안(opaque-operand 정지 규칙) 기준이며, 아래 B안 재도출로 대체됩니다.**

#### ⚠️ B안(dependency closure) 재도출 — 최신, 위 7/11(manual)을 대체

opaque-operand 정지 규칙을 폐기하고(§"왜 제외됐지" 논의 결론), intent가 참조하는 값에서 출발해 자연 종료점까지 전부 backward closure를 따라간 결과입니다(방법론: `rq2a_fresh_recount_methodology.md` §3).

| 지표 | A안(구, opaque-operand 정지) | **B안(신, full closure)** |
|---|---|---|
| relevant statements | 7 | **12** |
| unique variables | 11 | **16** |
| context breadth | 2 | **2** (변화 없음 — 아래 설명) |

새로 포함된 5개 statement (원본 라인 기준):
| 라인 | 내용 | 포함 이유 |
|---|---|---|
| L158 | `(_reserve0, _reserve1, _blockTimestampLast) = _getReserves()` | `_mintFee` 인자로 쓰여 `_totalSupply` 값에 기여 |
| L160 | `_totalSupply = totalSupply` | `amount0`/`amount1`의 RHS를 끝까지 추적한 결과 |
| L161 | `liquidity = balanceOf[address(this)]` | 동일 |
| L163-165 | `unchecked { _totalSupply += _mintFee(_reserve0, _reserve1, _totalSupply); }` | `_totalSupply` 재정의 (호출 자체는 포함, `_mintFee` 본문은 atomic이라 안 들어감) |
| L182 | `require(tokenOut == token0, "INVALID_OUTPUT_TOKEN")` | member B target(L183) 도달의 control dependency (reachability-gate가 closure에 자동 흡수) |

새로 포함된 unique variables: `liquidity`, `_totalSupply`(local), `totalSupply`(state), `balanceOf[address(this)]`(state), `_reserve0`, `_reserve1` — 총 11→16.

**Breadth가 그대로 2인 이유가 중요합니다**: L163-165(`_mintFee` 호출문)가 이제 relevant statement로는 들어오지만, breadth의 Step 1/2 판정은 별도 축이라 "relation이 `_mintFee`의 구체적 fee 계산식에 의존하는가"는 여전히 No — additional function으로는 안 셈(`_getAmountOut` 하나만 유지). **같은 호출문이 한 지표에서는 세지고 다른 지표에서는 안 세지는 첫 실제 사례**이고, relevant-statements(§3)와 breadth(§1)가 완전히 분리된 축이라는 걸 실제 케이스로 확인해줍니다.

즉 위 "Discrepancy 분류"의 `mechanical_over_approximation` 4개(L158/160/161/163-165)는 **더 이상 discrepancy가 아니라 manual 쪽 규칙이 바뀌어서 mechanical과 사실상 일치하는 방향으로 수렴**합니다(mechanical은 L172/L157/L182 같은 control-dependency를 그동안 못 잡고 있었던 게 진짜 남는 차이 — 이건 mechanical 슬라이서의 실제 한계).

### `web3bugs_101_H_01` — @During, line 45
**Target**: `[원본 L680]` `_principalWithdrawable = _totalLiquidityWithdrawable.mul(balanceOf(_lender, _id)).div(_borrowedTokens)`

| 지표 | 기록된 manual (xlsx) | mechanical (버그 7 수정 후) |
|---|---|---|
| relevant statements | 3 | **3** ✅ 정확히 일치 |
| unique variables | 7 | **7** ✅ 정확히 일치 (`{POOLED_CREDIT_LINE, _borrowedTokens, _id, _lender, _principalWithdrawable, _totalLiquidityWithdrawable, pooledCLConstants[_id].borrowLimit}`) |

버그 7(method-call receiver 누락) 수정 전엔 2/4였는데, 수정 후 완전히 일치합니다. 이 케이스도 post-revision breakdown 문서(`phase_reviews`)는 없지만, 함수 자체가 4줄짜리로 아주 단순해서 README §6를 직접 적용해 fresh하게 재도출해봤고(원본 L677-682 전체), 독립적으로 3/7이 나와서 **기록된 manual 숫자(3/7)가 정확하다는 게 이중으로 확인됐습니다** — mechanical과도 맞고, 손으로 다시 계산해도 맞습니다.

**B안 재확인**: 4줄짜리 함수라 control dependency(if/for)가 아예 없고, opaque-operand 정지가 적용된 지점도 없습니다(`_totalLiquidityWithdrawable`이 `POOLED_CREDIT_LINE.getPrincipal(_id))`를 호출하지만 이건 target 자체의 직접 피연산자라 애초에 정의문이 이미 카운트돼 있었음). **B안 적용해도 3/7 그대로**입니다.

### `web3bugs_59_H_04` — @Post (신규 추가, 3개 opaque-operand 전례 케이스 중 하나)
**Target**: 없음(@Post) — `return total * 10000 / auctionAverageLookback;` (원본 확인 필요, 아래는 `phase_reviews`의 자체 라인 번호 기준)

근거: `First Revision/phase_reviews/10_web3bugs_59_H_04/analysis.md`. 기존(A안) relevant statements=6, unique variables=6(state:3, local:3), breadth=1.

| 지표 | A안(구) | **B안(신)** |
|---|---|---|
| relevant statements | 6 | **7** |
| unique variables | 6 | **6** (변화 없음) |
| context breadth | 1 | **1** (변화 없음) |

**중요한 구분**: analysis.md는 `_getIndexOfObservation`(호출된 함수)을 "Step 1 = No"로 완전히 제외한다고 적었는데, 잘 보면 제외된 게 **콜리 내부만이 아니라 호출문 자체**(`index = _getIndexOfObservation(i);`)입니다 — 이건 `29_H_11`의 `liquidity`/`_totalSupply`와 정확히 같은 패턴(relation이 직접 참조하는 `total`의 RHS에 나오는, 한 단계 더 뒤에 있는 값 `index`의 정의문을 아예 안 셈)입니다. relation은 `total`/`count`/`initialIndex`만 직접 참조하고, `total`의 정의문(`total = total + pegObservations[index]`)은 원래도 카운트돼 있었지만, 그 RHS에 나오는 `index`의 정의문(`index = _getIndexOfObservation(i)`)은 A안에서 stop됐습니다. B안에서는 이 호출문 자체를 추가합니다(콜리 `_getIndexOfObservation`의 내부는 여전히 atomic이라 안 들어감 — 이건 함수 호출 경계 규칙이라 A/B 상관없이 동일).

새로 포함: `index = _getIndexOfObservation(i);` (loop body, target 함수 자체 라인 번호는 `phase_reviews`가 L127로 인용). Unique variables는 안 늘어남 — `index`는 이미 unique value로 세고 있었고, loop 변수 `i`는 여전히 제외.

### `web3bugs_3_H_04` — @Post (신규 추가, 3개 opaque-operand 전례 케이스 중 하나)
**Target**: 없음(@Post) — `viewHourlyBondAmount`의 반환값

근거: `First Revision/phase_reviews/14_web3bugs_3_H_04/analysis.md`. 기존 relevant statements=5, unique variables=9, breadth=2.

**결론: B안 적용해도 변화 없음(5/9/breadth 2 그대로).**

**이유가 중요합니다**: analysis.md는 `viewCumulativeYieldFP`/`calcCumulativeYieldFP`(콜리, 내부에 for-loop 있음)를 Step 1=No로 제외한다고 적었는데, 이건 `59_H_04`/`29_H_11`과 **다른 패턴**입니다 — `cumulativeYield`는 relation(`returnExpression == (bond.amount*cumulativeYield)/yieldQuotientFP`)이 **직접 참조**하는 값이고, `cumulativeYield`를 정의하는 호출문 자체(`cumulativeYield = viewCumulativeYieldFP(...)`, L88-92)는 **이미 relevant statement로 카운트되어 있었습니다**(목록 항목 #3). 제외된 건 오직 그 콜리(`viewCumulativeYieldFP`/`calcCumulativeYieldFP`)의 **내부 for-loop**뿐이고, 이건 순수 함수-호출 atomicity(§3.2/3.6, A안·B안 공통 규칙)이지 opaque-operand 정지 규칙이 아닙니다. 즉 이 케이스는 애초에 "한 단계 더 뒤로 거슬러 올라가는 걸 멈춘" 사례가 아니라 "함수 호출 경계에서 멈춘" 사례였고, 함수 호출 경계는 B안에서도 그대로 유지되는 규칙이라 바뀔 게 없습니다.

이건 이번 배치 작업에서 나온 유용한 일반 원칙입니다 — **"relation이 직접 참조하는 값의 정의문이 함수 호출이라 콜리 내부를 안 본다"는 항상 유지되는 규칙**이고, **"relation이 직접 참조하지 않는, 한 단계 더 뒤의 로컬 값을 추적할지 말지"만 A안↔B안의 실제 차이점**이라는 걸 이 두 케이스(`3_H_04` vs `59_H_04`)의 대비가 명확히 보여줍니다.

## 아직 남은 한계 (알고 있는 것)

- **튜플 대입 텍스트 재구성이 안 됨** (`29_H_11`의 `_reserve0 = ?`, `balance0 = ?`) — `(a, b) = f()`처럼 여러 변수를 한 번에 받는 문장은 pretty-printer가 아직 `init_expr`을 못 읽음. 다만 이건 표시 문제일 뿐이고, def로 잡히는 변수 이름(`_reserve0`, `balance0`) 자체는 정확히 카운트되고 있습니다 (unique_variables 리스트에 제대로 들어감).
- **원본 라인 매칭이 텍스트 기반 best-effort**라, 함수 범위 안에서 같은 변수명이 여러 줄에 나오면 가장 토큰이 많이 겹치는 줄을 고르는 휴리스틱을 씁니다. 지금까지 나온 라인들은 눈으로 봤을 때 다 맞아 보이지만, 100% 보장은 아닙니다.
- **`balanceOf[<expr>]`처럼 index가 `<expr>`로만 표시되는 경우**: 이건 index가 identifier/literal/member 형태가 아닐 때(예: `address(this)`) 나오는 라벨링 한계입니다. def/use 매칭 자체는 (양쪽 다 똑같이 `<expr>`을 쓰기 때문에) 정확하지만, 사람이 읽을 땐 실제 index가 뭔지 안 보입니다.

## 이번 pilot에서 아직 안 한 것

- Set 단위 비교를 스크립트에 정식 필드로 자동화하는 것(design doc §5의 `manual_only_ids`/`mechanical_only_ids`) — `29_H_11`/`112_H_01`은 아래 "Discrepancy 분류" 섹션에서 손으로 대조 완료했지만, 48개로 가면 자동화가 필요합니다. `58_H_02`/`101_H_01`은 대조할 manual 쪽 문서 자체가 없어서 여전히 못 함.
- `dependency_depth` (design doc §9.5에 따라 보류)
- Alias-sensitivity 판정(design doc §4) — `112_H_01`의 `balances[msg.sender]`/`balances[account]`가 정확히 이 체크가 필요한 사례지만, "reaching-definition 후보인가" 판정 로직 자체는 아직 구현 안 하고 그냥 서로 다른 키로 취급 중입니다.
- 통계, 상관관계, 논문에 쓸 서술 — design doc §10에 따라 48개 전체 돌리고 discrepancy 분류부터 하기 전까진 범위 밖입니다.

## Discrepancy 분류 (다음 단계 수행 결과)

**중요한 전제부터**: `annotation_plans.md`는 리비전 이전 자료라 RQ2-A specification-requirement 세부 breakdown이 없습니다 (사용자 지적). 대신 `First Revision/phase_reviews/<N>_<case_id>/analysis.md`가 리비전 이후 방법론(README §6)으로 작성된 최신 자료인데, **`29_H_11`과 `112_H_01`은 이 폴더가 존재하지만, `58_H_02`와 `101_H_01`은 존재하지 않습니다** — 즉 이 두 케이스는 xlsx의 숫자(20/16, 3/7)만 있고 "정확히 어떤 statement/value를 셌는지" 설명하는 문서 자체가 없습니다. 아래는 문서가 있는 2개 케이스만 실제로 대조한 결과이고, 나머지 2개는 문서 부재를 그대로 보고합니다.

### 이 과정에서 원본 라인 매칭 버그 2개 추가로 발견/수정
대조 작업 중 `_describe_node`의 원본 라인 추정 로직 자체의 버그를 2개 더 찾았습니다 (계산된 숫자에는 영향 없음, 표시되는 라인 번호만 틀렸었음):
- **`112_H_01`**: `balances[msg.sender] -= amount`(L112, 실제 대입문)가 `require(balances[msg.sender] >= amount, ...)`(L107, 읽기 전용 guard)로 잘못 매칭됨 — 두 줄이 토큰 구성이 완전히 같아서(`balances`,`msg`,`sender`,`amount`) 단순 토큰-overlap으론 구분이 안 됐음. `require(...)`/`if(...)` guard 줄에 감점을 주도록 수정.
- **`29_H_11`**: member B의 target(`amount0 += ...`, 실제 L183)이 L175(`amount1 += ...(amount0, ...)`)로 잘못 매칭됨 — L175도 우연히 `+=`와 `amount0`(인자로)를 둘 다 포함해서 "연산자가 텍스트에 있으면 가산점" 방식이 오작동. `변수명+연산자`를 붙여서 앵커링하도록(`amount0\s*\+=`) 수정.

두 버그 다 고쳤고, 지금 `.md`의 원본 라인 번호는 수정 후 기준입니다.

### `web3bugs_29_H_11` — 대조 결과 (근거: `phase_reviews/21_web3bugs_29_H_11/analysis.md` L176-209)

Manual의 7개 relevant statements: L157(`abi.decode`로 tokenOut 정의), L159(`balance0/balance1`), L167(`amount0`), L168(`amount1`), L172/L180(`if(tokenOut==token1)` 분기), L175(member A target), L183(member B target) — **이건 finding 전체(두 member 합산) 기준 7개**입니다.

Mechanical(clause당 8, target 포함)이 찾은 것과 대조:

| Mechanical이 찾음 | Manual에 있음? | 분류 |
|---|---|---|
| L159 `balance0/balance1` | ✅ (#2) | 일치 |
| L167 `amount0` | ✅ (#3) | 일치 |
| L168 `amount1` | ✅ (#4) | 일치 |
| L175 / L183 (target) | ✅ (#6/#7) | 일치 |
| L158 `_reserve0/_reserve1 = getReserves()` | ❌ | **`mechanical_over_approximation`** |
| L160 `_totalSupply = totalSupply` | ❌ (manual: "unique value로만 셈, statement로는 제외") | **`mechanical_over_approximation`** |
| L161 `liquidity = balanceOf[...]` | ❌ (동일) | **`mechanical_over_approximation`** |
| L164 `_totalSupply += _mintFee(...)` | ❌ (동일) | **`mechanical_over_approximation`** |
| — | L157 `tokenOut` 정의 | **mechanical엔 없음** — `independent_semantic_constraint` 성격 |
| — | L172/180 `if` 분기 | **mechanical엔 없음** — `independent_semantic_constraint` 성격 |

**원인이 명확합니다**: manual은 `_reserve0`/`liquidity`/`_totalSupply`를 "이미 확정된 값"으로 취급하고 그 정의문까지는 안 따라갑니다 — analysis.md에 명시적으로 "Step 1의 판단 기준(이 값의 구체적 보장이 바뀌면 relation이 바뀌는가)이 No"라고 적혀있음(둘 다 opaque operand로 취급). 반면 제 mechanical slicer는 `_mintFee(_reserve0, _reserve1, _totalSupply)` 호출문의 **인자**까지는 훑기 때문에(함수 이름만 제외하고 인자는 정당하게 use로 침), `_totalSupply`가 seed에 들어가고 → 그걸 정의하는 L164가 딸려 들어오고 → L164의 인자인 `_reserve0`/`_reserve1`이 또 seed가 되고 → 그걸 정의하는 L158까지 줄줄이 딸려옵니다. **이건 버그가 아니라 design doc §1이 처음부터 예상한 정확히 그 현상**입니다 — manual은 "이 값이 왜 맞는지 정당화하는 데 필요한 semantic 판단"으로 어디서 멈출지 정하고, mechanical은 "문법적으로 도달 가능한 모든 데이터 의존성"을 끝까지 따라갑니다.

반대로 L157(`tokenOut` 정의)/if-분기는 manual에만 있는 이유도 명확합니다 — 이건 **relation 자체의 값 계산에는 전혀 안 쓰이고**, "이 relation이 어느 호출에 적용되는가"(어느 branch가 선택되는가)를 규정하는 역할이라, target value 자체의 backward slice에는 안 걸립니다. manual은 finding 전체(두 member를 구분해서 적용하는 기준)를 설명해야 하니 셌고, mechanical은 각 clause를 독립적으로 그 clause가 붙은 노드에서 바로 출발하니 애초에 "어느 branch인가"를 물을 필요가 없습니다. `independent_semantic_constraint`로 분류하는 게 맞아 보입니다.

### `web3bugs_112_H_01` — 대조 결과 (근거: `phase_reviews/35_web3bugs_112_H_01/analysis.md` L191-251)

Manual의 4개 relevant statements: L112(`balances[msg.sender] -= amount`), L113(`balances[account] += amount`), L117(member A target), L118(member B target) — **이것도 finding 전체(두 member 합산) 기준 4개**입니다. `lpGauge` 조회+guard(L115-116)는 순수 reachability gate라서 명시적으로 제외됐습니다(require(...) 패턴과 동일 취급).

Mechanical(clause당 2, target 포함)이 찾은 것:
- Clause 1: L112(✅ 일치) + target L117(✅ 일치)
- Clause 2: L113(✅ 일치) + target 텍스트는 `userCheckpoint(account)`가 맞지만 **라인 번호 표시가 L117로 나옴(L118이어야 함)**

**후자는 제 스크립트의 한계이지 discrepancy 분류 대상이 아닙니다**: 두 `@During` clause가 실제 IntentChecker CFG에서 **같은 노드(L117에 해당하는 노드)에 둘 다 붙어있습니다** — `target_node.intents`를 순회했을 때 두 clause가 물리적으로 같은 CFG 노드에서 나왔다는 뜻입니다. `target_node.statements[0]`이 두 clause에 대해 동일하니 제 `_describe_node`도 당연히 같은 텍스트/라인을 냅니다. 이게 IntentChecker가 실제로 이 두 clause를 어디에 attach했는지에 대한 사실이라, 라인 매칭 휴리스틱을 더 손봐서 될 문제가 아니고, **IntentChecker의 multi-member `@During` attach 방식 자체를 좀 더 봐야 확실해집니다** — 지금은 미해결로 남겨둡니다.

**이 케이스는 mechanical이 manual보다 적게 찾은 게 아니라(2 vs 2, clause별로 놓고 보면), finding-level 합산(4) vs clause-level 개별(2+2)의 집계 단위 차이일 뿐**이라 실질적인 discrepancy가 거의 없습니다. `mechanical_over_approximation`도 `independent_semantic_constraint`도 해당 없음 — 오히려 이번에 대조한 4개 케이스 중 가장 깨끗하게 맞아떨어진 케이스입니다.

### `web3bugs_101_H_01` — option 2 수행 결과: 기록된 manual 숫자 검증됨 ✅

`First Revision/phase_reviews/`에 대응 문서가 없어서 README §6를 직접 적용해 fresh하게 재도출했습니다(위 케이스 섹션 참고). 결과는 3 relevant statements / 7 unique values로, **기록된 xlsx 숫자(3/7)와 정확히 일치** — 문서는 없지만 숫자 자체는 검증됐습니다. 게다가 버그 7 수정 후 mechanical도 독립적으로 같은 3/7에 도달해서, 세 가지 경로(기록된 값 / 손 재도출 / mechanical)가 다 일치합니다.

### `web3bugs_58_H_02` — option 2 수행 결과: 기록된 manual 숫자에 의문 제기 ⚠️

같은 방식으로 fresh 재도출한 결과는 **6 relevant statements / 7 unique values**로, 기록된 xlsx 숫자(20/16)와 **크게 다릅니다.** mechanical도 (형제 if-블록 오염분을 손으로 빼고 나면) 정확히 같은 6/7에 도달합니다 — 위 케이스 섹션 참고. 원 자료(post-revision 분석 문서)가 없어서 20/16이 어떻게 나왔는지 추적은 불가능하지만, 세 개의 독립적인 `if` 블록(관리/프로토콜/성과 수수료)에 각각 자기 statement/value가 있고 그걸 다 합치면 대략 이 정도 규모가 나올 수 있다는 정황(제 mechanical 슬라이서가 초기에 정확히 이 실수를 저질렀음)이 있어서, **20/16이 세 블록을 합산한 overcount일 가능성을 의심할 근거가 있습니다.** 확정은 아닙니다 — xlsx를 고칠지는 사용자 판단이 필요합니다.

## 48개 확장 전 남은 것

- ~~`58_H_02`의 xlsx 숫자(20/16) 처리 방향 결정~~ — **해결됨.** 위 B안 재도출 섹션에서 밝혀진 대로 xlsx의 20/16은 근거 없는 overcount가 아니라 "opaque-operand는 이미 안 씀, reachability gate만 제외"한 상태의 정확한 숫자였습니다. B안(gate까지 흡수)을 적용하면 27로 더 늘어납니다.
- **새로 확정 필요**: `112_H_01`(currentAddresses[_LP_GAUGE], named constant index)과 `58_H_02`(loop-index로 접근하는 배열)의 mapping/array index OPEN QUESTION 2건 — `rq2a_fresh_recount_methodology.md` §3.5에 규칙 보강 필요.
- Set 단위 비교를 스크립트에 정식 필드로 반영(design doc §5의 `manual_only_ids`/`mechanical_only_ids`) — 지금까진 손으로 대조했지만 48개로 가면 자동화 필요
- `dependency_depth` (design doc §9.5에 따라 보류 유지)
- Alias-sensitivity 판정(design doc §4) — `112_H_01`의 `balances[msg.sender]`/`balances[account]`가 정확히 이 체크가 필요한 사례
- `58_H_02`류의 "같은 이름, 다른 스코프" 문제가 다른 43개 케이스에도 있을 수 있음 — 버그 6의 스코프 필터가 일반적인 경우는 고치지만, `58_H_02`처럼 함수의 마지막 statement인 trailing if-block 같은 edge case는 여전히 위험
- `dep_structure_pilot.py`의 opaque-operand 예외를 제거하고 B안 기준으로 다시 돌려서 이번 손 재도출 결과(특히 `29_H_11`=12/16, `58_H_02`=27)와 대조하는 작업은 아직 안 함 (방법론 문서 §7 step 3)
- 통계, 상관관계, 논문 서술 — 48개 전체 결과 나오기 전까진 범위 밖
