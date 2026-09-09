# RQ2-A Case Analyses — Final Ruleset Results

**이 파일은 `rq2a_ruleset_current.md`의 최종 규칙(B안: opaque-operand 정지 없는 full dependency closure, require/revert 포함)으로 분석이 끝난 케이스만 모아둔 곳입니다.** 새 케이스를 분석할 때마다 이 파일에 섹션을 추가해주세요 — 포맷은 `rq2a_ruleset_current.md` §5(케이스별 기록 포맷)를 따릅니다. JSON/원본 소스 다시 안 봐도 되도록 각 케이스에 intent 원문, 함수 전체 소스 컨텍스트, relevant statement 전체 목록(라인+텍스트+이유), unique variables 전체 목록, breadth 근거를 다 적어둡니다.

- 규칙 자체: [`rq2a_ruleset_current.md`](rq2a_ruleset_current.md) (agent에게 작업 시킬 땐 이 파일만 주면 됨)
- 왜 이 규칙에 도달했는지의 논의/번복 과정: [`rq2a_fresh_recount_methodology.md`](rq2a_fresh_recount_methodology.md)
- 더 상세한 도출 과정/mechanical 대조: [`dep_structure_pilot_results.md`](dep_structure_pilot_results.md)

## 진행 현황

| # | case_id | during/post | relevant statements | unique variables | breadth | 상태 |
|---|---|---|---|---|---|---|
| 1 | web3bugs_29_H_11 | During (2 members) | 12 | 16 | 2 | 완료 (사용자 직접 확인) |
| 2 | web3bugs_112_H_01 | During (2 members) | **8** | 7 | 3 | 완료 |
| 3 | web3bugs_58_H_02 | During | 27 | ~24–25 | 1 | 완료 |
| 4 | web3bugs_59_H_04 | Post | 7 | 6 | 1 | 완료 |
| 5 | web3bugs_3_H_04 | Post | 5 | 9 | 2 | 완료 |
| 6 | web3bugs_45_H_01 | Post | 1 | 1 | 2 | 완료 |
| 7 | web3bugs_101_H_01 | During | 3 | 7 | 1 | 완료 |
| 8 | web3bugs_113_H_05 | During | 2 | 4 | 1 | 완료 |
| 9 | web3bugs_16_H_04 | During | 6 | 10 | 2 | 완료 |
| 10 | web3bugs_16_H_06 | Post | 4 | 5 | 3 | 완료 |
| 11 | web3bugs_192_H_01 | Post | **2** (원본 3, category (c) 복원으로 1→2) | 4 | 2 | 완료 |
| 12 | web3bugs_29_H_08 | Post (2 members) | 3 | **6** (원본 4) | 2 | 완료 |
| 13 | web3bugs_31_H_01 | During | **5** (원본 2) | **9** (원본 2) | 1 | 완료 |
| 14 | web3bugs_35_H_08 | Post (단일 함수, burn()만) | **5** (원본 1, mint 오분류 정정) | **9** (원본 8) | 1 | 완료 (정정됨) |
| 15 | web3bugs_35_H_11 | During | 3 | 6 | 3 | 완료 (사용자 질의로 재검증) |
| 16 | web3bugs_35_H_12 | Post (단일 함수, burn()만) | **6** (원본 1, mint 오분류 정정 + category (c) 복원 + cascade 확정) | **12** (원본 8) | 2 | 완료 |
| 17 | web3bugs_3_H_05 | Post | 3 | 4 | 1 | 완료 |
| 18 | web3bugs_42_H_01 | During (JSON 기준, phase_reviews 원본은 @Post — 불일치 있음) | 15 | 13 | 2 | 완료 |
| 19 | web3bugs_52_H_04 | Post | 14 | 13 | 3 | 완료 |
| 20 | web3bugs_52_H_23 | During (call-argument) | 3 | 5 | 2 | 완료 |
| 21 | web3bugs_52_H_34 | Post | 14 | 13 | 3 (원본 1, 정정) | 완료 |
| 22 | web3bugs_62_H_03 | Post | 6 (원본 3) | 8 (원본 7) | 1 | 완료 |
| 23 | web3bugs_62_H_10 | Post | 2 | 5 | 2 | 완료 |
| 24 | web3bugs_65_H_01 | Post | 3 (원본 1) | 3 | 1 | 완료 |
| 25 | web3bugs_70_H_04 | Post (2 members) | 14 (원본 11) | 13 (원본 10) | 1 | 완료 |
| 26 | web3bugs_70_H_05 | Post | 10 | 11 (원본 10) | 2 | 완료 |
| 27 | web3bugs_79_H_02 | During | 4 (원본 3) | 5 (원본 4) | 1 | 완료 |
| 28 | web3bugs_5_H_08 | During | 5 | 9 | 1 | 완료 |
| 29 | web3bugs_5_H_12 | Post | 4 | 9 | 1 | 완료 |
| 30 | web3bugs_47_H_02 | Post | 2 | 5 | 1 | 완료 |
| 31 | web3bugs_51_H_02 | During (require feasibility) | 5 | 7 | 2 | 완료 |
| 32 | web3bugs_56_H_02 | Post | 4 | 6 | 1 | 완료 |
| 33 | web3bugs_60_H_01 | During | 4 | 5 | 1 | 완료 |
| 34 | web3bugs_62_H_08 | Post | 8 | 9 | 1 | 완료 |
| 35 | web3bugs_70_H_10 | Post | 0 | 1 | 0 | 완료 |
| 36 | web3bugs_77_H_01 | Post | 2 | 8 | 2 | 완료 |
| 37 | web3bugs_78_H_02 | Post | 5 | 10 | 2 | 완료 |
| 38 | web3bugs_5_H_07 | During | 7 | 9 | 1 | 완료 |
| 39 | web3bugs_83_H_01 | Post | 1 | 3 | 2 | 완료 (참고: 리터럴 mapping index 해석 2가지, 수치엔 무영향) |
| 40 | numscout_EthereumGod | During (2 members) | 7 | 11 | 1 | 완료 |
| 41 | web3bugs_35_H_10 | Post (2 members) | 9 | 15 | 1 | 완료 |
| 42 | web3bugs_36_H_02 | Post | 2 | 4 | 2 | 완료 (참고: call-arg 파생 변수의 require-overlap cascade는 잠정 제외 유지) |
| 43 | numscout_WANGMI | During | 19 | 22 | 1 | 완료 |
| 44 | numscout_Nokon | During | 1 | 3 | 2 | 완료 |
| 45 | flyinointment_SwordCrowdsale | Post | 2 | 4 | 1 | 완료 |
| 46 | numscout_BoostToken_operator | During (2 members) | 2 | 3 | 0 | 완료 |
| 47 | numscout_BoostToken_indivisible | During (4 members) | 4 | 5 | 0 | 완료 |
| 48 | numscout_HIT | During (implication) | 8 | 6 | 1 | 완료 |

**진행: 48/48 — 전체 완료.** (이전 배치로 38/48까지 진행된 상태에서, 이번 배치가 나머지 10건 `web3bugs_83_H_01`/`numscout_EthereumGod`/`web3bugs_35_H_10`/`web3bugs_36_H_02`/`numscout_WANGMI`/`numscout_Nokon`/`flyinointment_SwordCrowdsale`/`numscout_BoostToken_operator`/`numscout_BoostToken_indivisible`/`numscout_HIT`를 추가해 48/48 완료.)

**이번 10건(39-48)에서 새로 발견된 사항**:
- **OPEN QUESTION (신규, 미해결) — `web3bugs_83_H_01`**: `poolInfo[1].accConcurPerShare`처럼 **리터럴 인덱스**(`1`)가 intent 텍스트에 직접 등장하는 경우, §1의 mapping/index 규칙("intent 텍스트에 그 index가 **구체적 변수**로 직접 등장" — 예시가 전부 `_asset`/`msg.sender`류 식별자)이 명시적으로 다루지 않는 케이스다. 구체적 인스턴스로 셀지(리터럴도 "spec 작성자가 의도적으로 지목한 슬롯"으로 취급) 컨테이너만 셀지(리터럴은 애초에 "변수"가 아니므로 규칙의 첫 branch 대상이 아님) 두 해석이 갈리는데, 이 케이스는 우연히 두 해석의 최종 수치(unique variable 1개)가 같아 실무적 영향은 없다. 해당 케이스 항목에 상세 기록.
- **OPEN QUESTION (신규, 미해결) — `web3bugs_36_H_02`**: relation 텍스트에 없는 `msg.sender`가 오직 "이미 closure에 포함된 statement의 콜 인자"(`_burn(msg.sender, amount)`)로만 closure에 편입된 경우, `onlyAuction` modifier의 access-control require(`require(msg.sender == address(auction))`)가 require-overlap 기준(§1)을 문자 그대로 적용하면 포함 대상이 될 수 있는지가 불명확하다 — `112_H_01`의 require 재포함 선례는 `msg.sender`가 relation 텍스트에 직접 나온(seed) 경우라 다르다. 이번 배치는 기존 access-control 게이트 배제 관례(`62_H_10`/`65_H_01`)를 우선시해 제외로 잠정 처리(unique_variables=4). 해당 케이스 항목에 상세 기록.
- **atomic call이 tracked state var를 갱신하는 패턴이 함수 내부에서 재귀적으로 중첩될 수 있음** (`numscout_WANGMI`의 `swapBack()`): 기존 선례(`45_H_01`의 `accrueInterest()`, `42_H_01`의 `accrueDebt(_id)`, `36_H_02`의 `handleFees()`/`_burn()`)는 전부 단일 홉이었지만, `WANGMI`의 target statement(L428)는 그보다 앞서 **조건부로 실행되는** `swapBack()`(같은 tracked state var `tokensForLiquidity`를 내부에서 갱신)에 "Before" 값이 의존한다 — closure algorithm이 "until fixpoint"이므로 다단계 체인도 동일하게 적용되며, require 6개 전부가 결과적으로 closure와 겹치는 극단적 사례로 이어짐(relevant statements 19, unique variables 22).
- **@During 관계에서 target statement보다 코드상 뒤에 있는 문장은 overlap 여부와 무관하게 시간적으로 제외** (`numscout_Nokon`의 L53/L54, `numscout_HIT`의 L71/L75/L79): `@During`은 target statement 실행 시점의 상태를 검사하므로, 그 뒤에 오는 require/statement는 closure 변수와 겹치더라도 애초에 target 시점에는 실행되지 않아 무관하다.
- **known-constant rescue가 During 케이스에도 동일 적용** (`numscout_Nokon`의 리터럴 `250000`): `52_H_04`/`52_H_34`(Post)에서 확립된 규칙이 During에도 그대로 적용됨 — `calculateRate()`의 tier 로직이 상수 도출 타당성에 관여해 breadth step1=yes.
- **`transfer.arg[0]` 관계는 target statement 하나로 완결되면 breadth=0** (`numscout_BoostToken_operator`/`numscout_BoostToken_indivisible`, `numscout_EthereumGod`의 member A): 참조 값이 전부 target statement 자체(파라미터, receiver)에 있고 다른 same-function statement가 필요 없으면 Level 0.
- **grammar의 `Implication`(`=>`)도 closure 판정에서는 일반 `RelationalCmp`와 동일 취급** (`numscout_HIT`): `toGive => msg.value`(`Parser/Solidity.g4:326`)의 seed 추출 방식은 다른 relOp와 다르지 않다 — 논리적 함의의 검증 semantics는 relevant-statements/unique-variables 판정과 무관.
- **원본 소스가 `.sol`이 아니라 contraction-JSON으로만 존재하는 케이스 4건** (`numscout_WANGMI`/`numscout_Nokon`/`flyinointment_SwordCrowdsale`/`numscout_BoostToken_operator`): `evaluation/RQ1/target_contracts_original/<case_id>.json`이 case JSON과 동일한 contraction 이벤트 로그 포맷이라, 대신 라인 번호가 정확히 일치함을 직접 대조 확인한 `Dataset/Numscout/contraction/<subdir>/<Name>_contraction.sol`(평문)을 원본 소스로 사용했다 — 각 케이스 항목에 명시.

**이번 배치(11건)에서 새로 발견된 사항**:
- **OPEN QUESTION (신규, 미해결) — `web3bugs_70_H_10`**: `changed(previousPrices[0], true)` 형태의 @Post에서, `previousPrices`가 `syncVaderPrice()`의 호출 그래프 전체에서 단 한 번도 write되지 않아(읽기만 됨) 순수 (a)/(b) data/control-dependency로는 relevant_statements가 0이 된다. `192_H_01`/`35_H_12`는 이 패턴을 category (c)(독립적 사실 확립)로 구제했지만, 이 케이스에서는 그 두 선례(`IERC20(...).transferFrom(...)`, `liquidity -= amount`)만큼 relation과 밀접하게 연결된 category (c) 후보를 찾지 못했다(상세 논증은 해당 케이스 항목 참고). 관련성이 약한 후보 3가지(L131의 continue-gate, L134-138의 `_updateVaderPrice` 호출, L147의 `totalLiquidityWeight` 갱신)를 검토했으나 전부 `112_H_01`의 L109-110(`pool.handleLpTokenTransfer`, 제외 선례)에 더 가깝다고 판단해 relevant_statements=0/unique_variables=1/breadth=미정을 잠정 기록하고 확정하지 않는다.
- **`require feasible`류 annotation의 해석 — `web3bugs_51_H_02`**: 등식/부등식이 아니라 "이 require가 성립해야 한다"는 feasibility 단언 형태의 @During을 처음 만났다. `52_H_34`(relation 텍스트에 식별자가 전혀 없어도 target statement 자신의 RHS는 그대로 추적된다)와 `113_H_05`(require 자체가 target statement)의 직접적 연장으로 처리했다 — seed를 attach된 require의 condition 전체로 잡는 방식. 새 OPEN QUESTION으로 올리지는 않았으나 해석의 근거를 해당 케이스 항목에 명시해뒀다.
- **표준 라이브러리 setter/getter의 generic 처리 재확인 — `web3bugs_47_H_02`/`web3bugs_78_H_02`**: OpenZeppelin `ERC20Upgradeable._approve`(직접 대입임을 확인하기 위해 소스를 직접 읽음)와 `ERC20._mint`(increment임을 전제)가 각각 relation의 target statement를 확정하는 데 step1=yes로 load-bearing하지만, 둘 다 범용 라이브러리 관례라 step2=generic으로 breadth엔 포함하지 않음 — `52_H_04`의 OpenZeppelin `decimals()` 기본값 처리와 동일 패턴.
- **컨트랙트 자체 정의 fixed-point 헬퍼는 protocol-specific — `web3bugs_60_H_01`(`Fixed18Lib`) vs `web3bugs_77_H_01`(`MathLib.wDiv`/`wMul`)**: 둘 다 "고정소수점 산술 헬퍼"라는 표면적 유사성이 있지만, `Fixed18Lib`는 여러 케이스에 걸쳐 등장하는 범용 라이브러리 성격(`60_H_01`에서 generic 처리)인 반면 `MathLib.wDiv`/`wMul`은 이 프로토콜(Elastic Swap) 자신이 `calculateLiquidityTokenQtyForSingleAssetEntry`와 **같은 라이브러리** 안에 정의한 헬퍼라 `16_H_04`의 `getFee` 선례처럼 protocol-specific으로 분류(`77_H_01`에서 breadth=2로 카운트) — "고정소수점 산술이냐"가 아니라 "이 프로토콜 고유의 구현이냐 외부 범용 라이브러리냐"가 판정 기준임을 재확인.

**require/revert 재점검 결과**: `112_H_01`은 함수 맨 위 require 2개가 relation과 값을 공유해서 6→8로 증가. `45_H_01`은 require가 7개나 있지만 전부 `borrowIndex`(이 relation의 유일한 관심사)와 무관해서 변화 없음. `58_H_02`/`59_H_04`/`3_H_04`/`101_H_01`은 해당 함수에 require 자체가 없음. `29_H_11`은 사용자가 직접 확인. `113_H_05`(L307)와 `31_H_01`(L446)은 각각 조건식이 closure와 안 겹쳐서 제외. `35_H_08`의 `mint()`는 L157 require(`_liquidity <= MAX_TICK_LIQUIDITY`)가 이미 closure에 있는 `_liquidity`를 참조해서 포함(원본 문서도 이미 포함하고 있었음). 나머지 6개 케이스(`16_H_04`/`16_H_06`/`192_H_01`/`29_H_08`/`35_H_11`/`35_H_12`/`3_H_05`)는 해당 함수에 require 자체가 없음. **이번 10건**: `42_H_01`은 이례적으로 require 4개 전부가 `_id`/`_amount`/`details[_id].debt`/`price` 등으로 closure와 겹쳐 전부 포함. `52_H_04`/`52_H_34`(동일 함수 `consult()`)는 각각 require 3개(L131/L147-150/L155)가 겹쳐 포함, 1개(L143-146)만 제외. `52_H_23`/`62_H_10`/`70_H_04`/`70_H_05`는 해당 함수에 require 자체가 없음(또는 있어도 전부 안 겹침). `62_H_03`은 L572가 `rewardAmt` overlap으로 포함, L556은 제외. `65_H_01`은 require가 없고 대신 if-조건의 구조적 nesting 규칙(아래 참고)이 적용됨. `79_H_02`는 L390이 `wavaxReserve` overlap으로 포함(원본이 누락), L382-389는 제외.

**이번 10건에서 새로 발견된 B-rule 적용 패턴 (미결 사항은 아니고, 규칙을 기계적으로 적용한 결과를 투명하게 기록):**
- **"missing state update" 유형 @Post에서 relevant statements가 극단적으로 줄어드는 패턴** (`192_H_01`, `35_H_12`): 관계식이 참조하는 값이 (a) 해당 함수 안에서 한 번도 write되지 않는 state var이거나 (b) `(Entry)`로 qualify된 값이면, closure algorithm상 그 값에 대해 어떤 statement도 추적할 필요가 없다 — `(Entry)`는 정의상 함수 진입 시점의 값이라 in-function reaching-definition이 애초에 불필요하기 때문. 원본 phase_reviews 문서들은 "annotation의 attachment point/anchor로서 의미가 있다"는 narrative 근거로 인접 statement를 relevant statements에 포함시켰으나, 이는 data/control dependency가 아니므로 B-rule 하에서는 제외된다 (`112_H_01`의 `pool.handleLpTokenTransfer` 제외와 동일한 논리). `35_H_12`는 네 operand(`secondsPerLiquidity`, `lastObservation(Entry)`, `liquidity(Entry)`, `block.timestamp`)가 전부 이 패턴에 해당해서 relevant statements가 0으로 떨어짐 — 아래 해당 케이스 항목에서 상세 논증.
- **함수 호출의 인자(call argument)는 그 호출문이 이미 closure 안의 값을 정의하고 있다면 "load-bearing 여부"와 무관하게 unique variable로 셈해야 함** (`29_H_08`의 `token0`/`token1`, `35_H_08`의 `data`): 원본 문서들이 "Step 1 = No(그 콜의 구체적 동작이 relation의 정합성에 영향 안 줌)"를 근거로 콜 인자까지 통째로 제외한 경우가 있었는데, 이는 breadth(§2)의 Step1/Step2 판정과 relevant-statements/unique-variables(§1)의 closure 판정을 혼동한 것 — `3_H_04`의 `block.timestamp`(`viewCumulativeYieldFP`의 인자, 그 함수 자체는 breadth에서 제외)가 이미 이 구분의 선례. B-rule 재도출 시 콜 인자를 다시 포함. **이번 10건에서 재확인**: `79_H_02`의 `token`(target statement L398 자신의 `.decimals()` 콜의 receiver)도 같은 이유로 재포함.
- **target statement 자신의 RHS에만 등장하고 relation 텍스트에는 없는 식별자도 closure에 편입됨** (`31_H_01`의 `totalCVXBalance`와 그 상류 체인): `59_H_04`의 `auctionAverageLookback`(버그의 원인이 된, 잘못된 분모)이 이미 이 선례를 세움 — target statement가 항상 relevant statement로 포함되고, 그 RHS에 나오는 모든 식별자가 worklist에 들어가는 것은 relation이 실제로 그 식별자를 참조하는지와 무관. **이번 10건에서 극단적으로 재확인**: `52_H_34`의 relation은 bare literal(`result == 450000...`)이라 텍스트에 식별자가 전혀 없는데도, target statement(`52_H_04`와 동일한 L156)의 RHS(`sumUSD`/`decimals()`/`sumNative`)는 그대로 전부 추적됨 — `52_H_04`(같은 target statement, 다른 relation 텍스트)와 relevant statements가 정확히 같아짐.
- **if/for 조건의 구조적 nesting 포함 규칙은 require/revert 전용 overlap 테스트와 다르다** (`65_H_01`): `rq2a_ruleset_current.md` §1은 if/for 조건에 대해 "기존 region_condition_map(구조적 nesting) 방식을 그대로 유지"라고 명시하고, overlap 테스트는 "require/revert에만 추가로 적용"이라고 선을 긋는다 — 즉 if/for 조건은 target을 구조적으로 감싸기만 하면 재정의 여부/overlap 여부와 무관하게 무조건 (b)로 포함된다. `65_H_01`의 원본 문서는 `if (lastFee == 0)`를 "재정의하지 않는다"는 이유(require 전용 규칙)로 잘못 제외했다 — `16_H_04`의 `if (trade.side == ...)`(재정의 여부 무관하게 포함된 선례)와 대조하면 오류가 분명해짐.
- **storage pointer 별칭(`ts`/`bond`/`pairData`) 자체를 그 필드 표현과 별개로 unique variable로 세는 관례의 일관된 적용** (`62_H_03`의 `ts`, `70_H_04`/`70_H_05`의 `pairData`): 이 관례는 `3_H_04`의 `bond`에서 이미 확립됐지만, `70_H_04`/`70_H_05`의 원본 문서는 `pairData`를 `twapData[address(pair)].field` 표기로만 다뤄 별칭 자체를 누락했다 — 일관성을 위해 재포함.
- **루프 안 조건부 재정의(loop-conditional reassignment)는 시나리오가 그 분기를 실제로 타지 않아도 전부 추적됨** (`70_H_04`의 member A `_totalLiquidityWeight`가 update-분기 L144/L134-138을 통해 정의될 가능성, member B의 `twapData[...].pastLiquidityEvaluation`이 L142를 통해 갱신될 가능성): "all-skip" 시나리오를 위해 만들어진 relation이라도, closure는 정적 CFG 상에서 가능한 모든 reaching definition을 추적하지, 그 시나리오가 실제로 타는 분기만 추적하지 않는다 — `59_H_04`/`42_H_01`의 조건부 `_amount` 재정의 추적과 동일한 원리를 loop-conditional로 확장.

**미결 사항 5건 — 전부 해결됨 (2026-09-09)**:
1. ~~`112_H_01`: named constant를 mapping index로 쓸 때~~ — ✅ 해결: intent 텍스트가 그 index를 직접 언급하는지가 기준(`rq2a_ruleset_current.md` §1) — `currentAddresses[_LP_GAUGE]`는 intent(`changed(balances[...], false)`)에 안 나오므로 container만. **7로 확정.**
2. ~~`58_H_02`: loop 변수로 index하는 배열~~ — ✅ 해결: 같은 기준 — `tvls[i]`류는 intent(`toMint < baseSupply`)에 안 나오므로 container만. **~24-25로 확정.**
3. **(2026-09-09, 사용자 질의로 발견 → 완전히 해결됨) README 원문의 category (c)("independent constraint the relation's soundness depends on")가 closure algorithm 재작성 과정에서 누락돼 있었다.** `rq2a_ruleset_current.md` §3.1a로 복원. (c)로 편입된 statement도 자신의 RHS/조건을 (a)/(b)처럼 계속 추적한다(cascade 확정, §3.1a) — 중괄호 없는 `if(cond) stmt;`는 별개의 두 statement(조건=b, 본문=c/a)로 취급하면 이 cascade가 기존 (a)+(b) 규칙만으로 자연스럽게 설명됨(특별 예외 규칙 불필요). 적용 결과: `192_H_01` 1→2 (L90 재포함), `35_H_12` 0→6/unique 4→12 (L242 대입 + 그 if-조건 + 피연산자 체인 전부 재포함). `112_H_01`의 L109-110은 재검토했지만 이 케이스의 relation이 의존하는 독립적 사실을 확립하지 않는다고 판단해 제외 유지.
4. ~~리터럴이 intent 텍스트에 직접 등장할 때 unique variable로 셀지~~ — ✅ 해결됨(2026-09-09): **안 센다**로 확정. "Unique relevant program values"는 코드에서 읽어야 하는 값을 세는 것이지 스펙 작성자가 relation에 직접 써넣은 상수는 대상이 아님. `rq2a_ruleset_current.md` §1 반영, `42_H_01`/`52_H_34` 둘 다 13(리터럴 미포함)으로 확정.
5. ~~known-constant rescue로 만들어진 literal/formula의 breadth 판정 일관성~~ — ✅ 해결됨(2026-09-09): **항상 breadth에 반영**으로 확정. breadth의 Step 1 문구가 "도출(derivation) 또는 타당성"이라 검증 시점 필요 여부가 아니라 "relation이 애초에 맞는 relation인지"가 그 외부 사실에 의존하는지로 판단 — 4번(unique variables는 프로그램 값만)과는 별개 축. `rq2a_ruleset_current.md` §2 반영, `52_H_34`의 breadth=3(원본 1에서 정정) 확정 유지.

---

## web3bugs_29_H_11 — @During (multi-member, 2 clauses)

**Intent**:
- Member A (L175 attach): `amount1 == amount1(Before) + (amount0 * MAX_FEE_MINUS_SWAP_FEE * (balance1 - amount1(Before))) / ((balance0 - amount0) * MAX_FEE + amount0 * MAX_FEE_MINUS_SWAP_FEE)`
- Member B (L183 attach): `amount0 == amount0(Before) + (amount1 * MAX_FEE_MINUS_SWAP_FEE * (balance0 - amount0(Before))) / ((balance1 - amount1) * MAX_FEE + amount1 * MAX_FEE_MINUS_SWAP_FEE)`

버그: `_getAmountOut` 호출에 `_reserve0-amount0`/`_reserve1-amount1`(스냅샷 기반) 대신 `balance0-amount0`/`balance1-amount1`(현재 값 기반)을 넣었어야 함.

- `target_function`: `burnSingle`, `evaluation/RQ1/target_contracts_original/web3bugs_29_H_11.sol` L156–193 (38 lines)
- `attach_line`: member A L175 (rel.pos ≈ 0.51), member B L183 (≈ 0.71)

**relevant_statements: 12**
| 라인 | 내용 | category |
|---|---|---|
| 157 | `(tokenOut, recipient, unwrapBento) = abi.decode(data, ...)` | b |
| 158 | `(_reserve0, _reserve1, _blockTimestampLast) = _getReserves()` | a (`_mintFee` 인자 경유) |
| 159 | `(balance0, balance1) = _balance()` | a |
| 160 | `_totalSupply = totalSupply` | a |
| 161 | `liquidity = balanceOf[address(this)]` | a |
| 163–165 | `unchecked { _totalSupply += _mintFee(_reserve0, _reserve1, _totalSupply); }` | a |
| 167 | `amount0 = (liquidity * balance0) / _totalSupply` | a (member B target 겸용) |
| 168 | `amount1 = (liquidity * balance1) / _totalSupply` | a |
| 172 | `if (tokenOut == token1)` | b |
| 175 | member A target | target |
| 182 | `require(tokenOut == token0, "INVALID_OUTPUT_TOKEN")` | c (require, `tokenOut` 이미 closure에 있음) |
| 183 | member B target | target |

**unique_variables (16)**: `amount0`, `amount1`, `balance0`, `balance1`, `liquidity`, `_totalSupply`(local), `totalSupply`(state), `balanceOf[address(this)]`(state), `_reserve0`, `_reserve1`, `tokenOut`, `token1`(state), `token0`(state), `data`(param), `MAX_FEE_MINUS_SWAP_FEE`(state), `MAX_FEE`(state)

**entities_considered (breadth)**: `_getAmountOut` — step1=yes(관계가 이 함수의 정확한 공식을 inline), step2=protocol-specific, **level=2**. `_mintFee`/`_getReserves`/`_balance` — step1=no.

**breadth_recount: 2**

---

## web3bugs_112_H_01 — @During (multi-member, 2 clauses)

**Intent**:
- Member A: `changed(balances[msg.sender], false)`
- Member B: `changed(balances[account], false)`

(즉 "이 transfer 도중 `balances[msg.sender]`/`balances[account]`가 **변하지 않아야 한다**"는 기대치 — 실제 코드는 당연히 변경하므로, 이 finding은 그 변경 자체가 아니라 변경 **직후 시점에 lpGauge 체크포인트가 누락되는** 문제와 관련(정확한 버그 서술은 `phase_reviews/35_web3bugs_112_H_01/analysis.md` 참고).)

- `target_function`: `transfer`, `evaluation/RQ1/target_contracts_original/web3bugs_112_H_01.sol` L105–123 (19 lines)
- `attach_line`: 두 clause 모두 L117 (IntentChecker CFG상 같은 노드에 attach)

**함수 전체**:
```solidity
function transfer(address account, uint256 amount) external override notPaused returns (bool) {
    require(msg.sender != account, Error.SELF_TRANSFER_NOT_ALLOWED);        // L106
    require(balances[msg.sender] >= amount, Error.INSUFFICIENT_BALANCE);     // L107

    ILiquidityPool pool = controller.addressProvider().getPoolForToken(token); // L109
    pool.handleLpTokenTransfer(msg.sender, account, amount);                   // L110

    balances[msg.sender] -= amount;   // L112
    balances[account] += amount;      // L113

    address lpGauge = currentAddresses[_LP_GAUGE];   // L115
    if (lpGauge != address(0)) {                       // L116
        ILpGauge(lpGauge).userCheckpoint(msg.sender);   // L117 target A
        ILpGauge(lpGauge).userCheckpoint(account);       // L118 target B
    }

    emit Transfer(msg.sender, account, amount);
    return true;
}
```

**relevant_statements: 8**
| 라인 | 내용 | category |
|---|---|---|
| 106 | `require(msg.sender != account, ...)` | c (require, `msg.sender`/`account`가 이미 closure) |
| 107 | `require(balances[msg.sender] >= amount, ...)` | c (require, `balances[msg.sender]`/`amount`가 이미 closure) |
| 112 | `balances[msg.sender] -= amount` | a |
| 113 | `balances[account] += amount` | a |
| 115 | `address lpGauge = currentAddresses[_LP_GAUGE];` | b |
| 116 | `if (lpGauge != address(0))` | c |
| 117 | target A | target |
| 118 | target B | target |

**L109-110(`pool.handleLpTokenTransfer(...)`)는 제외** — 일반 statement(조건문 아님)라 "이론상 revert할 수도 있다"만으로는 포함 안 함, closure의 어떤 값도 정의/사용 안 함.

**unique_variables: 7** (확정 — intent 텍스트가 index를 직접 언급 안 하므로 container만, §1)
`balances[msg.sender]`, `balances[account]`, `msg.sender`, `account`, `lpGauge`, `currentAddresses`(named-constant index `_LP_GAUGE`를 literal 취급), `amount`

**entities_considered (breadth)**: `ILpGauge.userCheckpoint` — step1=yes(cross-contract accrual formula가 load-bearing), step2=protocol-specific, **level=3**. `pool.handleLpTokenTransfer` — target 값 계산과 무관, step1=no.

**breadth_recount: 3**

---

## web3bugs_58_H_02 — @During

**Intent**: `toMint < baseSupply`

- `target_function`: `_chargeFees`, `evaluation/RQ1/target_contracts_original/web3bugs_58_H_02.sol` L197–274 (78 lines, `internal` — require/revert 없음, 호출부에서 이미 체크됐다고 가정)
- `attach_line`: L270 (rel.pos ≈ 0.94, 함수 후반부)

**relevant_statements: 27**
| # | 라인 | 내용 | category |
|---|---|---|---|
| 1 | 205 | `vg = ILpIssuerGovernance(address(_vaultGovernance));` | b (L207 gate의 call-receiver) |
| 2 | 206 | `elapsed = block.timestamp - lastFeeCharge;` | b (L207 gate 조건의 피연산자) |
| 3 | 207 | `if (elapsed < vg.delayedProtocolParams().managementFeeChargeDelay) { return; }` | c |
| 4 | 211 | `baseSupply = supply;` | a |
| 5 | 212 | `if (isWithdraw) {` | b |
| 6 | 213 | `baseSupply = 0;` | a |
| 7 | 214 | `if (supply > deltaSupply) {` | b |
| 8 | 215 | `baseSupply = supply - deltaSupply;` | a |
| 9 | 219 | `if (baseSupply == 0) { ...; return; }` (조건만) | c |
| 10 | 226 | `baseTvls = new uint256[](tvls.length);` | a |
| 11 | 227 | `for (uint256 i = 0; i < baseTvls.length; i++) {` | b |
| 12 | 228 | `if (isWithdraw) {` (루프 내부) | b |
| 13 | 229 | `baseTvls[i] = tvls[i] - deltaTvls[i];` | a |
| 14 | 231 | `baseTvls[i] = tvls[i];` | a |
| 15 | 235 | `strategyParams = vg.delayedStrategyParams(thisNft);` | b (L251 gate의 소스) |
| 16 | 249 | `performanceFee = strategyParams.performanceFee;` | b |
| 17 | 250 | `hwms = _lpPriceHighWaterMarks;` | a |
| 18 | 251 | `if (performanceFee > 0) {` | c |
| 19 | 252 | `minLpPriceFactor = type(uint256).max;` | a |
| 20 | 253 | `for (uint256 i = 0; i < baseTvls.length; i++) {` | b |
| 21 | 254 | `hwm = hwms[i];` | a |
| 22 | 255 | `lpPrice = (baseTvls[i] * CommonLibrary.PRICE_DENOMINATOR) / baseSupply;` | a |
| 23 | 256 | `if (lpPrice > hwm) {` (else `return`는 target 도달 실패 경로라 제외) | b |
| 24 | 257 | `delta = (lpPrice * CommonLibrary.DENOMINATOR) / hwm;` | a |
| 25 | 258 | `if (delta < minLpPriceFactor) {` | b |
| 26 | 259 | `minLpPriceFactor = delta;` | a |
| 27 | 270 | target 자체 | target |

관리 수수료(L236-241)/프로토콜 수수료(L242-248) 블록은 형제 `if`로 target과 무관 — 제외.

**unique_variables: ~24–25** (확정 — loop-index 배열도 intent에 안 나오므로 container만, §1)
`toMint`, `baseSupply`, `minLpPriceFactor`, `CommonLibrary.DENOMINATOR`, `CommonLibrary.PRICE_DENOMINATOR`, `supply`, `isWithdraw`, `deltaSupply`, `tvls`, `deltaTvls`, `baseTvls`, `hwms`, `hwm`, `lpPrice`, `delta`, `vg`, `elapsed`, `_vaultGovernance`(state), `block.timestamp`, `lastFeeCharge`(state), `vg.delayedProtocolParams().managementFeeChargeDelay`, `strategyParams`, `performanceFee`, `thisNft`(param)

**entities_considered (breadth)**: `vg.delayedProtocolParams()`/`vg.delayedStrategyParams()` — 같은 컨트랙트 내부 governance 조회, cross-contract 아님(주소를 감싸는 wrapper 타입); 별도 컨트랙트/라이브러리 의존 없음.

**breadth_recount: 1**

---

## web3bugs_59_H_04 — @Post

**Intent**: `returnExpression == total * 10000 / (count - initialIndex)`

버그: 실제 코드는 `return total * 10000 / auctionAverageLookback;`(L131) — `count < auctionAverageLookback`일 때 분모가 틀림.

- `target_function`: `getPegDeltaFrequency`, `evaluation/RQ1/target_contracts_original/web3bugs_59_H_04.sol` L116–132 (17 lines, require/revert 없음)

**함수 전체**:
```solidity
function getPegDeltaFrequency() public view returns (uint256) {
    uint256 initialIndex = 0;                                   // L117
    uint256 index;                                                // L118

    if (count > auctionAverageLookback) {                        // L120
        initialIndex = count - auctionAverageLookback;            // L121
    }

    uint256 total = 0;                                            // L124

    for (uint256 i = initialIndex; i < count; ++i) {              // L126
        index = _getIndexOfObservation(i);                        // L127
        total = total + pegObservations[index];                   // L128
    }

    return total * 10000 / auctionAverageLookback;                // L131 (버그, target)
}
```

**relevant_statements: 7**
| 라인 | 내용 | category |
|---|---|---|
| 117 | `uint256 initialIndex = 0;` | a |
| 120–121(if) | `if (count > auctionAverageLookback) { initialIndex = count - auctionAverageLookback; }` | a+b (조건 자체가 initialIndex를 재정의할지 결정) |
| 124 | `uint256 total = 0;` | a |
| 126 | `for (uint256 i = initialIndex; i < count; ++i)` (loop header) | c (루프가 정확히 `count-initialIndex`번 도는 것 자체가 relation의 근거) |
| 127 | `index = _getIndexOfObservation(i);` | a (`total`의 RHS를 끝까지 추적한 결과, 콜리 내부는 atomic) |
| 128 | `total = total + pegObservations[index];` | a |
| 131 | target 자체 | target |

**unique_variables: 6**: `count`(state), `auctionAverageLookback`(state), `pegObservations`(state), `initialIndex`(local), `total`(local), `index`(local). (`i`는 loop index라 제외, `returnExpression`은 named return 없는 bare return이라 target statement 자체로 흡수)

**entities_considered (breadth)**: `_getIndexOfObservation` — step1=no(relation은 `total`을 이미 확정된 opaque 값으로 취급, `index`의 구체적 매핑 방식과 무관).

**breadth_recount: 1**

---

## web3bugs_3_H_04 — @Post

**Intent**: `returnExpression == (bond.amount * cumulativeYield) / yieldQuotientFP`

버그: 실제 코드는 `return bond.amount + applyInterest(bond.amount, cumulativeYield, yieldQuotientFP);` — `bond.amount +` 부분이 잘못 추가됨(곱셈 관계여야 하는데 덧셈이 섞임).

- `target_function`: `viewHourlyBondAmount`, `evaluation/RQ1/target_contracts_original/web3bugs_3_H_04.sol` L80–100 (21 lines, `view`, require/revert 없음)

**함수 전체**:
```solidity
function viewHourlyBondAmount(address issuer, address holder)
    public view returns (uint256)
{
    HourlyBond storage bond = hourlyBondAccounts[issuer][holder];                  // L85
    uint256 yieldQuotientFP = bond.yieldQuotientFP;                                 // L86

    uint256 cumulativeYield =
        viewCumulativeYieldFP(
            hourlyBondMetadata[issuer].yieldAccumulator,
            block.timestamp
        );                                                                          // L88-92

    if (yieldQuotientFP > 0) {                                                      // L94
        return
            bond.amount +
            applyInterest(bond.amount, cumulativeYield, yieldQuotientFP);           // L95-97 target(버그)
    }
    return bond.amount + 0;                                                        // L99 (분기 밖, 무관)
}
```

**relevant_statements: 5**
| 라인 | 내용 | category |
|---|---|---|
| 85 | `HourlyBond storage bond = hourlyBondAccounts[issuer][holder];` | a |
| 86 | `uint256 yieldQuotientFP = bond.yieldQuotientFP;` | a |
| 88–92 | `cumulativeYield = viewCumulativeYieldFP(hourlyBondMetadata[issuer].yieldAccumulator, block.timestamp);` | a |
| 94 | `if (yieldQuotientFP > 0)` | c |
| 95–97 | target 자체 | target |

**unique_variables: 9**: `issuer`(param), `holder`(param), `bond.amount`(state), `bond.yieldQuotientFP`(state), `hourlyBondMetadata[issuer].yieldAccumulator`(state), `bond`(local, storage pointer), `yieldQuotientFP`(local), `cumulativeYield`(local), `block.timestamp`(global)

**entities_considered (breadth)**: `applyInterest`(같은 컨트랙트, `BaseLending` 상속) — step1=yes(relation의 RHS가 이 함수 본문 그대로), step2=protocol-specific(Marginswap 고유 FP 이자 공식), **level=2**. `viewCumulativeYieldFP`/`calcCumulativeYieldFP` — step1=no(relation은 `cumulativeYield`를 이미 확정된 opaque 값으로 취급, 그 안의 for-loop 계산 방식과 무관).

**breadth_recount: 2**

---

## web3bugs_45_H_01 — @Post

**Intent**: `borrowIndex(Entry) < borrowIndex(Exit)`

- `target_function`: `borrow`, `evaluation/RQ1/target_contracts_original/web3bugs_45_H_01.sol` L396–438 (43 lines)

**relevant_statements: 1**
| 라인 | 내용 | category |
|---|---|---|
| 413 | `require(accrueInterest(), "UToken: accrue interest failed");` | a (`accrueInterest()`가 `borrowIndex`를 갱신, 콜리 내부는 atomic) |

**L398/400/403/405/407/408-411(require 7개)는 전부 제외** — condition이 `amount`/`minBorrow`/`maxBorrow`/신용한도/연체여부를 참조하는데, 이 중 어느 것도 `borrowIndex`(이 relation의 유일한 관심사)와 안 겹침. L435(`require(assetManagerContract.withdraw(...))`)는 L413보다 **뒤**에 있어서 애초에 target 경로 위가 아님.

**unique_variables: 1**: `borrowIndex`(state)

**entities_considered (breadth)**: `accrueInterest()` — 같은 컨트랙트, step1=yes(relation의 검증 대상이 정확히 이 함수의 `borrowIndex` 갱신 효과), step2=protocol-specific(이자 발생 공식), **level=2**.

**breadth_recount: 2**

---

## web3bugs_101_H_01 — @During

**Intent**: `_principalWithdrawable <= _totalLiquidityWithdrawable`

- `target_function`: `_calculatePrincipalWithdrawable`, `evaluation/RQ1/target_contracts_original/web3bugs_101_H_01.sol` L677–682 (6 lines, `private view`, require/revert 없음)

**함수 전체**:
```solidity
function _calculatePrincipalWithdrawable(uint256 _id, address _lender) private view returns (uint256) {
    uint256 _borrowedTokens = pooledCLConstants[_id].borrowLimit;                                      // L678
    uint256 _totalLiquidityWithdrawable = _borrowedTokens.sub(POOLED_CREDIT_LINE.getPrincipal(_id));    // L679
    uint256 _principalWithdrawable = _totalLiquidityWithdrawable.mul(balanceOf(_lender, _id)).div(_borrowedTokens);  // L680 target
    return _principalWithdrawable;                                                                       // L681
}
```

**relevant_statements: 3**
| 라인 | 내용 | category |
|---|---|---|
| 678 | `_borrowedTokens = pooledCLConstants[_id].borrowLimit;` | a |
| 679 | `_totalLiquidityWithdrawable = _borrowedTokens.sub(POOLED_CREDIT_LINE.getPrincipal(_id));` | a |
| 680 | target 자체 | target |

**unique_variables: 7**: `POOLED_CREDIT_LINE`, `_borrowedTokens`, `_id`(param), `_lender`(param), `_principalWithdrawable`, `_totalLiquidityWithdrawable`, `pooledCLConstants[_id].borrowLimit`(state)

**entities_considered (breadth)**: `POOLED_CREDIT_LINE.getPrincipal(_id)` — cross-contract, step1=no(relation은 `_totalLiquidityWithdrawable`을 이미 확정된 opaque 값으로 취급, 정확한 principal 계산 방식과 무관). `balanceOf(_lender,_id)` — 같은 컨트랙트(ERC1155 내장). 다른 함수/컨트랙트가 load-bearing하지 않음, 함수 자체 범위(L678/679가 target 밖의 같은 함수 statement)라 Level 1.

**breadth_recount: 1**

---

## web3bugs_113_H_05 — @During

**Intent**: `params.ltvBPS <= accepted.ltvBPS`

버그: `_lend`의 4항 require 중 마지막 조건(L316)이 `params.ltvBPS >= accepted.ltvBPS`로 방향이 반대 — lender가 승인한 LTV보다 더 나쁜(높은) LTV로 대출이 실행되도록 허용한다. 원본 소스: `evaluation/RQ1/target_contracts_original/web3bugs_113_H_05.sol`.

- `target_function`: `_lend(address lender, uint256 tokenId, TokenLoanParams memory accepted, bool skim) internal`, L300–350 (51 lines)
- `attach_line`: L318 직후 (require 블록 끝, L320의 오라클 체크 이전), rel.pos = (318-300)/(350-300) ≈ 0.36

**함수 관련 부분**:
```solidity
function _lend(
    address lender,
    uint256 tokenId,
    TokenLoanParams memory accepted,
    bool skim
) internal {
    TokenLoan memory loan = tokenLoan[tokenId];                         // L306
    require(loan.status == LOAN_REQUESTED, "NFTPair: not available");   // L307
    TokenLoanParams memory params = tokenLoanParams[tokenId];           // L308

    require(
        params.valuation == accepted.valuation &&
            params.duration <= accepted.duration &&
            params.annualInterestBPS >= accepted.annualInterestBPS &&
            params.ltvBPS >= accepted.ltvBPS,                            // L312-318 (target)
        "NFTPair: bad params"
    );
    // @During params.ltvBPS <= accepted.ltvBPS

    if (params.oracle != INFTOracle(0)) { ... }                          // L320
    ...
}
```

**relevant_statements: 2**
| 라인 | 내용 | category |
|---|---|---|
| 308 | `TokenLoanParams memory params = tokenLoanParams[tokenId];` | a |
| 312–318 | `require(params.valuation == accepted.valuation && ... && params.ltvBPS >= accepted.ltvBPS, "NFTPair: bad params");` | target |

**require/revert 재점검**: L307 `require(loan.status == LOAN_REQUESTED, ...)` — 조건식이 `loan.status`만 참조하고, closure 안의 값(`params`/`tokenLoanParams`/`tokenId`/`accepted`) 어느 것과도 안 겹침 → closure-overlap 기준으로 제외 (65_H_01류 순수 reachability gate와 결과적으로 동일한 결론).

**unique_variables (4)**: `tokenLoanParams[tokenId]`(state — index `tokenId`가 identifier이므로 구체적 인스턴스로 셈; 원본 phase_reviews 문서는 이를 컨테이너 `tokenLoanParams`로만 표기했으나 B-rule의 mapping-index 규칙을 적용하면 인스턴스 표기가 맞음, 개수 자체는 동일), `tokenId`(param, index 자체 — 원본도 이미 112_H_01의 `account` 선례를 인용해 포함시킴), `params`(local), `accepted`(param)

**entities_considered (breadth)**: 이 함수 안에서 전부 완결 — `tokenLoanParams` state read는 in-function reaching write가 없어 자연 종료점. 다른 함수/컨트랙트 참조 없음.

**breadth_recount: 1**

**원본 대비 변화**: 없음. 원본 문서(`First Revision/phase_reviews/30_web3bugs_113_H_05/analysis.md`)가 이미 tokenId를 mapping key로 명시 포함하고 require도 closure-overlap과 동일한 결론으로 배제하고 있어, B-rule 재도출 결과가 원본과 정확히 일치 (relevant statements 2, unique variables 4, breadth 1).

---

## web3bugs_16_H_04 — @During

**Intent**: `newQuote <= position.quote - quoteChange`

버그: `Balances.applyTrade`의 Long 분기(L187)에서 수수료가 `+fee`로 더해져 trader의 quote 잔고를 오히려 늘려준다 — Short 분기(L190, `-fee`)와 반대 패턴. 원본 소스: `evaluation/RQ1/target_contracts_original/web3bugs_16_H_04.sol`.

- `target_function`: `applyTrade(Position memory position, Trade memory trade, uint256 feeRate) internal pure returns (Position memory)`, L172–196 (25 lines, require/revert 없음)
- `attach_line`: L187 (Long 분기 내부), rel.pos = (187-172)/(196-172) = 0.625

**함수 전체**:
```solidity
function applyTrade(
    Position memory position,
    Trade memory trade,
    uint256 feeRate
) internal pure returns (Position memory) {
    int256 signedAmount = LibMath.toInt256(trade.amount);        // L177
    int256 signedPrice = LibMath.toInt256(trade.price);           // L178
    int256 quoteChange = PRBMathSD59x18.mul(signedAmount, signedPrice); // L179
    int256 fee = getFee(trade.amount, trade.price, feeRate);      // L180

    int256 newQuote = 0;
    int256 newBase = 0;

    if (trade.side == Perpetuals.Side.Long) {                     // L185
        newBase = position.base + signedAmount;
        newQuote = position.quote - quoteChange + fee;             // L187 (target, BUGGY)
        // @During newQuote <= position.quote - quoteChange
    } else if (trade.side == Perpetuals.Side.Short) {
        newBase = position.base - signedAmount;
        newQuote = position.quote + quoteChange - fee;             // L190 (correct pattern)
    }

    Position memory newPosition = Position(newQuote, newBase);
    return newPosition;
}
```

**relevant_statements: 6**
| 라인 | 내용 | category |
|---|---|---|
| 177 | `int256 signedAmount = LibMath.toInt256(trade.amount);` | a |
| 178 | `int256 signedPrice = LibMath.toInt256(trade.price);` | a |
| 179 | `int256 quoteChange = PRBMathSD59x18.mul(signedAmount, signedPrice);` | a |
| 180 | `int256 fee = getFee(trade.amount, trade.price, feeRate);` | a (newQuote의 reaching-def인 L187의 RHS를 통해 편입) |
| 185 | `if (trade.side == Perpetuals.Side.Long)` | b (target을 구조적으로 gate) |
| 187 | target 자체 | target |

**require/revert 재점검**: `applyTrade`에는 require/revert가 없음 (확인 완료).

**unique_variables (10)**: `newQuote`(local), `position.quote`(param member), `quoteChange`(local), `fee`(local), `signedAmount`(local), `signedPrice`(local), `trade.amount`(param member), `trade.price`(param member), `trade.side`(param member), `feeRate`(param)

**entities_considered (breadth)**: `getFee` — 같은 컨트랙트(`Balances` 라이브러리) 함수, step1=yes(선택된 bound가 `fee >= 0`이라는 사실에 의존하고, 그 사실이 `getFee` 내부의 `uint256` 연산에서 옴), step2=protocol-specific(같은 컨트랙트 semantic context), **level=2**. `PRBMathUD60x18`/`PRBMathSD59x18`의 `mul`, `.toInt256()` 캐스팅 — step1=yes지만 generic(fixed-point 연산/safe-cast 관례), case note로만 남기고 breadth엔 미포함.

**breadth_recount: 2**

**원본 대비 변화**: 없음. 원본 문서(`First Revision/phase_reviews/01_web3bugs_16_H_04/analysis.md`)가 이미 closure 방식으로 relevant statements/unique variables를 도출했고(제3차 refinement pass에서 "콜을 한 unit으로 셈, 내부 라인은 안 셈" 규칙 적용), B-rule 재도출 결과와 정확히 일치 (relevant statements 6, unique variables 10, breadth 2).

---

## web3bugs_16_H_06 — @Post

**Intent**: `result == (gasPrice * (10 ** 9) * ethPrice * (10 ** 12)) / (10 ** 18)` (고정된 decimals 시나리오: `gasOracle.decimals()=9`, `priceOracle.decimals()=6`)

버그: `GasOracle.latestAnswer()`가 두 체인링크류 오라클의 raw 값(서로 다른 decimals)을 decimals 정규화 없이 그대로 곱함 — 이미 만들어져 있지만 한 번도 호출되지 않는 `toWad()`가 정규화를 수행해야 했음. 원본 소스: `evaluation/RQ1/target_contracts_original/web3bugs_16_H_06.sol`.

- `target_function`: `latestAnswer() external view override returns (uint256)`, L31–37 (7 lines, require/revert 없음)

**함수 전체**:
```solidity
function latestAnswer() external view override returns (uint256) {
    uint256 gasPrice = uint256(gasOracle.latestAnswer());     // L32
    uint256 ethPrice = uint256(priceOracle.latestAnswer());   // L33

    uint256 result = PRBMathUD60x18.mul(gasPrice, ethPrice);  // L35
    return result;                                             // L36 (target)
}
```

**relevant_statements: 4**
| 라인 | 내용 | category |
|---|---|---|
| 32 | `uint256 gasPrice = uint256(gasOracle.latestAnswer());` | a |
| 33 | `uint256 ethPrice = uint256(priceOracle.latestAnswer());` | a |
| 35 | `uint256 result = PRBMathUD60x18.mul(gasPrice, ethPrice);` | a |
| 36 | `return result;` | target |

**require/revert 재점검**: `latestAnswer`에는 require/revert가 없음 (확인 완료 — `GasOracle.sol` 전체 67줄 중 이 함수는 4문장뿐).

**unique_variables (5)**: `gasPrice`(local), `ethPrice`(local), `result`(local), `gasOracle`(state), `priceOracle`(state)

**entities_considered (breadth)**: `gasOracle.latestAnswer()`/`priceOracle.latestAnswer()` — 별개로 배포된 컨트랙트(`IChainlinkOracle`) 호출, step1=yes(raw 값과 decimals가 별도라는 컨벤션 자체가 relation의 전제), step2=protocol-specific, **level=3**. `toWad`(같은 컨트랙트, 한 번도 호출 안 됨이지만 그 공식이 relation의 scalar 유도에 load-bearing) — level=2로 따로 존재하나 cross-contract 의존이 더 넓은 breadth를 이미 확정. `PRBMathUD60x18.mul` — generic, case note.

**breadth_recount: 3**

**원본 대비 변화**: 없음. 원본 문서(`First Revision/phase_reviews/19_web3bugs_16_H_06/analysis.md`)의 closure 도출과 B-rule 재도출이 정확히 일치 (relevant statements 4, unique variables 5, breadth 3).

---

## web3bugs_192_H_01 — @Post

**Intent**: `totalLocked[_asset] == totalLocked[_asset](Entry) + _amount`

버그: `Lock.extendLock`이 기존 bond에 `_amount`만큼 원금을 추가하면서도 `totalLocked[_asset]`을 갱신하지 않음 (`lock()`은 L73에서 갱신함) — 이후 `release()`가 `totalLocked[asset] -= lockAmount`에서 underflow로 revert, extend된 자산이 영구히 묶임. 원본 소스: `evaluation/RQ1/target_contracts_original/web3bugs_192_H_01.sol`.

- `target_function`: `extendLock(uint _id, uint _amount, uint _period) public`, L84–92 (9 lines, require/revert 없음)

**함수 전체**:
```solidity
function extendLock(
    uint _id,
    uint _amount,
    uint _period
) public {
    address _asset = claim(_id);                                              // L89
    IERC20(_asset).transferFrom(msg.sender, address(this), _amount);          // L90
    bondNFT.extendLock(_id, _asset, _amount, _period, msg.sender);            // L91
    // @Post totalLocked[_asset] == totalLocked[_asset](Entry) + _amount
}
```

**relevant_statements: 2** (원본 문서는 3 — L89/90/91 전부; 2026-09-09 category (c) 복원으로 1→2 재수정, 아래 "원본 대비 변화" 참고)
| 라인 | 내용 | category |
|---|---|---|
| 89 | `address _asset = claim(_id);` | a — `totalLocked[_asset]`의 mapping index `_asset`의 reaching definition |
| 90 | `IERC20(_asset).transferFrom(msg.sender, address(this), _amount);` | c — independent constraint: relation이 `_amount`만큼 실제로 입금됐다는 사실을 전제하는데, 그 사실을 확립하는 게 이 statement (§3.1a) |

**L91(`bondNFT.extendLock(...)`)은 여전히 제외**: 이 relation(`totalLocked` 장부)의 soundness는 "`_asset`이 실제로 이 bond의 자산이고 `_amount`가 실제로 입금됐다"에만 의존한다 — NFT 락 자체의 내부 상태가 어떻게 되는지는 이 relation의 soundness와 무관하다(entities_considered에서 이미 step1=no로 판정한 것과 같은 이유, 다만 거긴 breadth 축이고 이건 relevant-statements 축이라는 차이는 있음). L90과 달리 L91이 확립하는 독립적 사실은 없다고 판단.

**require/revert 재점검**: `extendLock`에는 require/revert가 없음 (확인 완료).

**unique_variables (4)**: `totalLocked[_asset]`(state — index `_asset`이 identifier이므로 구체적 인스턴스로 셈), `_asset`(local, index 자체), `_amount`(param), `_id`(param — `claim(_id)`의 인자로서 L89의 RHS에 나옴)

**entities_considered (breadth)**: `claim`(같은 컨트랙트) — step1=yes(`_asset`이 실제로 이 bond의 자산이라는 사실이 relation의 mapping key 정합성에 load-bearing), step2=protocol-specific(같은 컨트랙트 semantic context), **level=2**. `bondNFT`/`BondNFT.sol`의 `extendLock`/`release` 내부 시맨틱스 — step1=no(선택된 relation의 RHS는 리포트의 명시적 recommendation `totalLocked[_asset] += amount`로 이미 고정되어 있어, `BondNFT`를 안 봐도 relation 자체는 정당화됨).

**breadth_recount: 2**

**원본 대비 변화 (relevant_statements: 3 → 1 → 2, 상세 논증)**: 원본 문서(`First Revision/phase_reviews/27_web3bugs_192_H_01/analysis.md`)는 L89/L90/L91 세 statement 전부를 relevant statements로 포함시켰다. 첫 재도출(2026-09-08)에서는 L90/L91의 포함 근거가 data/control dependency가 아닌 narrative라고 보고 둘 다 제외해 1로 줄였다. 그런데 이 판단은 **closure algorithm을 재작성하면서 README 원문의 category (c)("establish an independent constraint the relation's soundness depends on")를 빠뜨린 채 내린 것**이었다 — (c)는 애초에 data/control dependency가 아닌, 판단이 필요한 별도 카테고리다(§3.1a 복원 참고). L90은 이 category (c)에 해당한다고 재판단해 다시 포함(1→2). L91은 재검토해도 여전히 이 relation의 soundness가 의존하는 독립적 사실을 확립하지 않는다고 판단해 제외 유지.

---

## web3bugs_29_H_08 — @Post (multi-member, 2 clauses)

**Intent**:
- Member A: `_reserve0 == reserve0`
- Member B: `_reserve1 == reserve1`

버그: `_getReserves()`가 이미 amount 단위로 저장된 `reserve0`/`reserve1`에 `_toAmount()`를 한 번 더 적용 — BentoBox share→amount 변환이 두 번 일어나 반환값이 부풀려짐. 원본 소스: `evaluation/RQ1/target_contracts_original/web3bugs_29_H_08.sol`.

- `target_function`: `_getReserves() internal view returns (uint256 _reserve0, uint256 _reserve1)`, L253–257 (5 lines, require/revert 없음)

**함수 전체**:
```solidity
function _getReserves() internal view returns (uint256 _reserve0, uint256 _reserve1) {
    (_reserve0, _reserve1) = (reserve0, reserve1);                    // L254
    _reserve0 = _toAmount(token0, _reserve0);                          // L255 (target, BUGGY)
    _reserve1 = _toAmount(token1, _reserve1);                          // L256 (target, BUGGY)
    // @Post _reserve0 == reserve0
    // @Post _reserve1 == reserve1
}
```

**relevant_statements: 3**
| 라인 | 내용 | category |
|---|---|---|
| 254 | `(_reserve0, _reserve1) = (reserve0, reserve1);` | a |
| 255 | `_reserve0 = _toAmount(token0, _reserve0);` | target(A) |
| 256 | `_reserve1 = _toAmount(token1, _reserve1);` | target(B) |

**require/revert 재점검**: `_getReserves`에는 require/revert가 없음 (확인 완료).

**unique_variables (6, 원본 4)**: `_reserve0`(local), `_reserve1`(local), `reserve0`(state), `reserve1`(state), `token0`(state/immutable), `token1`(state/immutable)

**원본 대비 변화 (unique_variables: 4 → 6)**: 원본 문서(`First Revision/phase_reviews/20_web3bugs_29_H_08/analysis.md`)는 `token0`/`token1`을 "excluded call(`_toAmount`)의 인자일 뿐이고 relation의 정합성에 load-bearing하지 않다"는 이유로 unique variables에서 제외했다. 그러나 L255/256 자체는 `_reserve0`/`_reserve1`의 reaching definition으로서 이미 relevant statement로 포함되어 있고, closure algorithm은 그 RHS에 나오는 **모든** identifier(콜 인자 포함)를 worklist에 추가하도록 정의되어 있다 — `_toAmount`라는 콜 자체가 breadth에서 Step1=No로 빠지는 것과, 그 콜의 인자인 `token0`/`token1`이 unique variable로 카운트되는 것은 서로 다른 축이다 (`3_H_04`의 `block.timestamp`가 정확히 같은 선례: `viewCumulativeYieldFP`는 breadth에서 제외되지만 그 인자인 `block.timestamp`는 unique variable로 카운트됨). `token0`/`token1`은 `immutable` state로 in-function reaching write가 없어 자연 종료점이므로 그대로 unique variable로 추가.

**entities_considered (breadth)**: `_updateReserves()`(같은 컨트랙트, `_getReserves`가 직접 호출하지는 않지만 `reserve0`/`reserve1`을 쓰는 유일한 함수) — step1=yes(그 write-time 컨벤션이 "이미 amount로 변환되어 저장된다"는 사실 자체가 relation의 근거), step2=protocol-specific, **level=2**. `_toAmount`(같은 컨트랙트) — step1=no(relation은 `_toAmount`가 identity가 아니라는 사실만 필요, 구체적 스케일링 계산 방식과 무관).

**breadth_recount: 2**

---

## web3bugs_31_H_01 — @During

**Intent**: `currentLockRatio == balanceInLock`

버그: `manualRebalance`의 `currentLockRatio`(L468-469)가 `balanceInLock`(이미 정확한 CVX 금액)에 불필요한 `* 10**18 / totalCVXBalance` 정규화를 적용해서 percentage 형태로 만들어버림 — 뒤이은 `newLockRatio`(CVX 금액)와 unit이 안 맞아 비교/차감이 전부 깨짐. 원본 소스: `evaluation/RQ1/target_contracts_original/web3bugs_31_H_01.sol`.

- `target_function`: `manualRebalance(uint256 toLock) external whenNotPaused`, L444–508 (65 lines)
- `attach_line`: L469 (currentLockRatio 정의 직후), rel.pos = (469-444)/(508-444) ≈ 0.39

**함수 관련 부분**:
```solidity
function manualRebalance(uint256 toLock) external whenNotPaused {
    _onlyGovernance();
    require(toLock <= MAX_BPS, "Max is 100%");                                    // L446

    if (processLocksOnRebalance) { LOCKER.processExpiredLocks(false); }            // L448-451
    if (harvestOnRebalance) { harvest(); }                                          // L453-455

    uint256 balanceOfWant = IERC20Upgradeable(want).balanceOf(address(this));      // L458-459
    uint256 balanceOfCVX = IERC20Upgradeable(CVX).balanceOf(address(this));        // L461
    uint256 balanceInLock = LOCKER.balanceOf(address(this));                        // L463
    uint256 totalCVXBalance =
        balanceOfCVX.add(balanceInLock).add(wantToCVX(balanceOfWant));             // L464-465

    uint256 currentLockRatio =
        balanceInLock.mul(10**18).div(totalCVXBalance);                            // L468-469 (target, BUGGY)
    // @During currentLockRatio == balanceInLock
    uint256 newLockRatio = totalCVXBalance.mul(toLock).div(MAX_BPS);               // L471
    ...
}
```

**relevant_statements: 5** (원본 2 — 아래 "원본 대비 변화" 참고)
| 라인 | 내용 | category |
|---|---|---|
| 458–459 | `uint256 balanceOfWant = IERC20Upgradeable(want).balanceOf(address(this));` | a |
| 461 | `uint256 balanceOfCVX = IERC20Upgradeable(CVX).balanceOf(address(this));` | a |
| 463 | `uint256 balanceInLock = LOCKER.balanceOf(address(this));` | a |
| 464–465 | `uint256 totalCVXBalance = balanceOfCVX.add(balanceInLock).add(wantToCVX(balanceOfWant));` | a |
| 468–469 | target 자체 | target |

**require/revert 재점검**: L446 `require(toLock <= MAX_BPS, "Max is 100%")` — 조건식이 `toLock`/`MAX_BPS`만 참조하고 closure와 안 겹침 → 제외. L448/L453의 `if` 블록은 target statement들을 구조적으로 감싸지 않아(순차 실행, target이 그 안에 nested 아님) 제외.

**unique_variables (9, 원본 2)**: `currentLockRatio`(local, target), `balanceInLock`(local), `totalCVXBalance`(local), `balanceOfCVX`(local), `balanceOfWant`(local), `want`(state), `CVX`(state), `LOCKER`(state), `address(this)`(전역 값)

**원본 대비 변화 (relevant_statements: 2 → 5, unique_variables: 2 → 9)**: 원본 문서(`First Revision/phase_reviews/31_web3bugs_31_H_01/analysis.md`)는 L468-469(target)의 RHS에 나오는 `totalCVXBalance`를, "선택된 relation의 정합성은 `totalCVXBalance`의 구체적 값에 의존하지 않는다"(원본 표현: "self-substitution guard를 '버그난 statement 자신의 폐기된 formula에서 나온 operand'로 확장")는 이유로 relevant statements/unique variables에서 통째로 제외했다. 이는 `59_H_04`의 `auctionAverageLookback` 선례와 정확히 같은 유형의 "opaque operand" 배제다 — `59_H_04`에서는 relation이 명시적으로 참조하지 않는(오히려 버그의 원인이 된 잘못된) 식별자 `auctionAverageLookback`도 target statement(L131, buggy return)의 RHS에 등장한다는 이유만으로 closure에 편입되어 unique variable로 카운트됐다. 동일 논리를 `31_H_01`에 적용하면: target statement(L468-469)의 RHS `balanceInLock.mul(10**18).div(totalCVXBalance)`에 나오는 `totalCVXBalance`도 반드시 worklist에 들어가야 하고, 그 reaching definition(L464-465)과 거기서 다시 참조하는 `balanceOfCVX`(L461)/`balanceOfWant`(L458-459)까지 재귀적으로 추적해야 한다. 이 상류 체인 끝에서 `want`/`CVX`/`LOCKER`(전부 immutable state, receiver로 사용)와 `address(this)`(전역 값, 세 콜 모두의 인자)가 자연 종료점으로 추가된다. breadth는 변화 없음 — `totalCVXBalance`가 closure에 들어왔다고 해서 `wantToCVX`/`CVX_VAULT.getPricePerFullShare()` 같은 하위 콜이 자동으로 breadth에 편입되는 것은 아니다(breadth의 Step1 판정은 "선택된 relation 자체의 정합성"을 기준으로 별도 판정하며, 이는 원본 문서의 판정대로 여전히 Step1=No — `currentLockRatio == balanceInLock`의 진위는 `totalCVXBalance`의 구체적 값과 무관하기 때문).

**entities_considered (breadth)**: `ICvxLocker.balanceOf`의 인터페이스 doc-comment — 원본 문서가 review에서 이미 "corroboration일 뿐 load-bearing 아님"으로 하향(같은 함수 안의 inline comment `// Locked CVX in the locker`, L462, 만으로 이미 충분)했고, 이 판정은 B-rule 재도출과도 무관하게 유지. `wantToCVX`/`CVX_VAULT.getPricePerFullShare()` — step1=no(선택된 relation은 `totalCVXBalance`의 구체적 값과 무관).

**breadth_recount: 1**

---

## web3bugs_35_H_08 — @Post

**⚠️ 정정 (2026-09-09)**: 이전 버전은 `mint()`를 member A로 추가해 multi-member로 기재했으나, 실제 빌드된 케이스 JSON(`evaluation/RQ1/cases/web3bugs_35_H_08/web3bugs_35_H_08.json`)을 직접 확인한 결과 `mint()` 함수 자체가 케이스에 없고 `@Post` annotation도 `burn()`에 붙은 것 하나뿐이다. 아래는 `burn()` 단일 함수 기준으로 다시 정리한 것.

**Intent**: `liquidity == liquidity(Entry) - amount`

버그: `ConcentratedLiquidityPool.burn`이 활성 유동성 범위를 `priceLower < currentPrice && currentPrice < priceUpper`(양쪽 다 열린 구간)로 체크 — `priceLower == currentPrice`인 경계에서 `liquidity`가 갱신되어야 하는데 안 됨. 원본 소스: `evaluation/RQ1/target_contracts_original/web3bugs_35_H_08.sol`.

- `target_function`: `burn(bytes calldata data) public override lock returns (IPool.TokenAmount[] memory withdrawnAmounts)`, L231–272 (42 lines)
- attach: `@Post`(함수 exit), attach_line 없음(Post 관례)

**함수 전체**:
```solidity
function burn(bytes calldata data) public override lock returns (IPool.TokenAmount[] memory withdrawnAmounts) {
    (int24 lower, int24 upper, uint128 amount, address recipient, bool unwrapBento) = abi.decode(
        data,
        (int24, int24, uint128, address, bool)
    );                                                                          // L232-235

    uint160 priceLower = TickMath.getSqrtRatioAtTick(lower);                    // L237
    uint160 priceUpper = TickMath.getSqrtRatioAtTick(upper);                    // L238
    uint160 currentPrice = price;                                               // L239

    unchecked {
        if (priceLower < currentPrice && currentPrice < priceUpper) liquidity -= amount;  // L242 (target, BUGGY — 경계 priceLower==currentPrice에서 안 갱신됨)
    }

    (uint256 amount0, uint256 amount1) = _getAmountsForLiquidity(
        uint256(priceLower),
        uint256(priceUpper),
        uint256(currentPrice),
        uint256(amount)
    );                                                                          // L245-250 (무관, 제외 — liquidity/relation과 무관한 출금 계산)

    (uint256 amount0fees, uint256 amount1fees) = _updatePosition(msg.sender, lower, upper, -int128(amount)); // L252 (무관, 제외)

    unchecked {
        amount0 += amount0fees;                                                 // L255
        amount1 += amount1fees;                                                 // L256
    }

    withdrawnAmounts = new TokenAmount[](2);                                     // L259
    withdrawnAmounts[0] = TokenAmount({token: token0, amount: amount0});         // L260
    withdrawnAmounts[1] = TokenAmount({token: token1, amount: amount1});         // L261

    unchecked {
        reserve0 -= uint128(amount0fees);                                       // L264
        reserve1 -= uint128(amount1fees);                                       // L265
    }

    _transferBothTokens(recipient, amount0, amount1, unwrapBento);              // L268 (무관, 제외)

    nearestTick = Ticks.remove(ticks, lower, upper, amount, nearestTick);       // L270 (무관, 제외 — liquidity와 별개인 tick-list 관리)
    emit Burn(msg.sender, amount0, amount1, recipient);                         // L271
}
```

L245 이후는 전부 `amount0`/`amount1`(출금액) 계산·이체 로직이라 `liquidity` relation과 데이터 의존이 없어 제외.

**relevant_statements: 5**
| 라인 | 내용 | category |
|---|---|---|
| 232–235 | `(int24 lower, int24 upper, uint128 amount, address recipient, bool unwrapBento) = abi.decode(data, (int24, int24, uint128, address, bool));` | a |
| 237 | `uint160 priceLower = TickMath.getSqrtRatioAtTick(lower);` | b |
| 238 | `uint160 priceUpper = TickMath.getSqrtRatioAtTick(upper);` | b |
| 239 | `uint160 currentPrice = price;` | b |
| 242 | `if (priceLower < currentPrice && currentPrice < priceUpper) liquidity -= amount;` (unchecked) | target |

**unique_variables (9, 원본 8)**: `lower`(local), `upper`(local), `amount`(local, target operand), `priceLower`(local), `priceUpper`(local), `currentPrice`(local), `price`(state), `liquidity`(state, target), `data`(param — `abi.decode`의 인자)

**require/revert 재점검**: `burn()`에는 require가 없음 (확인 완료).

**원본 대비 변화 (unique_variables 8→9)**: 원본 문서(`First Revision/phase_reviews/17_web3bugs_35_H_08/analysis.md`)는 `abi.decode(data, ...)`의 인자 `data`를 unique variables에서 누락했다. `29_H_11`의 결과 파일 항목(`unique_variables`에 `data`(param) 포함)과 대조하면 이는 원본의 누락이며, closure algorithm상 relevant statement로 이미 포함된 abi.decode 문장의 인자이므로 반드시 카운트되어야 한다.

**entities_considered (breadth)**: `TickMath.getSqrtRatioAtTick` — step1=no(relation은 `priceLower`/`priceUpper`/`currentPrice`를 시나리오 전제조건으로만 쓰고, `amount`를 이미 확정된 opaque 값으로 취급).

**breadth_recount: 1**

---

## web3bugs_35_H_11 — @During

**Intent**: `ticks[nextTickToCross].feeGrowthOutside1 == feeGrowthGlobal - ticks[nextTickToCross].feeGrowthOutside1(Before)` (`zeroForOne` 분기, L40 직후)

버그: `Ticks.cross`의 `zeroForOne` 분기(L40)가 `feeGrowthOutside0`을 굴리는데, 호출자(`ConcentratedLiquidityPool`)의 컨벤션상 `zeroForOne`일 때 `feeGrowthGlobal`은 token1의 누적값이라 `feeGrowthOutside1`을 굴려야 함 — 두 필드가 뒤바뀜(else 분기 L49도 대칭적으로 동일 버그). 원본 소스: `evaluation/RQ1/target_contracts_original/web3bugs_35_H_11.sol`.

- `target_function`: `cross(mapping(int24 => Tick) storage ticks, int24 nextTickToCross, uint160 secondsPerLiquidity, uint256 currentLiquidity, uint256 feeGrowthGlobal, bool zeroForOne) internal returns (uint256, int24)`, L23–53 (31 lines, library 함수, require/revert 없음)
- `attach_line`: L40 직후 (`zeroForOne` 분기 안), rel.pos = (40-23)/(53-23) ≈ 0.57

**함수 관련 부분**:
```solidity
function cross(
    mapping(int24 => Tick) storage ticks,
    int24 nextTickToCross,
    uint160 secondsPerLiquidity,
    uint256 currentLiquidity,
    uint256 feeGrowthGlobal,
    bool zeroForOne
) internal returns (uint256, int24) {
    ticks[nextTickToCross].secondsPerLiquidityOutside =
        secondsPerLiquidity - ticks[nextTickToCross].secondsPerLiquidityOutside;    // L31 (무관, 제외 — currentLiquidity/target 어느 쪽도 안 건드림)
    if (zeroForOne) {                                                                // L32
        if (nextTickToCross % 2 == 0) {                                              // L34 (무관, 제외 — 아래 branch도 currentLiquidity만 갱신, nextTickToCross는 그대로)
            currentLiquidity -= ticks[nextTickToCross].liquidity;                    // L35
        } else {
            currentLiquidity += ticks[nextTickToCross].liquidity;                    // L37
        }
        nextTickToCross = ticks[nextTickToCross].previousTick;                       // L39 (target 도달 값의 reaching definition)
        ticks[nextTickToCross].feeGrowthOutside0 =
            feeGrowthGlobal - ticks[nextTickToCross].feeGrowthOutside0;              // L40 (target, BUGGY — feeGrowthOutside0 대신 feeGrowthOutside1을 갱신했어야 함)
        // @During ticks[nextTickToCross].feeGrowthOutside1 == feeGrowthGlobal - ticks[nextTickToCross].feeGrowthOutside1(Before)
    } else {
        if (nextTickToCross % 2 == 0) {                                              // L43 (else 분기, 별도 프로파일 안 함 — 아래 참고)
            currentLiquidity += ticks[nextTickToCross].liquidity;                    // L44
        } else {
            currentLiquidity -= ticks[nextTickToCross].liquidity;                    // L46
        }
        nextTickToCross = ticks[nextTickToCross].nextTick;                           // L48
        ticks[nextTickToCross].feeGrowthOutside1 =
            feeGrowthGlobal - ticks[nextTickToCross].feeGrowthOutside1;              // L49 (else 분기, 대칭 버그, 별도 프로파일 안 함 — 아래 참고)
    }
    return (currentLiquidity, nextTickToCross);
}
```

**relevant_statements: 3**
| 라인 | 내용 | category |
|---|---|---|
| 32 | `if (zeroForOne)` | b (target 분기를 구조적으로 gate) |
| 39 | `nextTickToCross = ticks[nextTickToCross].previousTick;` | a — `nextTickToCross`가 이 지점 이후 어느 tick(Y)을 가리키는지를 재정의, `(Before)`와 ambient 양쪽이 동일 tick을 가리키게 만드는 필수 statement |
| 40 | target 자체 | target |

**L34(`if (nextTickToCross % 2 == 0)`) 제외 근거 (사용자 질의로 재확인, 2026-09-09)**: 이 안쪽 `if`는 `currentLiquidity`만 갱신하고(L35/L37), 양쪽 분기 다 `nextTickToCross`는 그대로 둔다. `nextTickToCross`의 실제 재정의(L39)는 이 if/else 블록 **밖에서 무조건** 실행되므로, target이 어느 tick을 가리키는지는 이 조건과 무관하다. `nextTickToCross`가 조건식 텍스트에 등장하긴 하지만, 그 조건이 target으로 가는 경로나 값을 실제로 gate하지 않으므로 closure 규칙상 제외가 맞다 — 재확인 완료.

**require/revert 재점검**: `cross`에는 require/revert가 없음 (확인 완료).

**unique_variables (6)**: `zeroForOne`(param), `nextTickToCross`(param, L39 전후 두 값을 하나로 통합해서 카운트), `feeGrowthGlobal`(param), `ticks[nextTickToCross].previousTick`(struct field, L39에서 읽음), `ticks[nextTickToCross].feeGrowthOutside0`(struct field, target statement가 읽고 쓰는 sibling 필드), `ticks[nextTickToCross].feeGrowthOutside1`(struct field, target value)

**entities_considered (breadth)**: `ConcentratedLiquidityPool`의 `feeGrowthGlobal = zeroForOne ? feeGrowthGlobal1 : feeGrowthGlobal0;` 컨벤션(리포트 인용을 통해서만 확인, 로컬 `Dependencies/`에는 없음) — step1=yes(어느 필드가 맞는지 자체가 이 컨벤션에 의존), step2=protocol-specific, **level=3**.

**breadth_recount: 3**

**Else 분기(L48-49)에 대한 참고**: 원본 문서(`First Revision/phase_reviews/07_web3bugs_35_H_11/analysis.md`)의 R1-6은 else 분기(L49)를 "동일 논증의 두 번째 적용, 별개 케이스로 취급하지 않음"이라 명시하고, RQ2-A 프로파일도 zeroForOne 분기 하나만 집계했다 — 이는 `29_H_11`/`35_H_08`/`29_H_08`처럼 두 member를 formal하게 병기하는 multi-annotation-set과 다른, 원본 문서의 독립적인 스코핑 선택이다. 본 재도출은 R1-1–R1-7 재구성을 다시 하지 않고 RQ2-A 수치만 재검산하는 것이 과제 범위이므로, 이 스코핑을 그대로 존중해 zeroForOne 분기 하나만 프로파일했다.

**원본 대비 변화**: 없음. 원본 문서가 L39("load-bearing beyond ordinary control/data flow")를 이미 정확히 식별했고, B-rule 재도출 결과가 원본과 정확히 일치 (relevant statements 3, unique variables 6, breadth 3).

---

## web3bugs_35_H_12 — @Post

**⚠️ 정정 (2026-09-09)**: 이전 버전은 `mint()`를 member A로 추가해 multi-member로 기재했으나, 실제 빌드된 케이스 JSON(`evaluation/RQ1/cases/web3bugs_35_H_12/web3bugs_35_H_12.json`)을 직접 확인한 결과 `mint()` 함수 자체가 케이스에 없고 `@Post` annotation도 `burn()`에 붙은 것 하나뿐이다. 아래는 `burn()` 단일 함수 기준으로 다시 정리한 것 — **relevant_statements=0이라는 결론 자체는 mint 유무와 무관하게 그대로 유지된다** (burn() 혼자서도 같은 이유로 0이 나옴, 아래 설명).

**Intent**: `secondsPerLiquidity == secondsPerLiquidity(Entry) + ((block.timestamp - lastObservation(Entry)) << 128) / liquidity(Entry)`

버그: `swap()`은 유동성이 바뀌기 전에 `secondsPerLiquidity` 오라클 누적값을 체크포인트하는데(L312-319), `burn()`은 `liquidity`를 바꾸면서도(L242) 이 체크포인트를 전혀 하지 않음 — `burn()`은 `secondsPerLiquidity`/`lastObservation`을 한 번도 write하지 않는다. 원본 소스: `evaluation/RQ1/target_contracts_original/web3bugs_35_H_12.sol`.

- `target_function`: `burn(bytes calldata data) public override lock returns (IPool.TokenAmount[] memory withdrawnAmounts)`, L231–272 (42 lines)
- attach: `@Post`(함수 exit)

**함수 전체**:
```solidity
function burn(bytes calldata data) public override lock returns (IPool.TokenAmount[] memory withdrawnAmounts) {
    (int24 lower, int24 upper, uint128 amount, address recipient, bool unwrapBento) = abi.decode(
        data,
        (int24, int24, uint128, address, bool)
    );                                                                          // L232-235

    uint160 priceLower = TickMath.getSqrtRatioAtTick(lower);                    // L237
    uint160 priceUpper = TickMath.getSqrtRatioAtTick(upper);                    // L238
    uint160 currentPrice = price;                                               // L239

    unchecked {
        if (priceLower < currentPrice && currentPrice < priceUpper) liquidity -= amount;  // L242 — liquidity(ambient)만 갱신, secondsPerLiquidity/lastObservation은 안 건드림
    }

    (uint256 amount0, uint256 amount1) = _getAmountsForLiquidity(
        uint256(priceLower),
        uint256(priceUpper),
        uint256(currentPrice),
        uint256(amount)
    );                                                                          // L245-250

    (uint256 amount0fees, uint256 amount1fees) = _updatePosition(msg.sender, lower, upper, -int128(amount)); // L252

    unchecked {
        amount0 += amount0fees;                                                 // L255
        amount1 += amount1fees;                                                 // L256
    }

    withdrawnAmounts = new TokenAmount[](2);                                     // L259
    withdrawnAmounts[0] = TokenAmount({token: token0, amount: amount0});         // L260
    withdrawnAmounts[1] = TokenAmount({token: token1, amount: amount1});         // L261

    unchecked {
        reserve0 -= uint128(amount0fees);                                       // L264
        reserve1 -= uint128(amount1fees);                                       // L265
    }

    _transferBothTokens(recipient, amount0, amount1, unwrapBento);              // L268

    nearestTick = Ticks.remove(ticks, lower, upper, amount, nearestTick);       // L270
    emit Burn(msg.sender, amount0, amount1, recipient);                         // L271
}
// secondsPerLiquidity/lastObservation는 이 함수 어디에도 안 나옴 — swap()에만 있음 (버그: burn()도 있어야 하는데 없음)
```

**relevant_statements: 6** (원본 문서 1; 2026-09-09 category (c) 복원 + cascade 확정으로 재수정, 아래 참고)
| 라인 | 내용 | category |
|---|---|---|
| 232–235 | `(int24 lower, int24 upper, uint128 amount, ...) = abi.decode(data, ...);` | a — L242 if-조건/대입의 피연산자(`lower`/`upper`/`amount`)를 정의 |
| 237 | `uint160 priceLower = TickMath.getSqrtRatioAtTick(lower);` | a — L242 if-조건의 피연산자 |
| 238 | `uint160 priceUpper = TickMath.getSqrtRatioAtTick(upper);` | a |
| 239 | `uint160 currentPrice = price;` | a |
| 242 (if 조건) | `if (priceLower < currentPrice && currentPrice < priceUpper)` | b — 아래 대입문을 gate하는 통상적인 control condition (특별한 예외 규칙 없이 기존 (b) 규칙 그대로 적용) |
| 242 (대입) | `liquidity -= amount;` | c — independent constraint: 이 relation("liquidity가 바뀔 때 secondsPerLiquidity를 체크포인트해야 한다")이 애초에 성립을 요구하는 이유 자체가 "여기서 liquidity가 실제로 바뀐다"는 사실 |

**중괄호 없는 `if (cond) stmt;`는 두 개의 별개 statement로 취급** (사용자 지적, 2026-09-09) — CFG상으로도 `if_condition`/body가 별개 노드다("1 statement = 1 CFGNode" 컨벤션). 이렇게 보면 `liquidity -= amount;`가 (c)로 편입된 뒤, 그걸 gate하는 `if(...)`는 새로운 (c)-cascade 규칙까지 갈 필요 없이 **기존 (b) 규칙**(target-relevant statement를 gate하는 조건문)만으로 이미 포함 대상이고, 그 조건의 피연산자(`priceLower`/`priceUpper`/`currentPrice`)는 통상적인 (a)로 계속 추적된다 — 특별 규칙 없이 기존 (a)+(b)+복원된 (c) 세 개만으로 자연스럽게 설명됨.

**unique_variables (12, 원본 8)**: `secondsPerLiquidity`(state, target), `lastObservation`(state, Entry로만 참조), `liquidity`(state, Entry로만 참조), `block.timestamp`(전역 값), `amount`(local), `priceLower`(local), `priceUpper`(local), `currentPrice`(local), `price`(state), `lower`(local), `upper`(local), `data`(param — abi.decode의 인자, `29_H_11` 선례대로 포함)

**원본 대비 변화 (relevant_statements: 1 → 0 → 6, unique_variables: 8 → 4 → 11/12, 상세 논증)**: 이 relation의 네 operand(`secondsPerLiquidity`/`secondsPerLiquidity(Entry)`/`lastObservation(Entry)`/`liquidity(Entry)`/`block.timestamp`)만 순수 data/control-dependency(category a/b)로 추적하면 전부 자연 종료점이라 0이 나온다 — `(Entry)` qualifier는 in-function reaching-definition이 원천적으로 없고, ambient `secondsPerLiquidity`도 `burn()`이 한 번도 안 씀. 그러나 이건 **category (c, §3.1a 복원)를 빠뜨린 채 내린 판단**이었다. `liquidity -= amount`(L242)는 relation이 참조하는 값을 재정의하지도 target을 gate하지도 않지만, 이 relation의 soundness가 전제하는 독립적 사실("liquidity가 실제로 바뀐다")을 확립한다 — 원본 문서(`23_web3bugs_35_H_12/analysis.md`)가 "`liquidity(Entry)`가 의미 있는 pre-change 참조인지 확립하는 anchor"라 부른 게 정확히 이것이다. 사용자가 relevant_statements=0을 "말이 안 된다"고 지적한 게 맞았고, 이어서 "liquidity가 바뀐다는 사실 자체가 조건부이니 그 조건과 피연산자까지 봐야 하지 않냐"는 지적도 맞아서, L242 편입 후 그 if-조건(b)과 피연산자 체인(a, L237-239, L232-235)까지 전부 cascade로 포함했다.

**112_H_01의 L109-110은 재검토해도 여전히 제외**: `pool.handleLpTokenTransfer(...)`는 이 케이스(`changed(balances[...], false)`)의 relation이 의존하는 독립적 사실을 확립하지 않는다고 판단 — 별개의 풀 회계 작업이라 이 finding의 relation과 연결되지 않음.

**require/revert 재점검**: `burn()`에는 require가 없음.

**entities_considered (breadth)**: `swap()`의 L312-319 누적 블록(같은 컨트랙트, `burn()`이 호출하지는 않지만 relation의 RHS 공식 자체가 이 블록을 그대로 재현) — step1=yes(공식이 바뀌면 relation도 바뀜), step2=protocol-specific(Trident 고유 seconds-per-liquidity 오라클 컨벤션), **level=2**.

**breadth_recount: 2**

---

## web3bugs_3_H_05 — @Post

**Intent**: `returnExpression == 0` (건강한 계정 시나리오: `liquidationThresholdPercent=110, loan=1000, holdings=2000`)

버그: `belowMaintenanceThreshold`의 반환식(L203)이 `100 * holdings >= liquidationThresholdPercent * loan`으로, 청산 방향이 반대(과담보 계정일수록 청산되기 쉬워짐). 원본 소스: `evaluation/RQ1/target_contracts_original/web3bugs_3_H_05.sol`.

- `target_function`: `belowMaintenanceThreshold(CrossMarginAccount storage account) internal returns (bool)`, L194–204 (11 lines, require/revert 없음)

**함수 전체**:
```solidity
function belowMaintenanceThreshold(CrossMarginAccount storage account)
    internal
    returns (bool)
{
    uint256 loan = loanInPeg(account, true);           // L198
    uint256 holdings = holdingsInPeg(account, true);    // L199
    // The following should hold:
    // holdings / loan >= 1.1
    // => holdings >= loan * 1.1
    return 100 * holdings >= liquidationThresholdPercent * loan;  // L203 (target, BUGGY)
    // @Post returnExpression == 0
}
```

**relevant_statements: 3**
| 라인 | 내용 | category |
|---|---|---|
| 198 | `uint256 loan = loanInPeg(account, true);` | a |
| 199 | `uint256 holdings = holdingsInPeg(account, true);` | a |
| 203 | target 자체 (`returnExpression`의 reaching definition) | target |

**require/revert 재점검**: `belowMaintenanceThreshold`에는 require/revert가 없음 (확인 완료).

**unique_variables (4)**: `account`(param), `loan`(local), `holdings`(local), `liquidationThresholdPercent`(state). (`returnExpression` 자체는 named return이 아닌 bare `return expr;`이라 규칙에 따라 별도로 안 셈 — target statement L203으로 이미 흡수됨.)

**entities_considered (breadth)**: `loanInPeg`/`holdingsInPeg` — step1=no(relation은 시나리오로 고정된 `loan`/`holdings` 숫자만 필요, 두 함수가 내부적으로 그 값을 어떻게 계산하는지와 무관 — load-bearing한 것은 두 값이 "같은 단위(peg)"라는 사실뿐이고, 이는 target 함수 자신의 주석(L200-202)에서 직접 확인됨).

**breadth_recount: 1**

**원본 대비 변화**: 없음. 원본 문서(`First Revision/phase_reviews/06_web3bugs_3_H_05/analysis.md`)가 review 단계에서 이미 `returnExpression`을 별도 unique variable로 안 세는 규칙을 적용해서 5→4로 수정했고, 이 결과가 B-rule 재도출과 정확히 일치 (relevant statements 3, unique variables 4, breadth 1).

---

## web3bugs_42_H_01 — @During

**⚠️ 케이스 JSON vs phase_reviews 불일치 (플래그, 확인 완료)**: `First Revision/phase_reviews/05_web3bugs_42_H_01/analysis.md`의 최종 확정 relation은 `@Post debts == debts(Entry) + increasingDebt`(R1-6)이다. 그러나 실제 빌드된 케이스 JSON `evaluation/RQ1/cases/web3bugs_42_H_01/web3bugs_42_H_01.json`을 직접 grep한 결과, 실제 annotation은
```
// @During debts >= increasingDebt + 800
```
이고 attach 지점은 `debts += _amount;`(JSON 내부 `startLine: 104`, 원본 소스 L248)와 **같은 줄**, `@Debugging` 블록의 `@StateVar debts = [800, 800]` 시드값과 짝을 이루는 **구체값 기반(during, 부등식, 리터럴 800 포함) 디버그 relation**이다. `@Post`/등식/`debts(Entry)` 형태가 아니다 — 케이스 JSON이 실제로 빌드·실행되는 ground truth이므로, **이 분석은 JSON의 `@During debts >= increasingDebt + 800`을 기준으로 한다.**

**✅ 확정 (2026-09-09, 사용자 확인)**: "실험한 것 기준"(실제 실행되는 케이스 JSON)이 During이므로, `main.tex`의 `tab:rq1-annotation-form`도 이 케이스를 During(Equality/bound 버킷 내)으로 맞춰 일치시켰다 — 두 표(RQ1 annotation-form, RQ2-A local dependency) 모두 21 During / 27 Post로 통일.

**Intent (실사용, JSON 기준)**: `debts >= increasingDebt + 800`

버그: `borrow()`가 포지션별 부채(`details[_id].debt`)에는 프리미엄 포함 `increasingDebt`(0.5% 얹은 값)를 반영하면서, 컨트랙트 전역 집계 `debts`에는 프리미엄 없는 `_amount`만 더한다(L248) — 전역 집계가 개별 포지션 합계보다 체계적으로 작아져 나중에 청산 시 underflow로 revert(영구 lock)된다.

- `target_function`: `borrow(uint256 _id, uint256 _amount, bytes memory _data) public override updateDebt(_id)`, `evaluation/RQ1/target_contracts_original/web3bugs_42_H_01.sol` L213–250 (38 lines)
- `attach_line`: L248 (rel.pos = (248-213)/(250-213) = 35/37 ≈ 0.946)

**관련 modifier**:
```solidity
modifier updateDebt(uint256 _id) {
    accrueDebt(_id);   // L43
    _;                  // L44
}
```

**함수 전체**:
```solidity
function borrow(
    uint256 _id,
    uint256 _amount,
    bytes memory _data
) public override updateDebt(_id) {
    // update prior to interaction
    float memory price = engine.cssr().update(address(asset), _data);           // L219
    float memory cf = engine.mochiProfile().maxCollateralFactor(
        address(asset)
    );                                                                            // L220-222
    uint256 maxMinted = details[_id].collateral.multiply(cf).multiply(
        price
    );                                                                            // L223-225
    require(engine.nft().ownerOf(_id) == msg.sender, "!approved");               // L226
    require(engine.nft().asset(_id) == address(asset), "!asset");                // L227
    if(details[_id].debt + _amount > maxMinted) {                                 // L228
        _amount = maxMinted - details[_id].debt;                                  // L229
    }
    if(engine.mochiProfile().creditCap(address(asset)) < debts + _amount) {       // L231
        _amount = engine.mochiProfile().creditCap(address(asset)) - debts;        // L232
    }
    uint256 increasingDebt = (_amount * 1005) / 1000;                            // L234
    uint256 totalDebt = details[_id].debt + increasingDebt;                       // L235
    require(details[_id].debt + _amount >= engine.mochiProfile().minimumDebt(), "<minimum"); // L236
    require(
        !_liquidatable(details[_id].collateral, price, totalDebt),
        "!healthy"
    );                                                                            // L237-239
    mintFeeToPool(increasingDebt - _amount, details[_id].referrer);              // L241 (무관, 제외)
    // this will ensure debtIndex will not increase on further `updateDebt` triggers
    details[_id].debtIndex =
        (details[_id].debtIndex * (totalDebt)) /
        (details[_id].debt + _amount);                                           // L243-245 (무관, 제외 — debtIndex는 closure 밖)
    details[_id].debt = totalDebt;                                                // L246 (무관, 제외 — target보다 뒤, 그리고 target 이전 시점의 details[_id].debt read를 재정의하지 않음)
    details[_id].status = Status.Active;                                          // L247 (무관, 제외)
    debts += _amount;                                                             // L248 (target)
    engine.minter().mint(msg.sender, _amount);                                    // L249 (target 이후, 제외)
}
```

**relevant_statements: 15**
| 라인 | 내용 | category |
|---|---|---|
| 43 (modifier) | `accrueDebt(_id);` | a — `debts`(및 `details[_id].debt`)의 reaching definition, 콜리 내부는 atomic(`45_H_01`의 `accrueInterest()` 선례와 동일 논리) |
| 219 | `price = engine.cssr().update(address(asset), _data);` | a |
| 220–222 | `cf = engine.mochiProfile().maxCollateralFactor(address(asset));` | a |
| 223–225 | `maxMinted = details[_id].collateral.multiply(cf).multiply(price);` | a |
| 226 | `require(engine.nft().ownerOf(_id) == msg.sender, "!approved");` | c (require, `_id`가 이미 closure — `details[_id]...`/`accrueDebt(_id)` 경유) |
| 227 | `require(engine.nft().asset(_id) == address(asset), "!asset");` | c (require, `_id`/`asset` 둘 다 이미 closure) |
| 228 | `if(details[_id].debt + _amount > maxMinted)` | b (L229의 `_amount` 재정의를 gate) |
| 229 | `_amount = maxMinted - details[_id].debt;` | a |
| 231 | `if(engine.mochiProfile().creditCap(address(asset)) < debts + _amount)` | b (L232의 `_amount` 재정의를 gate) |
| 232 | `_amount = engine.mochiProfile().creditCap(address(asset)) - debts;` | a |
| 234 | `increasingDebt = (_amount * 1005) / 1000;` | a |
| 235 | `totalDebt = details[_id].debt + increasingDebt;` | a (L237-239 require가 closure에 편입되면서 그 인자로 cascade 편입) |
| 236 | `require(details[_id].debt + _amount >= engine.mochiProfile().minimumDebt(), "<minimum");` | c (require, `details[_id].debt`/`_amount` 둘 다 이미 closure) |
| 237–239 | `require(!_liquidatable(details[_id].collateral, price, totalDebt), "!healthy");` | c (require, `details[_id].collateral`/`price` 이미 closure; 인자 `totalDebt`는 새로 worklist에 편입되어 L235를 끌어옴) |
| 248 | target 자체 | target |

**require/revert 재점검 (이례적으로 4개 전부 포함)**: `borrow()`의 require 4개(L226/227/236/237-239) 전부가 closure-overlap 기준을 통과했다 — `_id`가 `details[_id]...` 매핑 인덱스로서 이미 closure에 들어와 있고(`112_H_01`의 `account`/`msg.sender` 선례와 동일 논리), `_amount`/`details[_id].debt`/`details[_id].collateral`/`price` 역시 `_amount`의 상류 체인(L228-234) 추적 과정에서 이미 closure 멤버이기 때문. 다른 케이스들에서 require가 대부분 제외됐던 것과 달리, 이 함수는 `_id`가 관계 대상(`details[_id]`)의 인덱스이자 여러 require의 공통 피연산자라서 전부 겹친다 — 규칙을 기계적으로 적용한 결과이며 예외를 만들지 않았다.

**unique_variables (13)**: `debts`(state, target), `increasingDebt`(local), `_amount`(param, 조건부 재정의), `maxMinted`(local), `details[_id].debt`(state, 구체 인스턴스), `cf`(local), `price`(local), `details[_id].collateral`(state, 구체 인스턴스), `_id`(param, mapping index), `asset`(state), `_data`(param), `msg.sender`(전역 값), `totalDebt`(local)

**해결됨 (2026-09-09)**: intent 텍스트에 직접 등장하는 리터럴(`800`)은 unique variable로 안 셈으로 확정 — `rq2a_ruleset_current.md` §1에 반영. "Unique relevant program values"는 코드에서 읽어야 하는 값을 세는 것이지 스펙 작성자가 relation에 직접 써넣은 상수는 대상이 아님.

**entities_considered (breadth)**: `accrueDebt(_id)`(같은 컨트랙트, modifier 경유 호출) — step1=yes(이 함수의 accrual 공식이 L248 시점의 ambient `debts`/`details[_id].debt` 값을 결정하고, 그 값이 relation의 좌변 `debts`의 출발점), step2=protocol-specific(Mochi 고유 debt-index accrual), **level=2**. `engine.cssr().update(...)`/`engine.mochiProfile().maxCollateralFactor(...)`/`engine.mochiProfile().creditCap(...)`/`engine.mochiProfile().minimumDebt()`/`engine.nft().ownerOf(...)`/`engine.nft().asset(...)`/`_liquidatable(...)` — 전부 step1=no(이 relation은 이 호출들이 반환하는 "구체적으로 올바른" 값에 의존하지 않음, `_amount`가 어떤 값으로 캡핑되든 `debts`/`increasingDebt`가 그 값으로부터 일관되게 유도된다는 구조적 사실만 필요 — phase_reviews 원본 문서도 이 함수 전체에 대해 "External specification required: No"로 판정했고 그 판단 근거가 이 relation에도 동일하게 적용됨).

**breadth_recount: 2**

**원본 대비 변화**: 이 케이스는 relation 자체가 다르므로(phase_reviews `@Post debts==debts(Entry)+increasingDebt` vs 실제 `@During debts>=increasingDebt+800`) 원본 문서의 RQ2-A 수치(relevant statements 9, unique values 9, breadth 3)와 직접 비교하지 않는다 — 서로 다른 relation에 대한 재도출이라 "변화"라는 개념 자체가 성립하지 않는다. 참고로 원본 문서(`@Post` 버전) 기준 재도출이었다면, `accrueDebt`가 modifier를 통해 `debts`/`details[_id].debt`를 갱신한다는 사실은 이 During 버전과 동일하게 적용되어야 했을 것이나, 원본 문서의 relevant statements 목록(R1의 9개)에는 modifier/`accrueDebt` 호출이 포함되어 있지 않다 — 이는 원본 문서가 "R1-6 zero-baseline 시나리오"를 전제해 `accrueDebt`의 기여를 0으로 가정하고 아예 추적 대상에서 제외했기 때문(R1-3/R1-6 correction 참고)이며, B-rule 재도출은 이런 시나리오 전제를 반영하지 않고 기계적으로 closure를 따라가므로 구조적으로 다른 결과가 나올 수 있음을 참고로 남긴다.

---

## web3bugs_52_H_04 — @Post

**케이스 JSON 확인**: `evaluation/RQ1/cases/web3bugs_52_H_04/web3bugs_52_H_04.json`을 grep한 결과 annotation은 `// @Post result == (sumUSD * (10 ** 18)) / sumNative`, 함수는 `consult(address token)` 하나뿐 — phase_reviews 문서(`First Revision/phase_reviews/08_web3bugs_52_H_04/analysis.md`)의 최종 확정 relation(R1-6)과 정확히 일치한다. 불일치 없음.

**Intent**: `result == (sumUSD * (10 ** 18)) / sumNative`

버그: `consult()`가 마지막 스케일링 단계에서 `10**decimals`가 아니라 raw `decimals()`(예: 18) 값 자체를 곱해서, USD 환산값이 자릿수 단위로(약 10^16배) 축소됨 — VADER/USDV 둘 다 OpenZeppelin 기본 `decimals()=18`을 override 없이 상속하므로, 이 프로토콜 안에서 실제로 호출되는 두 토큰 케이스에 대해서는 `(10**18)`이 정확한(source로 검증된) 상수.

- `target_function`: `consult(address token) public view returns (uint256 result)`, `evaluation/RQ1/target_contracts_original/web3bugs_52_H_04.sol` L115–157 (43 lines, `view`, loop 포함)
- attach: `@Post`(함수 exit), attach line 없음(Post 관례)

**함수 전체**:
```solidity
function consult(address token) public view returns (uint256 result) {
    uint256 pairCount = _pairs.length;                                              // L116
    uint256 sumNative = 0;                                                            // L117
    uint256 sumUSD = 0;                                                               // L118

    for (uint256 i = 0; i < pairCount; i++) {                                        // L120
        PairData memory pairData = _pairs[i];                                        // L121

        if (token == pairData.token0) {                                              // L123
            //
            // TODO - Review:
            //   Verify price1Average is amount of USDV against 1 unit of token1
            //

            sumNative += pairData.price1Average.mul(1).decode144(); // native asset amount   // L129
            if (pairData.price1Average._x != 0) {                                    // L130
                require(sumNative != 0);                                             // L131
            }

            (
                uint80 roundID,
                int256 price,
                ,
                ,
                uint80 answeredInRound
            ) = AggregatorV3Interface(_aggregators[pairData.token1])
                    .latestRoundData();                                              // L134-141

            require(
                answeredInRound >= roundID,
                "TwapOracle::consult: stale chainlink price"
            );                                                                        // L143-146 (무관, 제외)
            require(
                price != 0,
                "TwapOracle::consult: chainlink malfunction"
            );                                                                        // L147-150

            sumUSD += uint256(price) * (10**10);                                     // L152
        }
    }
    require(sumNative != 0, "TwapOracle::consult: Sum of native is zero");           // L155
    result = ((sumUSD * IERC20Metadata(token).decimals()) / sumNative);              // L156 (target)
}
```

**relevant_statements: 14** (원본 문서 11 — 아래 "원본 대비 변화" 참고)
| 라인 | 내용 | category |
|---|---|---|
| 116 | `uint256 pairCount = _pairs.length;` | a |
| 117 | `uint256 sumNative = 0;` | a |
| 118 | `uint256 sumUSD = 0;` | a |
| 120 | `for (uint256 i = 0; i < pairCount; i++)` | b |
| 121 | `PairData memory pairData = _pairs[i];` | a |
| 123 | `if (token == pairData.token0)` | b |
| 129 | `sumNative += pairData.price1Average.mul(1).decode144();` | a |
| 130 | `if (pairData.price1Average._x != 0)` | b (L131을 gate) |
| 131 | `require(sumNative != 0);` | c (require, `sumNative`가 이미 closure — seed 변수 자체) |
| 134–141 | `(roundID, price, , , answeredInRound) = AggregatorV3Interface(_aggregators[pairData.token1]).latestRoundData();` | a |
| 147–150 | `require(price != 0, "TwapOracle::consult: chainlink malfunction");` | c (require, `price`가 이미 closure) |
| 152 | `sumUSD += uint256(price) * (10**10);` | a |
| 155 | `require(sumNative != 0, "TwapOracle::consult: Sum of native is zero");` | c (require, `sumNative` overlap) |
| 156 | target 자체 | target |

**제외 유지**: L143-146 `require(answeredInRound >= roundID, ...)` — `roundID`/`answeredInRound`는 closure 어디에도 없음(같은 튜플 대입문(L134-141)이 `price`도 같이 정의하지만, LHS 공동정의 대상이라고 자동으로 closure에 들어오지 않음 — RHS/조건에서 실제로 참조돼야 편입). 이 require의 condition이 참조하는 두 식별자 모두 closure와 안 겹쳐서 제외 유지(`113_H_05`의 `loan.status` 선례와 동일 논리).

**원본 대비 변화 (relevant_statements: 11 → 14)**: 원본 문서는 L130-131("per-iteration sanity require... does not assign/redefine")과 L147-150("pure boolean gates... assigning nothing")을 "closure가 의존하는 값을 재정의하지 않는다"는 이유로 제외했다. 그러나 현재 B-rule의 require 판정 기준은 "재정의 여부"가 아니라 **"condition이 참조하는 identifier가 이미 closure 안에 있는지"**다(§1) — L131의 condition은 `sumNative != 0`으로 seed 변수 `sumNative`를 직접 참조하고, L147-150의 condition은 `price != 0`으로 이미 closure에 있는 `price`를 직접 참조한다. `112_H_01`의 `require(balances[msg.sender] >= amount, ...)`(재정의 없이 overlap만으로 포함된 선례)와 정확히 같은 패턴이라 재포함, 그 guard인 L130도 (b)로 같이 편입.

**unique_variables (13, 원본 8 — 아래 "원본 대비 변화" 참고)**: `result`(named return, target), `sumUSD`(local), `sumNative`(local), `pairCount`(local), `_pairs`(state array, container — loop-index `i`로 접근, intent에 안 나오므로 container만 셈, §1 확정), `pairData`(local, per-iteration struct copy), `pairData.token0`(struct field), `pairData.token1`(struct field, `_aggregators`의 mapping index), `pairData.price1Average`(struct field), `pairData.price1Average._x`(중첩 필드, L130 condition), `token`(param), `price`(local), `_aggregators[pairData.token1]`(state mapping, index가 identifier이므로 구체적 인스턴스로 셈 — index `pairData.token1`은 이미 별도로 셈)

**원본 대비 변화 (unique_variables: 8 → 13)**: 원본 문서는 `pairData`를 분해하지 않고 하나의 뭉뚱그린 local로만 셌다("locals — sumUSD, sumNative, pairCount, pairData, price"). 그러나 이 문서의 다른 케이스들(`3_H_04`의 `bond.amount`/`bond.yieldQuotientFP`, `29_H_11`의 `trade.amount`/`trade.price`/`trade.side`, `35_H_11`의 `ticks[...].feeGrowthOutside0`/`feeGrowthOutside1`)은 struct-typed local/pointer의 개별 필드 접근을 각각 별도 unique variable로 셌다 — `pairData`(컨테이너에서 뽑아낸 struct-typed local, `bond`와 정확히 같은 구조)도 동일 관례를 적용해 실제로 쓰인 필드(`.token0`, `.token1`, `.price1Average`, `.price1Average._x`)를 개별로 분해해야 일관적이다. `_pairs`(원본에서 누락됐던 컨테이너)도 추가.

**require/revert 재점검**: 위 표에 반영됨 — `consult()`의 require 4개(L131/L143-146/L147-150/L155) 중 3개(L131/L147-150/L155)가 closure-overlap으로 포함, L143-146만 제외.

**entities_considered (breadth)**: `AggregatorV3Interface(...).latestRoundData()` — step1=no(relation은 `sumUSD`를 이미 확정된 opaque 값으로 취급, chainlink의 구체적 반환값/staleness 컨벤션과 무관). `Vader`(`tokens_Vader.sol`)/`USDV`(`tokens_USDV.sol`) — step1=yes(주석된 상수 `10**18`의 타당성 자체가 "이 두 토큰이 `decimals()`를 override 안 한다"는 사실에 의존, 이 사실은 소스를 직접 읽어야만 확인 가능), step2=protocol-specific(이 프로토콜이 `consult`를 호출하는 구체적 토큰 두 개가 무엇인지가 핵심), **level=3**. OpenZeppelin `ERC20.decimals()` 기본값(=18) 자체는 step1=yes지만 generic(라이브러리 컨벤션)이라 case note로만 남기고 breadth엔 미포함(원본 문서와 동일 판정).

**breadth_recount: 3**

---

## web3bugs_52_H_23 — @During

**케이스 JSON 확인**: `evaluation/RQ1/cases/web3bugs_52_H_23/web3bugs_52_H_23.json`을 grep한 결과 annotation은 `// @During _update.arg[2] == reserveForeign - amountSynth`, 함수는 `mintSynth(...)` 하나뿐 — phase_reviews 문서(`First Revision/phase_reviews/28_web3bugs_52_H_23/analysis.md`, R1-6)의 최종 확정 relation과 정확히 일치한다. 불일치 없음.

**Intent**: `_update.arg[2] == reserveForeign - amountSynth` (call-argument 형태, `_update(...)` 호출문 자체의 3번째 인자를 검사)

버그: `mintSynth()`가 `_update()`를 호출할 때 3번째 인자(`reserveForeign`, 새로 persist될 foreign reserve)를 `amountSynth`만큼 차감하지 않고 그대로 넘김 — 같은 `calculateSwap` 출력을 다루는 `swap()`의 관례(native-in 분기에서 `foreignReserve - foreignAmountOut`)와 어긋나, 방출된 Synth 만큼의 foreign-asset 담보가 전혀 예치되지 않음(over-mint).

- `target_function`: `mintSynth(IERC20 foreignAsset, uint256 nativeDeposit, address from, address to) external override nonReentrant supportedToken(foreignAsset) returns (uint256 amountSynth)`, `evaluation/RQ1/target_contracts_original/web3bugs_52_H_23.sol` L126–167 (42 lines)
- `attach_line`: L158 (`_update(` 호출문 시작, 문 전체는 L158–164), rel.pos = (158-126)/(167-126) = 32/41 ≈ 0.78

**관련 modifier** (`supportedToken`, `evaluation/RQ1/target_contracts_original/dependencies/BasePoolV2.sol` L603-610): `_supportedToken(token)`을 호출 — `require(supported[token], "...")`을 담은 private 함수 호출로, `foreignAsset`을 인자로 받지만 아무 값도 정의하지 않는 일반 함수 호출문(require/revert 자체가 아님)이라 closure에 편입되지 않음 — 아래 require/revert 재점검 참고.

**함수 전체**:
```solidity
function mintSynth(
    IERC20 foreignAsset,
    uint256 nativeDeposit,
    address from,
    address to
)
    external
    override
    nonReentrant
    supportedToken(foreignAsset)
    returns (uint256 amountSynth)
{
    nativeAsset.safeTransferFrom(from, address(this), nativeDeposit);        // L138 (무관, 제외)

    ISynth synth = synthFactory.synths(foreignAsset);                        // L140 (무관, 제외)

    if (synth == ISynth(_ZERO_ADDRESS))
        synth = synthFactory.createSynth(
            IERC20Extended(address(foreignAsset))
        );                                                                    // L142-145 (무관, 제외)

    (uint112 reserveNative, uint112 reserveForeign, ) = getReserves(
        foreignAsset
    ); // gas savings                                                        // L147-149

    amountSynth = VaderMath.calculateSwap(
        nativeDeposit,
        reserveNative,
        reserveForeign
    );                                                                        // L151-155

    // TODO: Clarify
    _update(
        foreignAsset,
        reserveNative + nativeDeposit,
        reserveForeign,
        reserveNative,
        reserveForeign
    );                                                                        // L158-164 (target)

    synth.mint(to, amountSynth);                                             // L166 (target 이후, 제외)
}
```

**relevant_statements: 3**
| 라인 | 내용 | category |
|---|---|---|
| 147–149 | `(reserveNative, reserveForeign, ) = getReserves(foreignAsset);` | a |
| 151–155 | `amountSynth = VaderMath.calculateSwap(nativeDeposit, reserveNative, reserveForeign);` | a |
| 158–164 | target 자체(`_update(...)` 호출문) — 자신의 다른 인자(`foreignAsset`/`reserveNative`/`nativeDeposit`)도 전부 이미 closure 안의 값이라 새 identifier 유입 없음 | target |

**require/revert 재점검**: `mintSynth()` 함수 본문 자체에는 require/revert가 없다. `supportedToken(foreignAsset)` modifier가 호출하는 `_supportedToken(token)`(같은 컨트랙트 상속, `BasePoolV2.sol` L575-580)은 내부에 `require(supported[token], ...)`를 담고 있지만, **caller 쪽에서 보이는 statement 자체는 일반 함수 호출문**(require/revert 구문 자체가 아님)이라 closure-overlap 규칙(require/revert 조건식 텍스트에 대한 규칙)이 직접 적용되지 않고, 이 호출은 아무 값도 정의하지 않으므로 "일반 statement는 이론상 revert 가능성만으로 포함 안 함" 규칙에 따라 제외 — `112_H_01`의 `pool.handleLpTokenTransfer(...)` 제외와 같은 논리(정의도 안 하고, require/revert 구문 자체도 아님).

**unique_variables (5)**: `foreignAsset`(param), `nativeDeposit`(param), `reserveNative`(local), `reserveForeign`(local), `amountSynth`(local, named return)

**entities_considered (breadth)**: `getReserves(foreignAsset)`/`VaderMath.calculateSwap(...)` — step1=no(relation은 `reserveForeign`/`amountSynth`를 이미 확정된 opaque 값으로 취급, 두 콜의 구체적 계산 방식과 무관). `_update`(같은 컨트랙트, `BasePoolV2` 상속) — step1=yes(그 2/3번째 파라미터가 실제로 persist되는 reserve라는 정의 자체가 없으면 애초에 `arg[2]`가 왜 disputed value인지 알 수 없음 — relation의 *도출* 자체가 이 정의에 의존), step2=protocol-specific, **level=2**. `swap()`(같은 컨트랙트, `BasePoolV2` 상속) — step1=yes(이 finding엔 리포트의 명시적 patch/recommendation이 없어서, `reserveForeign - amountSynth`라는 RHS 자체가 오직 `swap()`의 native-in 분기 관례에서만 유도됨), step2=protocol-specific, **level=2**.

**breadth_recount: 2**

**원본 대비 변화**: 없음. phase_reviews 문서가 이미 2차 review pass에서 `_update`/`swap()`을 "relation 도출에 필요"라는 이유로 breadth 1→2, additional functions 0→2로 정정했고, relevant statements(3)/unique variables(5)는 처음부터 정확했다 — B-rule 재도출 결과가 정확히 일치.

---

## web3bugs_52_H_34 — @Post

**케이스 JSON 확인**: `evaluation/RQ1/cases/web3bugs_52_H_34/web3bugs_52_H_34.json`을 grep한 결과 annotation은 `// @Post result == 450000000000000000000000`, 함수는 `consult(address token)` — `web3bugs_52_H_04`와 **완전히 동일한 함수**(같은 컨트랙트 `TwapOracle`, 같은 소스, 같은 target statement L156)다. phase_reviews 문서(`First Revision/phase_reviews/09_web3bugs_52_H_34/analysis.md`, R1-6 "Alternative 6, n=2 known-constant")의 최종 확정 relation과 정확히 일치. 불일치 없음.

**Intent**: `result == 450000000000000000000000` (`450000 * 10**18`) — n=2 매칭 페어 시나리오에서 오프라인으로 미리 계산해 넣은 known-constant.

버그: `consult()`가 여러 페어에 걸쳐 "USD 성분 합 / native 성분 합"으로 나눠서 합산하는데, 올바른 계산은 페어별로 "USD 성분 × native 성분"을 먼저 곱하고 그 곱을 합산해야 함(나눗셈이 아니라 곱셈) — `52_H_04`(같은 함수의 다른 버그, decimals 스케일링 factor)와는 **다른 버그, 다른 relation**이지만 같은 target statement L156에 attach된다.

- `target_function`: `consult(address token) public view returns (uint256 result)`, `evaluation/RQ1/target_contracts_original/web3bugs_52_H_34.sol` L115–157 (43 lines, `view`, loop 포함) — 소스는 `52_H_04`와 바이트 단위로 동일
- attach: `@Post`(함수 exit), attach line 없음(Post 관례)

**함수 전체**: `web3bugs_52_H_04` 항목과 완전히 동일한 소스이므로 재게재하지 않고 그대로 참조(같은 파일, 같은 L115-157). 핵심 target statement만 다시 인용:
```solidity
require(sumNative != 0, "TwapOracle::consult: Sum of native is zero");   // L155
result = ((sumUSD * IERC20Metadata(token).decimals()) / sumNative);      // L156 (target)
```

**relevant_statements: 14** (원본 문서 9 — 아래 "원본 대비 변화" 참고, `52_H_04`와 완전히 동일한 목록)

target statement(L156)가 `52_H_04`와 완전히 같은 statement(`result = ((sumUSD * IERC20Metadata(token).decimals()) / sumNative);`)이므로, closure algorithm이 추적하는 relevant statements 목록도 `52_H_04`와 **동일**하다 — relation의 RHS가 리터럴(`450000...`)이든 식(`(sumUSD*(10**18))/sumNative`)이든, closure는 target statement 자신의 RHS(`sumUSD`/`decimals()`/`sumNative`)를 relation 텍스트와 무관하게 추적하기 때문(진행 현황 표의 "target statement 자신의 RHS에만 등장하고 relation 텍스트에는 없는 식별자도 closure에 편입됨" 패턴, `31_H_01`/`59_H_04` 선례와 동일 — 여기선 한 단계 더 나아가 relation 텍스트에 **아예 아무 식별자도 없어도**(bare literal) target statement 자신의 RHS 추적은 그대로 적용됨을 보여주는 사례).

| 라인 | 내용 | category |
|---|---|---|
| 116 | `uint256 pairCount = _pairs.length;` | a |
| 117 | `uint256 sumNative = 0;` | a |
| 118 | `uint256 sumUSD = 0;` | a |
| 120 | `for (uint256 i = 0; i < pairCount; i++)` | b |
| 121 | `PairData memory pairData = _pairs[i];` | a |
| 123 | `if (token == pairData.token0)` | b |
| 129 | `sumNative += pairData.price1Average.mul(1).decode144();` | a |
| 130 | `if (pairData.price1Average._x != 0)` | b |
| 131 | `require(sumNative != 0);` | c (require, `sumNative` overlap) |
| 134–141 | `(roundID, price, , , answeredInRound) = AggregatorV3Interface(_aggregators[pairData.token1]).latestRoundData();` | a |
| 147–150 | `require(price != 0, "TwapOracle::consult: chainlink malfunction");` | c (require, `price` overlap) |
| 152 | `sumUSD += uint256(price) * (10**10);` | a |
| 155 | `require(sumNative != 0, "TwapOracle::consult: Sum of native is zero");` | c (require, `sumNative` overlap) |
| 156 | target 자체 | target |

**원본 대비 변화 (relevant_statements: 9 → 14)**: 원본 문서는 "선택된 relation(`result == 450000...`)이 `price`/`sumUSD`를 텍스트에 직접 참조하지 않으므로, `latestRoundData()`(L134-141)와 그 require 2개는 Step 1(load-bearing) 테스트를 통과하지 못해 제외"라는 논리를 폈다. 이건 **breadth(§2)의 Step1/Step2 판정을 relevant-statements(§1)의 closure 판정에 혼용한 것**(진행 현황 표에 이미 기록된 오류 패턴)이다 — closure algorithm은 target statement 자신의 RHS를 relation 텍스트가 그 식별자를 담고 있는지와 무관하게 추적하며(§1 "target statement 자신도 relevant statement에 포함... 그 정의문의 RHS에 나오는 모든 identifier를 worklist에 추가"), `52_H_04`(완전히 동일한 target statement, 다른 relation 텍스트)에서 이미 이 전체 체인(L130/131/134-141/147-150 포함 14개)이 재도출됐다 — 같은 statement에 대해 relation 텍스트만 다르다고 closure 결과가 달라질 이유가 없다.

**require/revert 재점검**: `52_H_04`와 동일 — L131/L147-150/L155 포함(overlap), L143-146만 제외(overlap 없음).

**unique_variables (13, 원본 8 — 아래 "원본 대비 변화" 참고, 리터럴 `450000000000000000000000`은 §1 확정 규칙에 따라 미포함)**: `result`(named return, target), `sumUSD`(local), `sumNative`(local), `pairCount`(local), `_pairs`(state array, container), `pairData`(local), `pairData.token0`(struct field), `pairData.token1`(struct field, mapping index), `pairData.price1Average`(struct field), `pairData.price1Average._x`(중첩 필드), `token`(param), `price`(local), `_aggregators[pairData.token1]`(state mapping 인스턴스)

**원본 대비 변화 (unique_variables: 8 → 13)**: `52_H_04`와 동일한 이유 — `pairData`를 분해하지 않은 원본 관행을, 이 문서의 다른 케이스(`3_H_04`/`29_H_11`/`35_H_11`)가 struct-typed local의 필드를 개별로 세는 관례에 맞춰 재적용.

**entities_considered (breadth)**: `AggregatorV3Interface(...).latestRoundData()` — step1=no(relation은 이제 텍스트에 `price`/`sumUSD`를 아예 담지 않는 bare literal이라, 이 콜의 구체적 반환값과 무관 — 원본 문서 판정과 동일). `Vader`(`tokens_Vader.sol`)/`USDV`(`tokens_USDV.sol`) — **step1=yes(원본 문서 재검토로 정정)**: R1-3/R1-6 스스로 "이 known-constant rescue는 `52_H_04`와 동일한 메커니즘"이라고 명시하는데, `52_H_04`에서는 바로 이 사실(Vader/USDV가 `decimals()`를 override 안 함)이 breadth=3(step1=yes, protocol-specific)의 근거였다 — 이 케이스의 `450000e18` 상수도 똑같이 `decimals=18` 가정(R1-3 Alternative 6의 유도식 `Σ priceUSD_i·decimals·priceNative_i`) 위에서 오프라인 계산됐으므로, 그 가정의 타당성이 relation의 soundness(리포트가 의도한 값과 실제로 일치하는지)에 동일하게 의존한다. 원본 문서는 이를 "generic ERC-20 관례일 뿐"이라며 case note로만 남기고 breadth에서 뺐지만(§2 Step1: no로 판정), `52_H_04`의 판정 기준(Step1=yes, cross-contract 확인이 실제로 필요했음)과 모순된다 — 동일 케이스군 안에서 일관성을 맞추기 위해 breadth를 정정한다. step2=protocol-specific, **level=3**.

**breadth_recount: 3 (원본 문서 1 — 위 근거로 정정)**

---

## web3bugs_62_H_03 — @Post

**케이스 JSON 확인**: `evaluation/RQ1/cases/web3bugs_62_H_03/web3bugs_62_H_03.json`을 grep한 결과 annotation은 `// @Post rewardTokenAmount == rewardTokenAmount(Entry) - rewardAmt`, 함수는 `claimReward()` 하나뿐 — phase_reviews 문서(`First Revision/phase_reviews/24_web3bugs_62_H_03/analysis.md`, R1-6)의 최종 확정 relation과 정확히 일치한다. 불일치 없음.

**Intent**: `rewardTokenAmount == rewardTokenAmount(Entry) - rewardAmt`

버그: "missing state update" 유형 — `rewardTokenAmount`(전역 reward 원장)는 `fundStream()`에서만 증가하고, 실제로 reward를 지급하는 `claimReward()`에서는 한 번도 감소하지 않음 — `recoverTokens()`의 excess 계산이 영구히 어긋남.

- `target_function`: `claimReward() public lock`, `evaluation/RQ1/target_contracts_original/web3bugs_62_H_03.sol` L555–578 (24 lines, require/revert 2개, 루프 없음)
- attach: `@Post`(함수 exit), attach line 없음(Post 관례) — `rewardTokenAmount`를 쓰는 statement가 함수 안에 아예 없음(missing-update 패턴)

**함수 전체**:
```solidity
function claimReward() public lock {
    require(block.timestamp > endRewardLock, "lock");                       // L556

    TokenStream storage ts = tokensNotYetStreamed[msg.sender];              // L558
    // accumulate reward per token info
    cumulativeRewardPerToken = rewardPerToken();                            // L560

    // update user rewards
    ts.rewards = earned(ts, cumulativeRewardPerToken);                      // L563
    // update users last cumulative reward per token
    ts.lastCumulativeRewardPerToken = cumulativeRewardPerToken;             // L565 (무관, 제외)

    lastUpdate = lastApplicableTime();                                      // L567 (무관, 제외)

    uint256 rewardAmt = ts.rewards;                                         // L569
    ts.rewards = 0;                                                         // L570 (무관, 제외)

    require(rewardAmt > 0, "amt");                                         // L572

    // transfer the tokens
    ERC20(rewardToken).safeTransfer(msg.sender, rewardAmt);                // L575

    emit RewardsClaimed(msg.sender, rewardAmt);                            // L577 (무관, 제외)
}
```

**relevant_statements: 6** (원본 문서 3 — 아래 "원본 대비 변화" 참고)
| 라인 | 내용 | category |
|---|---|---|
| 558 | `TokenStream storage ts = tokensNotYetStreamed[msg.sender];` | a — `ts.rewards`(L569의 reaching def인 L563)에 도달하기 위한 storage pointer 정의 |
| 560 | `cumulativeRewardPerToken = rewardPerToken();` | a — L563의 RHS 피연산자 |
| 563 | `ts.rewards = earned(ts, cumulativeRewardPerToken);` | a — `ts.rewards`(L569이 읽는 값)의 실제 reaching definition |
| 569 | `uint256 rewardAmt = ts.rewards;` | a — relation의 직접 피연산자 `rewardAmt`의 reaching definition |
| 572 | `require(rewardAmt > 0, "amt");` | c (require, `rewardAmt`가 이미 closure — seed 변수 자체) |
| 575 | `ERC20(rewardToken).safeTransfer(msg.sender, rewardAmt);` | c — independent constraint: relation의 감산 대상이 `rewardAmt`(다른 값이 아니라)라는 사실 자체가, 실제로 `rewardAmt`가 밖으로 나간다는 이 statement에 근거함 (phase_reviews 문서의 2차 review pass가 이미 같은 논증으로 재포함) |

**원본 대비 변화 (relevant_statements: 3 → 6)**: 원본 문서는 L560/L563(`cumulativeRewardPerToken`/`ts.rewards`를 채우는 accumulator 시퀀스)을 "relation은 `rewardAmt`가 어떻게 계산됐는지와 무관하다"는 이유(Step 1 load-bearing 테스트)로 통째로 제외했다. 그러나 `rq2a_ruleset_current.md` §1은 opaque-operand 정지 규칙을 명시적으로 폐기했고, L569이 읽는 `ts.rewards`의 실제 reaching definition은 (narrative 근거가 아니라) L563 그 자체다 — 이는 breadth(§2)의 Step1/Step2 판정(다른 함수의 구체적 로직이 relation의 *타당성*에 필요한가)과 relevant-statements(§1)의 closure 판정(이 값이 함수 안에서 실제로 어디서 쓰였는가)을 혼동한 것으로, 이미 진행 현황 표에 기록된 오류 패턴(`59_H_04`의 `auctionAverageLookback`, `31_H_01`의 `totalCVXBalance` 선례)과 정확히 같다. `rewardPerToken()`/`earned()` 콜 자체는 atomic(콜리 내부는 안 들어감)이지만, **그 콜을 담은 statement 자신은 여전히 relevant statement**다 — 이건 좋은 대조 사례: closure(§1)는 L558/L560/L563을 포함시키지만, breadth(§2)는 여전히 `earned`/`rewardPerToken`을 "relation의 타당성과 무관"이라 정확히 배제한다(아래 breadth 참고) — 두 축이 서로 다른 답을 내는 걸 명확히 보여준다. `require(rewardAmt > 0, "amt")`(L572)도 원본 문서가 "재정의하지 않는다"는 이유로 제외했지만, 현재 규칙은 재정의 여부가 아니라 condition의 identifier가 closure와 겹치는지만 본다 — `rewardAmt`는 seed 변수 자체이므로 포함(`52_H_04`/`52_H_34`의 require 재포함과 동일 논리).

**require/revert 재점검**: L556(`require(block.timestamp > endRewardLock, "lock")`) — `block.timestamp`/`endRewardLock` 둘 다 closure와 안 겹쳐서 제외 유지. L572는 위에서 포함으로 정정.

**unique_variables (8, 원본 7)**: `rewardTokenAmount`(state, target — `(Entry)`로만 참조, ambient 값은 함수 안에서 한 번도 안 쓰임), `rewardAmt`(local), `ts.rewards`(state, struct field), `ts`(local, storage pointer), `tokensNotYetStreamed`(state mapping, container), `msg.sender`(전역 값, mapping key 겸 transfer recipient), `rewardToken`(state, L575 인자), `cumulativeRewardPerToken`(state — L558/L560/L563 재포함에 따라 추가된 새 unique variable)

**원본 대비 변화 (unique_variables: 7 → 8)**: L560/L563 재포함에 따라 그 RHS/LHS에 나오는 `cumulativeRewardPerToken`이 새로 편입. `earned(ts, cumulativeRewardPerToken)`/`rewardPerToken()`의 다른 인자는 이미 추적 중인 값(`ts`)이거나 인자 없음(`rewardPerToken()`)이라 추가 unique variable 없음.

**entities_considered (breadth)**: `earned()`/`rewardPerToken()`/`lastApplicableTime()`(같은 컨트랙트) — step1=no(이 relation은 `rewardAmt`가 정확히 얼마인지와 무관하게 "그 값만큼 `rewardTokenAmount`가 감소해야 한다"는 것만 요구 — 이 콜들의 구체적 accrual 공식이 바뀌어도 relation의 타당성 자체는 그대로. relevant-statements(§1)에 L560/L563이 포함된 것과 무관하게, breadth(§2)의 Step1 판정은 원본 문서와 동일하게 No). `SafeTransferLib.safeTransfer`의 내부 구현 — step1=no(콜 사이트의 인자가 `rewardAmt`라는 사실만 필요, 라이브러리 내부 매커니즘과 무관). `fundStream()`/`claimDepositTokens()`(같은 컨트랙트의 대응 패턴) — corroborating일 뿐 load-bearing 아님(원본 문서가 이미 명시적으로 판정, `83_H_01`의 pool-0 선례와 같은 구분).

**breadth_recount: 1**

**원본 대비 변화 요약**: relevant statements 3→6, unique variables 7→8로 정정(closure를 mechanicaly 재적용한 결과), breadth는 1로 변화 없음(§1/§2가 서로 다른 축이라는 걸 보여주는 좋은 사례) — During/Post 선택, relation 형태, Value/Algorithm 분류(Algorithm-level, absent state update)는 원본과 동일.

---

## web3bugs_62_H_10 — @Post

**케이스 JSON 확인**: `evaluation/RQ1/cases/web3bugs_62_H_10/web3bugs_62_H_10.json`을 grep한 결과 annotation은 `// @Post (depositTokenAmount - redeemedDepositTokens) == (depositTokenAmount(Entry) - redeemedDepositTokens(Entry)) - amount`, 함수는 `creatorClaimSoldTokens(address destination)` 하나뿐 — phase_reviews 문서(`First Revision/phase_reviews/25_web3bugs_62_H_10/analysis.md`, R1-6)의 최종 확정 relation과 정확히 일치한다. 불일치 없음.

**Intent**: `(depositTokenAmount - redeemedDepositTokens) == (depositTokenAmount(Entry) - redeemedDepositTokens(Entry)) - amount`

버그: "missing state update" 유형(62_H_03과 같은 패턴, 다른 컨트랙트 함수) — `creatorClaimSoldTokens()`가 `depositTokenAmount` 전부를 판매자에게 이체하면서도, "아직 갚아야 할 양"을 추적하는 `depositTokenAmount`/`redeemedDepositTokens` 어느 쪽도 갱신하지 않음 — `recoverTokens()`의 excess 계산이 영구히 어긋남(revert 또는 과소 계산).

- `target_function`: `creatorClaimSoldTokens(address destination) public lock`, `evaluation/RQ1/target_contracts_original/web3bugs_62_H_10.sol` L583–600 (18 lines, require 4개, 루프 없음)
- attach: `@Post`(함수 exit), attach line 없음(Post 관례) — `redeemedDepositTokens`를 쓰는 statement가 함수 안에 아예 없음(missing-update 패턴)

**함수 전체**:
```solidity
function creatorClaimSoldTokens(address destination) public lock {
    // can only claim when its a sale
    require(isSale, "!sale");                                        // L585 (무관, 제외)

    // only can claim once
    require(!claimedDepositTokens, "claimed");                        // L588 (무관, 제외)
    // creator is claiming
    require(msg.sender == streamCreator, "!creator");                 // L590 (무관, 제외)
    // stream ended
    require(block.timestamp >= endStream, "stream");                  // L592 (무관, 제외)

    uint112 amount = depositTokenAmount;                              // L594
    claimedDepositTokens = true;                                       // L595 (무관, 제외)

    ERC20(depositToken).safeTransfer(destination, amount);            // L597

    emit SoldTokensClaimed(destination, amount);                       // L599 (무관, 제외)
}
```

**relevant_statements: 2** (원본 문서 2 — 완전히 일치, 아래 참고)
| 라인 | 내용 | category |
|---|---|---|
| 594 | `uint112 amount = depositTokenAmount;` | a — relation의 `amount` 피연산자의 reaching definition. `depositTokenAmount`(ambient/Exit) 자체는 이 함수 안에서 한 번도 안 쓰이므로 자연 종료점 |
| 597 | `ERC20(depositToken).safeTransfer(destination, amount);` | c — independent constraint: relation이 감산하는 게 바로 `amount`(다른 값이 아니라)라는 사실이, 실제로 `amount`가 밖으로 나간다는 이 statement에 근거함(62_H_03의 동일 패턴과 정확히 같은 논증) |

`recoverTokens()`의 excess 공식은 **같은 함수 안의 statement가 아니므로** relevant-statements(§1) closure에는 안 들어가고(closure는 target 함수 자신의 statement만 추적), breadth(§2)에서만 다뤄짐 — 아래 참고.

**require/revert 재점검**: L585/L588/L590/L592 4개 전부 — 각각 `isSale`/`claimedDepositTokens`/`msg.sender`·`streamCreator`/`block.timestamp`·`endStream`만 참조, closure(`depositTokenAmount`/`redeemedDepositTokens`/`amount`/`depositToken`/`destination`) 어느 것과도 안 겹쳐서 전부 제외 유지.

**unique_variables (5, 원본 5 — 완전히 일치)**: `depositTokenAmount`(state, target — Entry/Exit 둘 다), `redeemedDepositTokens`(state, target — Entry/Exit 둘 다, 이 함수 안에서 전혀 안 쓰임), `amount`(local), `depositToken`(state, L597의 call receiver), `destination`(param, L597의 인자)

**entities_considered (breadth)**: `ERC20(...).safeTransfer`의 내부 구현 — step1=no(콜 사이트의 인자가 `amount`라는 사실만 필요). `recoverTokens()`(같은 컨트랙트) — step1=yes(그 excess 공식이 정확히 `depositTokenAmount - redeemedDepositTokens`라는 **결합된** 값을 쓴다는 사실이, 이 relation이 왜 두 변수의 차 전체를 타깃으로 삼는지를 결정 — `recoverTokens`의 공식이 바뀌면 selected relation 자체가 바뀌어야 함), step2=protocol-specific(같은 컨트랙트의 회계 로직), **level=2**. `claimDepositTokens()`(같은 컨트랙트) — corroborating일 뿐(시나리오 `redeemedDepositTokens(Entry)==0` 증명과 Algorithm-level 분류 근거로만 쓰임, relation의 일반형 자체는 `redeemedDepositTokens(Entry)`가 어떤 값이든 성립) — load-bearing 아님, 미포함.

**breadth_recount: 2**

**원본 대비 변화**: 없음. relevant statements(2)/unique variables(5)/breadth(2) 모두 phase_reviews 문서의 (3차 review pass로 정정된) 최종 수치와 정확히 일치 — `62_H_03`과 달리 이 케이스는 "missing accumulator chain"이 없어(`amount`가 단순히 `depositTokenAmount`를 그대로 복사) closure 재도출이 원본과 같은 결과를 낸다.

---

## web3bugs_65_H_01 — @Post

**케이스 JSON 확인**: `evaluation/RQ1/cases/web3bugs_65_H_01/web3bugs_65_H_01.json`을 grep한 결과 annotation은 `// @Post lastFee == block.timestamp`, 함수는 `handleFees(uint256 startSupply)` 하나뿐 — phase_reviews 문서(`First Revision/phase_reviews/26_web3bugs_65_H_01/analysis.md`, R1-6)의 최종 확정 relation과 정확히 일치한다. 불일치 없음.

**Intent**: `lastFee == block.timestamp`

버그: "missing state update" 유형(3-way if/else-if/else 중 한 분기만) — `handleFees()`의 `else if (startSupply == 0) { return; }` 분기가 다른 두 분기(진입 최초 호출, 정상 수수료 계산)와 달리 `lastFee`를 `block.timestamp`로 갱신하지 않고 그냥 반환 — 다음 호출의 `timeDiff` 계산이 죽어있던 기간까지 포함해 과다 계산됨.

- `target_function`: `handleFees(uint256 startSupply) private`, `evaluation/RQ1/target_contracts_original/web3bugs_65_H_01.sol` L133–153 (21 lines, 루프 없음)
- attach: `@Post`(함수 exit), attach line 없음(Post 관례) — `else if (startSupply == 0)` 분기 안, `return;` 직후 텍스트 위치

**함수 전체**:
```solidity
function handleFees(uint256 startSupply) private {
    if (lastFee == 0) {                                             // L134
        lastFee = block.timestamp;                                  // L135 (무관, 제외 — target과 mutually exclusive 분기)
    } else if (startSupply == 0) {                                  // L136
        return;                                                     // L137 (target)
    } else {
        uint256 timeDiff = (block.timestamp - lastFee);             // L139 (무관, 제외)
        uint256 feePct = timeDiff * licenseFee / ONE_YEAR;         // L140 (무관, 제외)
        uint256 fee = startSupply * feePct / (BASE - feePct);       // L141 (무관, 제외)


        _mint(publisher, fee * (BASE - factory.ownerSplit()) / BASE);   // L144 (무관, 제외)
        _mint(Ownable(address(factory)).owner(), fee * factory.ownerSplit() / BASE); // L145 (무관, 제외)
        lastFee = block.timestamp;                                  // L146 (무관, 제외 — target과 mutually exclusive 분기)

        uint256 newIbRatio = ibRatio * startSupply / totalSupply(); // L148 (무관, 제외)
        ibRatio = newIbRatio;                                        // L149 (무관, 제외)

        emit NewIBRatio(ibRatio);                                    // L151 (무관, 제외)
    }
}
```

**relevant_statements: 3** (원본 문서 1 — 아래 "원본 대비 변화" 참고)
| 라인 | 내용 | category |
|---|---|---|
| 134 | `if (lastFee == 0)` | b — target 분기(else-if)에 도달하려면 이 조건이 거짓이어야 함, 구조적 nesting gate |
| 136 | `else if (startSupply == 0)` | b — target 자신을 직접 gate하는 조건 |
| 137 | `return;` (target) | target |

**원본 대비 변화 (relevant_statements: 1 → 3)**: 원본 문서는 L134(`if (lastFee == 0)`)를 "pure reachability gate, relation이 읽는 값을 재정의하지 않는다"는 이유로 제외했다(그리고 L136/L137을 하나로 합쳐 셌다). 그러나 이 배제 논증은 **require/revert 전용 overlap 테스트**(`rq2a_ruleset_current.md` §1, "require의 condition이 closure와 겹치는 경우에만 포함")를 **if/for 조건에 잘못 적용한 것**이다 — 규칙 원문은 명시적으로 "if/for 조건은 기존 region_condition_map(구조적 nesting) 방식을 그대로 유지 — 이 규칙(overlap 테스트)은 require/revert에만 추가로 적용"이라고 선을 긋는다. 즉 if/for 조건은 재정의 여부와 무관하게, target을 구조적으로 감싸기만 하면 무조건 (b)로 포함된다 — `16_H_04`의 `if (trade.side == Perpetuals.Side.Long)`(L185, target을 구조적으로 gate, 재정의 여부와 무관하게 포함)와 정확히 같은 패턴. L134도 target 분기(`else if`)에 도달하기 위한 필수 구조적 조건이므로 포함, L136도 별도 행으로 분리.

**require/revert 재점검**: `handleFees()`에는 require/revert가 없음(순수 if/else-if/else 3분기).

**unique_variables (3, 원본 3 — 변화 없음)**: `lastFee`(state, target), `block.timestamp`(전역 값), `startSupply`(param, L136 조건에 등장) — L134가 새로 포함됐지만 그 조건은 `lastFee`(이미 seed)만 참조해서 새 unique variable 없음.

**entities_considered (breadth)**: 이 함수 안에서 전부 완결 — 다른 함수/컨트랙트 참조 없음(branch 1/3의 자체 로직은 corroborating일 뿐, relation의 타당성 자체는 그 값들과 무관 — 원본 문서와 동일 판정).

**breadth_recount: 1**

**원본 대비 변화 요약**: relevant statements 1→3으로 정정(if 조건의 구조적 nesting 포함 규칙을 require-전용 overlap 규칙과 혼동한 것을 바로잡음), unique variables(3)/breadth(1)는 변화 없음 — During/Post 선택, relation 형태(exact equality), Algorithm-level 분류는 원본과 동일.

---

## web3bugs_70_H_04 — @Post (multi-member, 2 clauses)

**케이스 JSON 확인**: `evaluation/RQ1/cases/web3bugs_70_H_04/web3bugs_70_H_04.json`을 grep한 결과 두 개의 `@Post` annotation이 확인된다 — `totalLiquidityWeight[0] == totalLiquidityWeight[0](Entry)`(member A)와 `pastLiquidityWeights[0] == twapData[address(vaderPairs[0])].pastLiquidityEvaluation`(member B), 함수는 `syncVaderPrice()` 하나뿐. phase_reviews 문서(`First Revision/phase_reviews/12_web3bugs_70_H_04/analysis.md`, R1-6, review로 확정된 combined target set)와 정확히 일치. 불일치 없음.

**Intent**:
- Member A: `totalLiquidityWeight[0] == totalLiquidityWeight[0](Entry)`
- Member B: `pastLiquidityWeights[0] == twapData[address(vaderPairs[0])].pastLiquidityEvaluation`

버그: `syncVaderPrice()`가 각 페어를 순회하며 update window가 안 지났으면 `continue`로 건너뛰는데, skip된 페어는 "이전 값을 그대로 이월"해야 하는데도 `pastLiquidityWeights[i]`/`_totalLiquidityWeight` 어느 쪽에도 기여하지 않음(0으로 취급) — 전부 skip되면 영구 상태(`totalLiquidityWeight`)가 0으로 리셋됨.

- `target_function`: `syncVaderPrice() public override returns (uint256[] memory pastLiquidityWeights, uint256 pastTotalLiquidityWeight)`, `evaluation/RQ1/target_contracts_original/web3bugs_70_H_04.sol` L113–148 (36 lines)
- attach: `@Post`(함수 exit), attach line 없음(Post 관례) — 둘 다 L147 직후 텍스트 위치

**함수 전체**:
```solidity
function syncVaderPrice()
    public
    override
    returns (
        uint256[] memory pastLiquidityWeights,
        uint256 pastTotalLiquidityWeight
    )
{
    uint256 _totalLiquidityWeight;                                            // L121
    uint256 totalPairs = vaderPairs.length;                                   // L122
    pastLiquidityWeights = new uint256[](totalPairs);                         // L123
    pastTotalLiquidityWeight = totalLiquidityWeight[uint256(Paths.VADER)];    // L124 (무관, 제외 — 루프 이전 스냅샷, 두 relation 어느 쪽도 안 씀)

    for (uint256 i; i < totalPairs; ++i) {                                    // L126
        IUniswapV2Pair pair = vaderPairs[i];                                  // L127
        ExchangePair storage pairData = twapData[address(pair)];             // L128
        uint256 timeElapsed = block.timestamp - pairData.lastMeasurement;    // L129

        if (timeElapsed < pairData.updatePeriod) continue;                    // L131

        uint256 pastLiquidityEvaluation = pairData.pastLiquidityEvaluation;  // L133
        uint256 currentLiquidityEvaluation = _updateVaderPrice(
            pair,
            pairData,
            timeElapsed
        );                                                                    // L134-138

        pastLiquidityWeights[i] = pastLiquidityEvaluation;                    // L140

        pairData.pastLiquidityEvaluation = currentLiquidityEvaluation;        // L142

        _totalLiquidityWeight += currentLiquidityEvaluation;                  // L144
    }

    totalLiquidityWeight[uint256(Paths.VADER)] = _totalLiquidityWeight;       // L147 (target, member A)
}
```

**relevant_statements: 14** (원본 문서 11 — 아래 "원본 대비 변화" 참고)
| 라인 | 내용 | category |
|---|---|---|
| 121 | `uint256 _totalLiquidityWeight;` | a |
| 122 | `uint256 totalPairs = vaderPairs.length;` | a |
| 123 | `pastLiquidityWeights = new uint256[](totalPairs);` | a (member B의 배열 초기값) |
| 126 | `for (uint256 i; i < totalPairs; ++i)` | b |
| 127 | `IUniswapV2Pair pair = vaderPairs[i];` | a |
| 128 | `ExchangePair storage pairData = twapData[address(pair)];` | a |
| 129 | `uint256 timeElapsed = block.timestamp - pairData.lastMeasurement;` | a |
| 131 | `if (timeElapsed < pairData.updatePeriod) continue;` | b — L140/L142/L144(update 분기) 전체를 gate |
| 133 | `uint256 pastLiquidityEvaluation = pairData.pastLiquidityEvaluation;` | a |
| 134–138 | `uint256 currentLiquidityEvaluation = _updateVaderPrice(pair, pairData, timeElapsed);` | a — L144의 RHS `currentLiquidityEvaluation`의 reaching definition(콜 자체는 atomic) |
| 140 | `pastLiquidityWeights[i] = pastLiquidityEvaluation;` | a (member B target 겸용) |
| 142 | `pairData.pastLiquidityEvaluation = currentLiquidityEvaluation;` | a — `pairData`가 L128에서 `twapData[address(pair)]`의 별칭으로 정의됐으므로, 이 대입은 relation B의 RHS `twapData[address(vaderPairs[0])].pastLiquidityEvaluation`이 loop 종료 후 가질 수 있는 또 다른 reaching definition(update 분기를 탄 경우) — L144가 member A를 위해 포함된 것과 정확히 같은 논리 |
| 144 | `_totalLiquidityWeight += currentLiquidityEvaluation;` | a (member A target의 RHS 피연산자) |
| 147 | target 자체(member A) | target |

**원본 대비 변화 (relevant_statements: 11 → 14)**: 두 가지 정정.
1. **L133/L140을 분리 카운트**: 원본 문서는 L133(`pastLiquidityEvaluation = pairData.pastLiquidityEvaluation;`)을 "L140에 번들로 포함, 별도 카운트 안 함"이라 명시했다. 이 프로젝트의 다른 케이스(예: `42_H_01`)들은 이런 체인을 항상 개별 행으로 센다 — 일관성을 위해 분리(+1, 원본이 이미 서술적으로는 인정한 statement라 실질적으로 "새로 발견"은 아니고 표기 방식 정정).
2. **L134-138(`_updateVaderPrice` 콜)과 L142(`pairData.pastLiquidityEvaluation = ...`) 재포함**: 원본 문서는 L144(`_totalLiquidityWeight += currentLiquidityEvaluation;`)를 member A를 위해 이미 포함시켰으면서도, 그 RHS `currentLiquidityEvaluation`의 실제 reaching definition인 L134-138은 추적하지 않았다("그 자신의 algebra는 relation에 대입되지 않는다"는 이유로) — 이건 opaque-operand 정지 규칙(폐기됨)을 다시 적용한 것과 같은 오류로, L144가 이미 closure에 들어온 이상 그 RHS 식별자도 worklist에 들어가야 한다(§1). 같은 논리로, member B의 relation이 직접 참조하는 `twapData[address(vaderPairs[0])].pastLiquidityEvaluation`도, `pairData`가 L128에서 바로 그 mapping expression의 별칭으로 정의된 이상, L142(같은 별칭을 통한 대입)가 update-분기를 탔을 때의 또 다른 reaching definition이 된다 — L144를 member A에 포함시킨 것과 완전히 대칭적인 논리이므로 함께 포함(+2).

**require/revert 재점검**: `syncVaderPrice()`에는 require/revert가 없음(확인 완료).

**unique_variables (13, 원본 10)**: `totalLiquidityWeight`(state array, target — index `uint256(Paths.VADER)`가 annotation에서 literal `0`으로 대체됨, literal index이므로 container만 셈), `_totalLiquidityWeight`(local), `pastLiquidityWeights`(named return array, target B — literal index), `totalPairs`(local), `vaderPairs`(state array, container — loop-index `i` 접근, intent에 안 나오므로 container만, §1 확정), `pair`(local), `pairData`(local, storage pointer 별칭 — `62_H_03`의 `ts`/`3_H_04`의 `bond` 선례와 동일하게 별도로 셈, 원본은 누락), `twapData[address(pair)].lastMeasurement`(state struct field), `twapData[address(pair)].updatePeriod`(state struct field), `pastLiquidityEvaluation`(local, L133 — 원본은 이 local을 field 표기에 흡수시켰으나 별도 값으로 셈), `twapData[address(pair)].pastLiquidityEvaluation`(state struct field — L133의 RHS 겸 member B relation의 RHS 표현), `currentLiquidityEvaluation`(local, L134-138/L142/L144 재포함으로 새로 편입), `timeElapsed`(local)

**원본 대비 변화 (unique_variables: 10 → 13)**: `pairData`(storage pointer 별칭 자체를 별도 값으로 셈 — 이미 이 문서의 `62_H_03`/`62_H_10`이 `ts`를 그렇게 다뤘음), `pastLiquidityEvaluation`(local, field-read 결과 값 자체와 별개로 셈), `currentLiquidityEvaluation`(위 relevant-statements 정정에 따라 편입) 세 개 추가.

**entities_considered (breadth)**: `_updateVaderPrice`(같은 컨트랙트) — step1=no(이 relation들은 skip 분기만 검사하며, `_updateVaderPrice`가 계산하는 구체적 값과 무관 — closure §1에 콜 사이트가 포함된 것과 무관하게 breadth §2의 Step1 판정은 독립적으로 No, `62_H_03`의 `earned`/`rewardPerToken` 선례와 같은 대조). `_addVaderPair` — step1=no(시나리오 구성을 위해서만 읽음, relation 자체의 타당성과 무관, 원본 문서와 동일 판정).

**breadth_recount: 1**

**원본 대비 변화 요약**: relevant statements 11→14, unique variables 10→13으로 정정(closure를 mechanically 재적용 + storage-pointer 별칭 관례 일관성 적용), breadth는 1로 변화 없음. During/Post 선택, relation 형태(두 멤버 모두 exact equality), Algorithm-level 분류, Quantified property instantiated 판정(A=No/B=Yes)은 원본과 동일.

---

## web3bugs_70_H_05 — @Post

**케이스 JSON 확인**: `evaluation/RQ1/cases/web3bugs_70_H_05/web3bugs_70_H_05.json`을 grep한 결과 annotation은 `// @Post returnExpression == (totalUSD * (10 ** 10) * (10 ** 18)) / totalUSDV`, 함수는 `_calculateUSDVPrice(uint256[] memory liquidityWeights, uint256 totalUSDVLiquidityWeight)` 하나뿐 — phase_reviews 문서(`First Revision/phase_reviews/13_web3bugs_70_H_05/analysis.md`, R1-6)의 최종 확정 relation과 정확히 일치한다. 불일치 없음. (`70_H_04`의 자매 케이스지만 같은 컨트랙트의 다른 함수, 다른 버그.)

**Intent**: `returnExpression == (totalUSD * (10 ** 10) * (10 ** 18)) / totalUSDV`

버그: `_calculateUSDVPrice()`가 Chainlink 8-decimal 원시 가격(`foreignPrice`)을 프로토콜의 18-decimal 기준으로 rescale하지 않고 그대로 `totalUSD`에 누적 — 반환값이 정확히 `1e10`배 축소됨.

- `target_function`: `_calculateUSDVPrice(uint256[] memory liquidityWeights, uint256 totalUSDVLiquidityWeight) internal view returns (uint256)`, `evaluation/RQ1/target_contracts_original/web3bugs_70_H_05.sol` L385–413 (29 lines)
- attach: `@Post`(함수 exit), attach line 없음(Post 관례) — L412(`return`) 직전 텍스트 위치

**함수 전체**:
```solidity
function _calculateUSDVPrice(
    uint256[] memory liquidityWeights,
    uint256 totalUSDVLiquidityWeight
) internal view returns (uint256) {
    uint256 totalUSD;                                                          // L389
    uint256 totalUSDV;                                                         // L390
    uint256 totalPairs = usdvPairs.length;                                    // L391

    for (uint256 i; i < totalPairs; ++i) {                                    // L393
        IERC20 foreignAsset = usdvPairs[i];                                   // L394
        ExchangePair storage pairData = twapData[address(foreignAsset)];     // L395

        uint256 foreignPrice = getChainlinkPrice(address(foreignAsset));     // L397

        totalUSD +=
            (foreignPrice * liquidityWeights[i]) /
            totalUSDVLiquidityWeight;                                         // L399-401

        totalUSDV +=
            (pairData
                .nativeTokenPriceAverage
                .mul(pairData.foreignUnit)
                .decode144() * liquidityWeights[i]) /
            totalUSDVLiquidityWeight;                                         // L403-408
    }

    // NOTE: Accuracy of VADER & USDV is 18 decimals == 1 ether
    return (totalUSD * 1 ether) / totalUSDV;                                  // L412 (target)
}
```

**relevant_statements: 10** (원본 문서 10 — 완전히 일치)
| 라인 | 내용 | category |
|---|---|---|
| 389 | `uint256 totalUSD;` | a |
| 390 | `uint256 totalUSDV;` | a |
| 391 | `uint256 totalPairs = usdvPairs.length;` | a |
| 393 | `for (uint256 i; i < totalPairs; ++i)` | b |
| 394 | `IERC20 foreignAsset = usdvPairs[i];` | a |
| 395 | `ExchangePair storage pairData = twapData[address(foreignAsset)];` | a |
| 397 | `uint256 foreignPrice = getChainlinkPrice(address(foreignAsset));` | a |
| 399–401 | `totalUSD += (foreignPrice * liquidityWeights[i]) / totalUSDVLiquidityWeight;` | a |
| 403–408 | `totalUSDV += (pairData.nativeTokenPriceAverage.mul(pairData.foreignUnit).decode144() * liquidityWeights[i]) / totalUSDVLiquidityWeight;` | a |
| 412 | target 자체(`return`) | target |

**require/revert 재점검**: `_calculateUSDVPrice()`에는 require/revert가 없음(확인 완료).

**unique_variables (11, 원본 10)**: `totalUSD`(local, target 피연산자), `totalUSDV`(local, target 피연산자), `totalPairs`(local), `foreignAsset`(local), `pairData`(local, storage pointer 별칭 — `62_H_03`/`62_H_10`/`70_H_04`의 `ts`/`pairData` 선례와 동일하게 별도로 셈, 원본은 누락), `pairData.nativeTokenPriceAverage`(state struct field), `pairData.foreignUnit`(state struct field), `foreignPrice`(local), `usdvPairs`(state array, container), `liquidityWeights`(param array, container), `totalUSDVLiquidityWeight`(param). (`returnExpression`은 named return 없는 bare `return expr;`이라 규칙에 따라 별도로 안 셈 — target statement L412로 이미 흡수됨, 원본도 이미 이렇게 정정했음.)

**원본 대비 변화 (unique_variables: 10 → 11)**: `pairData`(storage pointer 별칭 자체)를 별도 값으로 추가 — `70_H_04`(같은 파일의 자매 케이스)에서 이미 적용한 동일 관례.

**entities_considered (breadth)**: `getChainlinkPrice`(같은 컨트랙트) — step1=yes(반환값이 raw/unconverted Chainlink 가격이라는 보장 자체가 `1e10` 상수의 타당성을 결정), step2=protocol-specific, **level=2**. `_addUSDVPair`(같은 컨트랙트, `_calculateUSDVPrice`가 직접 호출하지는 않지만 `require(oracle.decimals()==8,...)`가 `1e10` 상수의 근거) — step1=yes, step2=protocol-specific, **level=2**. `FixedPoint.mul()`/`.decode144()` — step1=yes지만 generic(Uniswap V2 UQ112x112 컨벤션), case note로만 남기고 breadth엔 미포함(원본과 동일).

**breadth_recount: 2**

**원본 대비 변화 요약**: relevant statements(10)는 원본과 완전히 일치, unique variables 10→11로 정정(`pairData` 별칭 추가, 자매 케이스 `70_H_04`와 일관성), breadth(2)는 변화 없음 — During/Post 선택, relation 형태(exact equality via `C_ret`), Value-level 재분류(원본 문서가 review에서 Algorithm-level→Value-level로 이미 정정)는 원본과 동일.

---

## web3bugs_79_H_02 — @During

**케이스 JSON 확인**: `evaluation/RQ1/cases/web3bugs_79_H_02/web3bugs_79_H_02.json`을 grep한 결과 annotation은 `// @During tokenAllocated == wavaxReserve * 1e18 / floorPrice`, 함수는 `createPair()` 하나뿐 — phase_reviews 문서(`First Revision/phase_reviews/32_web3bugs_79_H_02/analysis.md`, R1-6)의 최종 확정 relation과 정확히 일치한다. 불일치 없음.

**Intent**: `tokenAllocated == wavaxReserve * 1e18 / floorPrice`

버그: floor price가 안 맞을 때 `tokenAllocated`를 재계산하는 공식이 `10**token.decimals()`를 곱하는데, `floorPrice`는 항상 1e18 스케일(NatSpec 명시)이라 `token`이 18-decimal이 아니면 틀림 — 8-decimal WBTC 예시에서는 `tokenAllocated`가 0으로 내려감.

- `target_function`: `createPair() external isStopped(false) atPhase(Phase.PhaseThree)`, `evaluation/RQ1/target_contracts_original/web3bugs_79_H_02.sol` L377–435 (59 lines, 루프 없음)
- `attach_line`: L398 (rel.pos = (398-377)/(435-377) = 21/58 ≈ 0.36)

**함수 전체**:
```solidity
function createPair() external isStopped(false) atPhase(Phase.PhaseThree) {
    (address wavaxAddress, address tokenAddress) = (
        address(WAVAX),
        address(token)
    );                                                                          // L378-381 (무관, 제외)
    require(
        factory.getPair(wavaxAddress, tokenAddress) == address(0) ||
            IJoePair(
                IJoeFactory(factory).getPair(wavaxAddress, tokenAddress)
            ).totalSupply() ==
            0,
        "LaunchEvent: liquid pair already exists"
    );                                                                          // L382-389 (무관, 제외 — closure와 안 겹침)
    require(wavaxReserve > 0, "LaunchEvent: no wavax balance");                // L390

    uint256 tokenAllocated = tokenReserve;                                     // L392

    // Adjust the amount of tokens sent to the pool if floor price not met
    if (
        floorPrice > (wavaxReserve * 10**token.decimals()) / tokenAllocated
    ) {                                                                         // L395-396
        tokenAllocated = (wavaxReserve * 10**token.decimals()) / floorPrice;   // L398 (target)
        tokenIncentivesForUsers =
            (tokenIncentivesForUsers * tokenAllocated) /
            tokenReserve;                                                       // L399-401 (무관, 제외)
        tokenIncentiveIssuerRefund =
            tokenIncentivesBalance -
            tokenIncentivesForUsers;                                           // L402-404 (무관, 제외)
    }

    WAVAX.approve(address(router), wavaxReserve);                              // L407 (무관, 제외 — target 이후)
    token.approve(address(router), tokenAllocated);                            // L408 (무관, 제외)

    /// We can't trust the output cause of reflect tokens
    (, , lpSupply) = router.addLiquidity(
        wavaxAddress, tokenAddress, wavaxReserve, tokenAllocated,
        wavaxReserve, tokenAllocated, address(this), block.timestamp
    );                                                                          // L411-420 (무관, 제외)

    pair = IJoePair(factory.getPair(tokenAddress, wavaxAddress));              // L422 (무관, 제외)
    wavaxAllocated = wavaxReserve;                                              // L423 (무관, 제외)
    wavaxReserve = 0;                                                          // L424 (무관, 제외)

    tokenReserve -= tokenAllocated;                                             // L426 (무관, 제외)

    emit LiquidityPoolCreated(
        address(pair), tokenAddress, wavaxAddress, tokenAllocated, wavaxAllocated
    );                                                                          // L428-434 (무관, 제외)
}
```

**relevant_statements: 4** (원본 문서 3 — 아래 "원본 대비 변화" 참고)
| 라인 | 내용 | category |
|---|---|---|
| 390 | `require(wavaxReserve > 0, "LaunchEvent: no wavax balance");` | c (require, `wavaxReserve`가 이미 closure — seed 변수 자체) |
| 392 | `uint256 tokenAllocated = tokenReserve;` | a |
| 395–396 | `if (floorPrice > (wavaxReserve * 10**token.decimals()) / tokenAllocated)` | b — target을 구조적으로 gate |
| 398 | target 자체 | target |

**원본 대비 변화 (relevant_statements: 3 → 4)**: 원본 문서는 L390(`require(wavaxReserve > 0, ...)`)을 relevant statements 목록에서 아예 빠뜨렸다. `wavaxReserve`는 relation의 seed 변수 자체(RHS에 직접 등장)이므로, require의 condition-overlap 규칙(§1)에 따라 명백히 포함 대상 — `52_H_04`/`52_H_34`/`62_H_03`의 동일 패턴(require의 condition이 closure 변수를 직접 참조하면 포함)과 같은 근거.

**require/revert 재점검**: L382-389 — `factory`/`wavaxAddress`/`tokenAddress`/`IJoePair(...).totalSupply()`만 참조, closure와 안 겹쳐서 제외 유지. L390 — 위에서 포함으로 정정.

**unique_variables (5, 원본 4)**: `tokenAllocated`(local, target), `wavaxReserve`(state), `floorPrice`(state), `tokenReserve`(state), `token`(state — target statement L398 자신의 RHS에 나오는 `.decimals()` 호출의 receiver, "함수 호출/receiver: method-call의 receiver는 값으로 취급해 추적" 규칙에 따라 breadth의 Step1 판정(decimals() 자체는 non-load-bearing)과 무관하게 카운트)

**원본 대비 변화 (unique_variables: 4 → 5)**: 원본 문서는 `token`을 "제외된 `decimals()` 콜의 receiver일 뿐, 그 콜이 배제되면 독립적 역할이 없다"는 이유로 unique variables에서 뺐다. 그러나 이건 breadth(§2)의 Step1 판정(콜의 구체적 반환값이 relation의 타당성에 영향 주는지)과 closure(§1)의 receiver-추적 규칙(콜이 breadth에서 배제되는지와 무관하게, 이미 포함된 target statement 자신의 RHS에 나오는 receiver는 값으로 추적)을 혼동한 것 — `29_H_08`의 `token0`/`token1`(Step1=No인 콜의 인자라도 이미 closure 안의 값을 정의하는 statement의 인자면 카운트) 선례와 정확히 같은 패턴이라 재포함.

**entities_considered (breadth)**: `token.decimals()` — step1=no(선택된 relation `tokenAllocated == wavaxReserve * 1e18 / floorPrice`는 이 콜을 전혀 참조하지 않음 — 버그 자체가 "이 콜을 쓰지 말았어야 했다"는 것이므로, 정답 공식엔 콜이 아예 없음). 다른 함수/컨트랙트 참조 없음.

**breadth_recount: 1**

**원본 대비 변화 요약**: relevant statements 3→4(require 재점검 누락 보정), unique variables 4→5(receiver 추적 규칙 적용) 정정, breadth(1)는 변화 없음 — During 선택, relation 형태(exact equality), Value-level 분류는 원본과 동일.

---

## web3bugs_5_H_08 — @During

**Intent**: `_units == P * (t * B + T * b) / ((T * B) * 2)`

버그: `calcLiquidityUnits`의 `_units` 계산(L239)이 `(((P * part1) + part2) / part3)`로, `P`가 `part1`(=t*B)에만 곱해지고 `part2`(=T*b)에는 곱해지지 않음 — 올바른 공식(주석 L233-234)은 `P`가 두 항 모두에 곱해져야 함(`P*(t*B+T*b)`). 원본 소스: `evaluation/RQ1/target_contracts_original/web3bugs_5_H_08.sol`.

- `target_function`: `calcLiquidityUnits(uint b, uint B, uint t, uint T, uint P) external view returns (uint)`, L229–242 (14 lines, require/revert 없음)
- `attach_line`: L239, rel.pos = (239-229)/(242-229) = 10/13 ≈ 0.769

**함수 전체**:
```solidity
function calcLiquidityUnits(uint b, uint B, uint t, uint T, uint P) external view returns (uint){
    if(P == 0){
        return b;
    } else {
        // units = ((P (t B + T b))/(2 T B)) * slipAdjustment
        // P * (part1 + part2) / (part3) * slipAdjustment
        uint slipAdjustment = getSlipAdustment(b, B, t, T);
        uint part1 = (t * B);
        uint part2 = (T * b);
        uint part3 = (T * B) * 2;
        uint _units = (((P * part1) + part2) / part3);
        return (_units * slipAdjustment) / one;  // Divide by 10**18
    }
}
```

**relevant_statements: 5**
| 라인 | 내용 | category |
|---|---|---|
| 230 | `if(P == 0)` | b — target이 속한 else 분기를 구조적으로 gate |
| 236 | `uint part1 = (t * B);` | a |
| 237 | `uint part2 = (T * b);` | a |
| 238 | `uint part3 = (T * B) * 2;` | a |
| 239 | target 자체 | target |

`slipAdjustment`(L235, `getSlipAdustment(b,B,t,T)` 호출)는 target statement(L239)의 RHS에 나타나지 않고(L240의 `return`에서만 쓰임, target은 L239 대입문 자체) 다른 closure 변수도 재정의하지 않아 제외.

**require/revert 재점검**: `calcLiquidityUnits`에는 require/revert가 없음(확인 완료).

**unique_variables (9)**: `b`(param), `B`(param), `t`(param), `T`(param), `P`(param), `part1`(local), `part2`(local), `part3`(local), `_units`(local, target)

**entities_considered (breadth)**: `getSlipAdustment(b,B,t,T)` — step1=no(target statement L239의 RHS/relation 어디에도 `slipAdjustment`가 안 나타남, `_units` 자체의 정합성과 무관). 다른 함수/컨트랙트 참조 없음 — 전부 같은 함수 안에서 완결.

**breadth_recount: 1**

---

## web3bugs_5_H_12 — @Post

**Intent**: `returnExpression == _balance - mapToken_tokenAmount[_token]`

버그: `getAddedAmount`의 else 분기(`_token`이 VADER도 USDV도 아닌 일반 Asset/Anchor)에서 `addedAmount = _balance - mapToken_tokenAmount[_pool];`(L201)로, 인덱스가 `_token`이 아니라 `_pool`로 잘못됨 — 다른 자산의 이전 잔고 기준값을 빼서 잘못된 added-amount를 반환한다. 원본 소스: `evaluation/RQ1/target_contracts_original/web3bugs_5_H_12.sol`.

- `target_function`: `getAddedAmount(address _token, address _pool) internal returns(uint addedAmount)`, L192–203 (12 lines, require/revert 없음)
- attach: `@Post`(함수 exit), attach line 없음(Post 관례) — 함수는 named return `addedAmount`를 쓰며 `return` 문 자체는 없음(암묵적 반환)

**함수 전체**:
```solidity
function getAddedAmount(address _token, address _pool) internal returns(uint addedAmount) {
    uint _balance = iERC20(_token).balanceOf(address(this));
    if(_token == VADER && _pool != VADER){  // Want to know added VADER
        addedAmount = _balance - pooledVADER;
        pooledVADER = pooledVADER + addedAmount;
    } else if(_token == USDV) {             // Want to know added USDV
        addedAmount = _balance - pooledUSDV;
        pooledUSDV = pooledUSDV + addedAmount;
    } else {                                // Want to know added Asset/Anchor
        addedAmount = _balance - mapToken_tokenAmount[_pool];
    }
}
```

**relevant_statements: 4**
| 라인 | 내용 | category |
|---|---|---|
| 193 | `uint _balance = iERC20(_token).balanceOf(address(this));` | a |
| 194 | `if(_token == VADER && _pool != VADER)` | b — else 분기(target)에 도달하려면 거짓이어야 함, 구조적 gate |
| 197 | `else if(_token == USDV)` | b — 마찬가지로 else 분기 도달을 위한 구조적 gate |
| 201 | target 자체(`addedAmount = _balance - mapToken_tokenAmount[_pool];`) | target |

L195-196(VADER 분기 본문)과 L198-199(USDV 분기 본문)는 target과 mutually exclusive한 형제 분기라 제외(`65_H_01`/`3_H_04`의 형제 분기 제외 선례와 동일).

**require/revert 재점검**: `getAddedAmount`에는 require/revert가 없음(확인 완료).

**unique_variables (9)**: `_balance`(local), `mapToken_tokenAmount[_token]`(state map, 구체적 인스턴스 — `_token`이 intent 텍스트에 직접 등장), `_token`(param, index), `address(this)`(전역 값), `VADER`(state), `_pool`(param — target statement 자신의 RHS에 나오는 버그난 인덱스, `59_H_04`/`31_H_01`류의 "target 자신의 RHS는 relation 텍스트와 무관하게 추적" 선례), `mapToken_tokenAmount`(state map, 컨테이너 — L201의 인덱스 `_pool`은 intent 텍스트에 안 나오므로 §1 규칙에 따라 컨테이너만), `USDV`(state), `addedAmount`(named return — "named return variable이면 셈" 규칙에 따라 카운트, target statement L201의 LHS 자체)

**entities_considered (breadth)**: `iERC20(_token).balanceOf(address(this))` — cross-contract 호출이지만 step1=no(relation은 `_balance`를 intent 텍스트에 직접 등장하는 opaque seed 값으로 취급, ERC20 `balanceOf`의 구체적 구현과 무관). 다른 함수/컨트랙트 참조 없음.

**breadth_recount: 1**

---

## web3bugs_47_H_02 — @Post

**Intent**: `_allowances[sender][msg.sender] == 900`

버그: `transferFrom`이 balance-share 변환(`amountInShares = balanceToShares(amount)`)을 도입하면서, `_approve` 호출의 allowance 차감량으로 원래 `amount`가 아니라 `amountInShares`(shares 단위, 실제로는 더 작은 값)를 사용 — allowance가 실제 전송된 underlying amount보다 적게 차감된다. 원본 소스: `evaluation/RQ1/target_contracts_original/web3bugs_47_H_02.sol`.

- `target_function`: `transferFrom(address sender, address recipient, uint256 amount) public virtual override returns (bool)`, L104–113 (10 lines, require/revert 없음)
- attach: `@Post`(함수 exit), attach line 없음(Post 관례)

**함수 전체**:
```solidity
function transferFrom(address sender, address recipient, uint256 amount) public virtual override returns (bool) {
    /// The _balances mapping represents the underlying ibBTC shares ("non-rebased balances")
    /// Some naming confusion emerges due to maintaining original ERC20 var names

    uint256 amountInShares = balanceToShares(amount);

    _transfer(sender, recipient, amountInShares);
    _approve(sender, _msgSender(), _allowances[sender][_msgSender()].sub(amountInShares, "ERC20: transfer amount exceeds allowance"));
    return true;
}
```

**relevant_statements: 2**
| 라인 | 내용 | category |
|---|---|---|
| 108 | `uint256 amountInShares = balanceToShares(amount);` | a |
| 111 | target 자체(`_approve(sender, _msgSender(), _allowances[sender][_msgSender()].sub(amountInShares, "..."));`) | target |

`_approve`(OpenZeppelin `ERC20Upgradeable`, `evaluation/RQ1/target_contracts_original/dependencies/47_ERC20Upgradeable.sol` L279-285)는 `_allowances[owner][spender] = amount;`로 **직접 대입**함을 소스로 확인 — 이 사실이 있어야 L111의 호출문이 `_allowances[sender][msg.sender]`의 실제 reaching definition임을 알 수 있음(호출 자체는 atomic이라 callee 본문 안으로는 안 들어감). `_msgSender()`는 OpenZeppelin `Context`의 표준 wrapper로 `msg.sender`를 그대로 반환하는 자명한 alias이므로, 이 문서에서는 `msg.sender`와 동일한 값으로 취급한다(별도 unique variable로 분리하지 않음). `_transfer(sender, recipient, amountInShares)`(L110)는 잔고를 옮길 뿐 `_allowances`를 건드리지 않아 제외.

**require/revert 재점검**: `transferFrom` 함수 본문 자체에는 require/revert가 없음(확인 완료). `_approve` 내부의 require 2개(owner/spender != address(0))는 atomic call 내부라 closure 추적 대상이 아님(45_H_01의 `accrueInterest()` 선례와 동일).

**unique_variables (5)**: `amount`(param), `amountInShares`(local), `sender`(param), `msg.sender`(전역 값, `_msgSender()`와 동일시), `_allowances[sender][msg.sender]`(state map, 구체적 인스턴스 — 양쪽 인덱스 모두 intent 텍스트에 직접 등장)

**entities_considered (breadth)**: `balanceToShares(amount)`(같은 컨트랙트) — step1=no(relation의 값 900은 "올바른 코드라면 `amount`로 차감했어야 한다"는 사실에서만 유도되고, `amountInShares`의 구체적 스케일링 공식과는 무관). `_approve`(상속된 `ERC20Upgradeable`) — step1=yes(대입 방식이 set이지 increment가 아니라는 사실 자체가 L111이 `_allowances[sender][msg.sender]`의 유일한 reaching definition임을 보장), 하지만 이는 OpenZeppelin ERC20의 표준 `_approve` 구현(라이브러리 관례)이라 step2=generic — breadth엔 미포함, case note로만 남김.

**breadth_recount: 1**

---

## web3bugs_51_H_02 — @During

**Intent**: `require feasible` — 이 annotation은 명시적인 등식/부등식 대신 "이 require의 condition이 (주어진 @Debugging 시드값 하에서) 참이어야 한다"는 feasibility 단언이다. `rq2a_ruleset_current.md`에 이 정확한 annotation 형태(`require feasible`)에 대한 규칙은 없지만, `52_H_34`의 "relation 텍스트에 식별자가 전혀 없어도(bare literal) target statement 자신의 RHS는 그대로 추적된다"는 이미 확정된 선례를 그대로 연장하면 된다: 이 annotation이 참조하는 대상은 attach된 require 문 자신의 condition 전체이므로, seed = 그 require의 condition 식이 참조하는 모든 identifier로 잡는다. `113_H_05`(intent가 require의 한 conjunct와 정확히 대응, require 자체가 target statement)와도 구조적으로 같은 패턴이다. 이 해석 자체를 새 OPEN QUESTION으로 올리지는 않되(기존 선례의 직접적 연장이라 판단), 아래처럼 명시적으로 근거를 남긴다.

버그: `rampTargetPrice`가 새 target price가 기존 대비 너무 크거나 작게 바뀌는 것을 막기 위해 두 방향(`too small`/`too large`) 각각에 `MAX_RELATIVE_PRICE_CHANGE`(=`10**16`)를 `WEI_UNIT`(=`10**18`)로 나눠 곱하는데, 이 비율이 1%(`10**16/10**18`)로 지나치게 작아 정상적인 target price 갱신조차 거의 항상 두 require 중 하나에서 revert된다("Can not update target price"). 원본 소스: `evaluation/RQ1/target_contracts_original/web3bugs_51_H_02.sol`.

- `target_function`: `rampTargetPrice(TargetPrice storage self, uint256 futureTargetPrice_, uint256 futureTime_) external returns (uint256)`, L1550–1600 (51 lines)
- `attach_line`: L1572(require 시작, 문 전체는 L1572-1575), rel.pos = (1572-1550)/(1600-1550) = 22/50 = 0.44

**함수 전체**:
```solidity
function rampTargetPrice(
    TargetPrice storage self,
    uint256 futureTargetPrice_,
    uint256 futureTime_
) external returns (uint256) {
    require(
        block.timestamp >= self.initialTargetPriceTime.add(1 days),
        "Wait 1 day before starting ramp"
    );
    require(
        futureTime_ >= block.timestamp.add(MIN_RAMP_TIME),
        "Insufficient ramp time"
    );
    require(
        futureTargetPrice_ >= 0,
        "futureTargetPrice_ must be >= 0"
    );

    uint256 initialTargetPricePrecise = _getTargetPricePrecise(self);
    uint256 futureTargetPricePrecise = futureTargetPrice_.mul(TARGET_PRICE_PRECISION);

    if (futureTargetPricePrecise < initialTargetPricePrecise) {
        require(
            futureTargetPricePrecise.mul(MAX_RELATIVE_PRICE_CHANGE).div(WEI_UNIT) >= initialTargetPricePrecise,
            "futureTargetPrice_ is too small"
        );
    } else {
        require(
            futureTargetPricePrecise <= initialTargetPricePrecise.mul(MAX_RELATIVE_PRICE_CHANGE).div(WEI_UNIT),
            "futureTargetPrice_ is too large"
        );
    }

    self.initialTargetPrice = initialTargetPricePrecise;
    self.futureTargetPrice = futureTargetPricePrecise;
    self.initialTargetPriceTime = block.timestamp;
    self.futureTargetPriceTime = futureTime_;
    
    // console.log("executing rampTargetPrice() initalTargetPrice: %s", self.initialTargetPrice);
    // console.log("futureTargetPrice: %s", self.futureTargetPrice);

    emit RampTargetPrice(
        initialTargetPricePrecise,
        futureTargetPricePrecise,
        block.timestamp,
        futureTime_
    );

    // change token multiplier to reflect new target price
    return self.originalPrecisionMultipliers[0].mul(initialTargetPricePrecise).div(WEI_UNIT);
}
```

**relevant_statements: 5**
| 라인 | 내용 | category |
|---|---|---|
| 1563–1566 | `require(futureTargetPrice_ >= 0, "futureTargetPrice_ must be >= 0");` | c — require, `futureTargetPrice_`가 이미 closure(L1569의 RHS)와 겹침 |
| 1568 | `uint256 initialTargetPricePrecise = _getTargetPricePrecise(self);` | a |
| 1569 | `uint256 futureTargetPricePrecise = futureTargetPrice_.mul(TARGET_PRICE_PRECISION);` | a |
| 1571 | `if (futureTargetPricePrecise < initialTargetPricePrecise)` | b — target require가 속한 if 분기를 구조적으로 gate |
| 1572–1575 | target 자체(require) | target |

**require/revert 재점검**: L1555-1558(`require(block.timestamp >= self.initialTargetPriceTime.add(1 days), ...)`) — condition이 `self.initialTargetPriceTime`을 참조하는데, closure엔 `self`가 (call argument로서) 있을 뿐 `self.initialTargetPriceTime`이라는 구체적 필드는 없음 — 다른 필드이므로 겹치지 않아 제외(`3_H_04`의 `bond`/`bond.amount` 구분과 동일 논리로, 베이스 포인터 공유만으로는 overlap 아님). L1559-1562(`require(futureTime_ >= block.timestamp.add(MIN_RAMP_TIME), ...)`) — `futureTime_`/`block.timestamp`/`MIN_RAMP_TIME` 전부 closure와 안 겹쳐서 제외. L1563-1566은 위에서 포함(`futureTargetPrice_` overlap). else 분기의 require(L1577-1580)는 target과 mutually exclusive한 형제 분기라 제외.

**unique_variables (7)**: `futureTargetPricePrecise`(local, target 자신의 피연산자), `initialTargetPricePrecise`(local), `futureTargetPrice_`(param), `TARGET_PRICE_PRECISION`(named constant), `self`(param, storage pointer — `_getTargetPricePrecise(self)` 호출의 receiver/인자로 값으로 취급), `MAX_RELATIVE_PRICE_CHANGE`(named constant), `WEI_UNIT`(named constant)

**entities_considered (breadth)**: `_getTargetPricePrecise(self)`(같은 라이브러리 `SwapUtils`, L258 부근) — step1=yes(`initialTargetPricePrecise`가 실제로 어떤 값을 갖는지가 이 함수의 시간 보간(interpolation) 공식에 의해 결정되고, 그 값이 target require의 feasibility를 직접 결정), step2=protocol-specific(Saddle 스타일 target-price 램핑 로직, 라이브러리 범용 아님), **level=2**.

**breadth_recount: 2**

---

## web3bugs_56_H_02 — @Post

**Intent**: `_self.totalCredit(Entry) <= _self.totalCredit(Exit)`

버그: `update()`의 if 분기(`_earnedYield > _self.totalDebt`, 즉 경과 수익이 부채를 초과해 초과분을 credit으로 전환하는 경우)에서 `_self.totalCredit = _earnedYield.sub(_currentTotalDebt);`(L39)로 **덮어쓰기**를 해서, 기존에 쌓여있던 `_self.totalCredit`을 매번 지워버린다(누적이 아니라 대체) — "CDP.sol update overwrites user's credit on every positive increment." 원본 소스: `evaluation/RQ1/target_contracts_original/web3bugs_56_H_02.sol`.

- `target_function`: `update(Data storage _self, Context storage _ctx) internal`, L34–44 (11 lines, require/revert 없음)
- attach: `@Post`(함수 exit), attach line 없음(Post 관례)

**함수 전체**:
```solidity
function update(Data storage _self, Context storage _ctx) internal {
    uint256 _earnedYield = _self.getEarnedYield(_ctx);
    if (_earnedYield > _self.totalDebt) {
        uint256 _currentTotalDebt = _self.totalDebt;
        _self.totalDebt = 0;
        _self.totalCredit = _earnedYield.sub(_currentTotalDebt);
    } else {
        _self.totalDebt = _self.totalDebt.sub(_earnedYield);
    }
    _self.lastAccumulatedYieldWeight = _ctx.accumulatedYieldWeight;
}
```

**relevant_statements: 4**
| 라인 | 내용 | category |
|---|---|---|
| 35 | `uint256 _earnedYield = _self.getEarnedYield(_ctx);` | a |
| 36 | `if (_earnedYield > _self.totalDebt)` | b — target이 속한 if 분기를 구조적으로 gate |
| 37 | `uint256 _currentTotalDebt = _self.totalDebt;` | a |
| 39 | target 자체(`_self.totalCredit = _earnedYield.sub(_currentTotalDebt);`) | target |

L38(`_self.totalDebt = 0;`)은 `_self.totalCredit`을 재정의하지도, 그 chain의 어떤 값도 정의하지 않아 제외(L37의 읽기는 L38보다 먼저 실행되므로 L38과 무관). L41(else 분기)은 target과 mutually exclusive한 형제 분기라 제외. L43(`_self.lastAccumulatedYieldWeight = ...`)은 무관한 필드라 제외.

**require/revert 재점검**: `update()`에는 require/revert가 없음(확인 완료).

**unique_variables (6)**: `_self.totalCredit`(state, target — Entry/Exit 둘 다), `_self.totalDebt`(state, L36 조건 및 L37의 읽기), `_earnedYield`(local), `_currentTotalDebt`(local), `_self`(param, storage pointer — `_self.getEarnedYield(_ctx)` 호출의 receiver로 값 취급, `51_H_02`의 `self` 선례 및 `3_H_04`의 `bond`/`62_H_03`의 `ts` 선례처럼 필드 접근과 별개로 카운트), `_ctx`(param — `getEarnedYield` 호출의 인자)

**entities_considered (breadth)**: `getEarnedYield(_self, _ctx)`(같은 라이브러리 `CDP`) — step1=no(relation은 "if 분기가 `totalCredit`을 덮어쓰는가 누적하는가"라는 **구조적** 문제를 검사하며, `_earnedYield`의 정확한 수치 자체는 relation의 참/거짓과 무관 — `62_H_03`의 `earned()`/`rewardPerToken()` 선례와 동일 논리).

**breadth_recount: 1**

---

## web3bugs_60_H_01 — @During

**Intent**: `self.shortfall == 150`

버그: `settleAccount`의 if 분기(계정이 음수 잔고, `newBalance.sign()==-1`)에서 `shortfall = self.shortfall.add(newBalance.abs());`(L68)로 이미 기존 `self.shortfall`을 포함한 로컬 `shortfall` 값을 만든 뒤, 함수 끝에서 다시 `self.shortfall = self.shortfall.add(shortfall);`(L73)로 기존 `self.shortfall`을 **한 번 더** 더해서 이중 계상된다(시드값 기준 기존 100이 두 번 반영돼 250이 나옴, 기대값은 150). 원본 소스: `evaluation/RQ1/target_contracts_original/web3bugs_60_H_01.sol`.

- `target_function`: `settleAccount(OptimisticLedger storage self, address account, Fixed18 amount) internal returns (UFixed18 shortfall)`, L63–74 (12 lines, require/revert 없음)
- `attach_line`: L73, rel.pos = (73-63)/(74-63) = 10/11 ≈ 0.909

**함수 전체**:
```solidity
function settleAccount(OptimisticLedger storage self, address account, Fixed18 amount)
internal returns (UFixed18 shortfall) {
    Fixed18 newBalance = Fixed18Lib.from(self.balances[account]).add(amount);

    if (newBalance.sign() == -1) {
        shortfall = self.shortfall.add(newBalance.abs());
        newBalance = Fixed18Lib.ZERO;
    }

    self.balances[account] = newBalance.abs();
    self.shortfall = self.shortfall.add(shortfall);
}
```

**relevant_statements: 4**
| 라인 | 내용 | category |
|---|---|---|
| 65 | `Fixed18 newBalance = Fixed18Lib.from(self.balances[account]).add(amount);` | a |
| 67 | `if (newBalance.sign() == -1)` | b — target의 RHS `shortfall`을 정의하는 L68을 구조적으로 gate |
| 68 | `shortfall = self.shortfall.add(newBalance.abs());` | a |
| 73 | target 자체(`self.shortfall = self.shortfall.add(shortfall);`) | target |

L69(`newBalance = Fixed18Lib.ZERO;`)는 L68보다 뒤에 실행되고 L72(`self.balances[account]=...`)에서만 쓰여 target의 chain과 무관해 제외.

**require/revert 재점검**: `settleAccount`에는 require/revert가 없음(확인 완료).

**unique_variables (5)**: `self.shortfall`(state, target — LHS/RHS 양쪽에 등장), `shortfall`(named return, local — target의 RHS 피연산자), `newBalance`(local), `self.balances`(state map, 컨테이너 — 인덱스 `account`는 intent 텍스트에 안 나오므로 §1 규칙에 따라 컨테이너만), `amount`(param — L65의 `.add(amount)` 호출 인자)

**entities_considered (breadth)**: `Fixed18Lib.from`/`.add`/`.abs`/`.sign` — step1=yes(고정소수점 부호/덧셈 시맨틱스를 알아야 relation을 이해할 수 있음)이지만 범용 fixed-point 산술 라이브러리 관례(`16_H_04`/`16_H_06`의 PRBMath 선례와 동일 성격)라 step2=generic — breadth엔 미포함, case note로만 남김. 다른 함수/컨트랙트 참조 없음.

**breadth_recount: 1**

---

## web3bugs_62_H_08 — @Post

**Intent**: `tokensNotYetStreamed[msg.sender].lastUpdate == 1000` (`block.timestamp`가 시드값 1000으로 고정된 시나리오)

버그: `updateStreamInternal`이 `ts.lastUpdate`를 갱신하는 지점이 두 곳뿐이다 — (1) `ts.lastUpdate==0`일 때(최초 1회, L209-211), (2) `acctTimeDelta>0 && ts.tokens>0`일 때(L226-231). 이미 `ts.lastUpdate`가 0이 아니고 `ts.tokens`가 0인 사용자(예: 아직 스트림에 토큰을 넣지 않은 경우)는 두 조건 모두 거짓이 되어 `ts.lastUpdate`가 갱신되지 않고 과거 값(시드값 800)에 머문다 — "ts.tokens sometimes calculated incorrectly." 원본 소스: `evaluation/RQ1/target_contracts_original/web3bugs_62_H_08.sol`.

- `target_function`: `updateStreamInternal(address who) internal`, L203–250 (48 lines)
- attach: `@Post`(함수 exit), attach line 없음(Post 관례) — 이 시나리오(경로)에서는 `ts.lastUpdate`를 실제로 갱신하는 statement가 실행되지 않는 missing-update 패턴(`62_H_03`/`62_H_10`/`65_H_01`과 동일 유형)

**함수 전체**:
```solidity
function updateStreamInternal(address who) internal {
    require(block.timestamp < endStream , "!stream");
    TokenStream storage ts = tokensNotYetStreamed[msg.sender];

    if (block.timestamp >= startTime) {
        // set lastUpdates if need be
        if (ts.lastUpdate == 0) {
            ts.lastUpdate = uint32(block.timestamp);
        }
        if (lastUpdate == 0) {
            lastUpdate = uint32(block.timestamp);
        }

        // accumulate reward per token info
        cumulativeRewardPerToken = rewardPerToken();

        // update user rewards
        ts.rewards = earned(ts, cumulativeRewardPerToken);
        // update users last cumulative reward per token
        ts.lastCumulativeRewardPerToken = cumulativeRewardPerToken;

        // update users unstreamed balance
        uint32 acctTimeDelta = uint32(block.timestamp) - ts.lastUpdate;
        if (acctTimeDelta > 0 && ts.tokens > 0) {
            // some time has passed since this user last interacted
            // update ts not yet streamed
            ts.tokens -= uint112(acctTimeDelta * ts.tokens / (endStream - ts.lastUpdate));
            ts.lastUpdate = uint32(block.timestamp);
        }

        // handle global unstreamed
        uint32 tdelta = uint32(block.timestamp - lastUpdate);
        // stream tokens over
        if (tdelta > 0 && unstreamed > 0) {
            uint256 globalStreamingSpeedPerSecond = (uint256(unstreamed) * 10**6)/ (endStream - lastUpdate);
            unstreamed -= uint112((uint256(tdelta) * globalStreamingSpeedPerSecond) / 10**6);
        }
        // already ensure that blocktimestamp is less than endStream so guaranteed ok here
        lastUpdate = uint32(block.timestamp);
    } else {
        if (ts.lastUpdate == 0) {
            ts.lastUpdate = startTime;
        }
        if (lastUpdate == 0) {
            lastUpdate = startTime;
        }
    }
}
```

**relevant_statements: 8** (missing-update 패턴 — `62_H_03`처럼 별도 "target" 태그 없이 a/b/c만으로 구성)
| 라인 | 내용 | category |
|---|---|---|
| 204 | `require(block.timestamp < endStream , "!stream");` | c — require, `block.timestamp`가 이미 closure(L210/L225/L230)와 겹침 |
| 205 | `TokenStream storage ts = tokensNotYetStreamed[msg.sender];` | a — `ts`를 `tokensNotYetStreamed[msg.sender]`의 별칭으로 확립 |
| 207 | `if (block.timestamp >= startTime)` | b — 아래 추적된 전체 true-분기(L209-230)를 구조적으로 gate |
| 209 | `if (ts.lastUpdate == 0)` | b — L210을 gate |
| 210 | `ts.lastUpdate = uint32(block.timestamp);` | a — `ts.lastUpdate`의 후보 reaching definition |
| 225 | `uint32 acctTimeDelta = uint32(block.timestamp) - ts.lastUpdate;` | a — L226 조건의 피연산자 |
| 226 | `if (acctTimeDelta > 0 && ts.tokens > 0)` | b — L230을 gate |
| 230 | `ts.lastUpdate = uint32(block.timestamp);` | a — `ts.lastUpdate`의 또 다른 후보 reaching definition |

시드된 시나리오(`ts.lastUpdate=800`≠0, `ts.tokens=0`)에서는 L209/L226 조건이 둘 다 거짓이 되어 L210/L230 둘 다 실행되지 않고 `ts.lastUpdate`가 800에 머문다 — 이게 바로 버그. B-rule closure는 시나리오와 무관하게 두 후보 reaching definition(L210, L230)과 그 gate(L209, L226)를 정적으로 전부 추적한다(`70_H_04`의 loop-conditional reassignment 선례와 동일 원리). `lastUpdate`(qualifier 없는 전역 state var, `ts.lastUpdate`와는 다른 변수)를 다루는 L212-213/L217/L220/L222/L234-241은 `ts.lastUpdate`를 재정의/gate하지 않아 제외.

**require/revert 재점검**: L204만 존재, `block.timestamp` overlap으로 포함(위 표에 반영).

**unique_variables (9)**: `tokensNotYetStreamed[msg.sender]`(state map, 구체적 인스턴스 — `msg.sender`가 intent 텍스트에 직접 등장), `msg.sender`(전역 값, 인덱스), `ts`(local, storage pointer 별칭), `ts.lastUpdate`(state struct field, target — Exit 값), `block.timestamp`(전역 값), `endStream`(state, L204 require에서 편입), `startTime`(state, L207 조건에서 편입), `ts.tokens`(state struct field, L226 조건), `acctTimeDelta`(local)

**entities_considered (breadth)**: `rewardPerToken()`/`earned(ts, cumulativeRewardPerToken)`(같은 컨트랙트) — `ts.lastUpdate`를 재정의/gate하지 않아 closure에도 안 들어오고, step1=no(relation은 `ts.lastUpdate`가 갱신되는지 여부만 검사, reward 적립 공식과 무관)이기도 함. 다른 함수/컨트랙트 참조 없음.

**breadth_recount: 1**

---

## web3bugs_70_H_10 — @Post

**✅ 해결됨 (2026-09-09, 사용자 확정)**: relevant_statements=0 확정 — 세 category (c) 후보 모두 `192_H_01`/`35_H_12`만큼 밀접하지 않다는 판단을 그대로 채택. breadth는 relevant_statements=0(target 외 아무것도 안 필요)이고 entities_considered가 전부 step1=no이므로 **Level 0**(target statement/expression only)으로 확정.

**Intent**: `changed(previousPrices[0], true)`

버그: `syncVaderPrice()`가 각 페어를 순회하며 `_updateVaderPrice(...)`를 호출해 `pairData.pastLiquidityEvaluation`/`_totalLiquidityWeight`를 갱신하지만, `previousPrices[uint256(Paths.VADER)]`는 `syncVaderPrice()`도 `_updateVaderPrice()`도 어디에서도 **한 번도 쓰지 않는다**(오직 읽기만 함, L187 — `_updateVaderPrice`의 `currentLiquidityEvaluation` 계산식 안) — "previousPrices is never updated upon syncing token price." 컨트랙트 전체에서 `previousPrices[uint256(Paths.VADER)]`를 실제로 쓰는(write) 곳은 `setupVader()`(L232, 최초 1회 초기화) 뿐이다. 원본 소스: `evaluation/RQ1/target_contracts_original/web3bugs_70_H_10.sol`.

- `target_function`: `syncVaderPrice() public override returns (uint256[] memory pastLiquidityWeights, uint256 pastTotalLiquidityWeight)`, L113–148 (36 lines, require/revert 없음)
- attach: `@Post`(함수 exit), attach line 없음(Post 관례)

**함수 전체**:
```solidity
function syncVaderPrice()
    public
    override
    returns (
        uint256[] memory pastLiquidityWeights,
        uint256 pastTotalLiquidityWeight
    )
{
    uint256 _totalLiquidityWeight;
    uint256 totalPairs = vaderPairs.length;
    pastLiquidityWeights = new uint256[](totalPairs);
    pastTotalLiquidityWeight = totalLiquidityWeight[uint256(Paths.VADER)];

    for (uint256 i; i < totalPairs; ++i) {
        IUniswapV2Pair pair = vaderPairs[i];
        ExchangePair storage pairData = twapData[address(pair)];
        uint256 timeElapsed = block.timestamp - pairData.lastMeasurement;

        if (timeElapsed < pairData.updatePeriod) continue;

        uint256 pastLiquidityEvaluation = pairData.pastLiquidityEvaluation;
        uint256 currentLiquidityEvaluation = _updateVaderPrice(
            pair,
            pairData,
            timeElapsed
        );

        pastLiquidityWeights[i] = pastLiquidityEvaluation;

        pairData.pastLiquidityEvaluation = currentLiquidityEvaluation;

        _totalLiquidityWeight += currentLiquidityEvaluation;
    }

    totalLiquidityWeight[uint256(Paths.VADER)] = _totalLiquidityWeight;
}
```

참고로 `_updateVaderPrice`(L150-189)는 `previousPrices[uint256(Paths.VADER)]`를 L186-188에서 **읽기만** 한다:
```solidity
currentLiquidityEvaluation =
    (reserveNative * previousPrices[uint256(Paths.VADER)]) +
    (reserveForeign * getChainlinkPrice(pairData.foreignAsset));
```

**relevant_statements: 0 (잠정, OPEN QUESTION)**

순수 (a)/(b) data/control-dependency만으로 추적하면: `previousPrices`(container, 인덱스 `0`은 intent 텍스트에 리터럴로 등장하므로 §1 규칙상 컨테이너만 카운트)는 `syncVaderPrice()`도 그 호출 대상인 `_updateVaderPrice()`도 어디에서도 write하지 않는다 — in-function reaching write가 아예 없어 자연 종료점이고, 그 자체가 relation의 유일한 operand라 relevant statement가 0개다. 이는 `192_H_01`/`35_H_12`가 category (c) 복원 **이전**에 보였던 것과 정확히 같은 패턴(§3.1a 참고).

**Category (c) 재검토 (미해결)**: `192_H_01`/`35_H_12`는 이 0건 패턴을 category (c)(독립적 사실을 확립하는 statement)로 구제했다 — `192_H_01`은 `IERC20(_asset).transferFrom(msg.sender, address(this), _amount)`(실제로 `_amount`만큼 입금됐다는 사실), `35_H_12`는 `liquidity -= amount`(실제로 liquidity가 바뀐다는 사실)를 찾아 포함시켰다. 이 케이스에서 동등한 후보를 찾으려 했으나, 다음 세 후보 모두 두 선례만큼 직접적으로 연결되지 않는다:
- L131 `if (timeElapsed < pairData.updatePeriod) continue;` — "sync가 실제로 스킵되지 않고 수행된다"는 사실을 확립하지만, 이 자체가 `previousPrices`와 직접적인 의미적 연결이 없다(`liquidity -= amount`처럼 relation이 다루는 값과 인접한 sibling 상태가 아님).
- L134-138 `_updateVaderPrice(pair, pairData, timeElapsed)` 호출 — `previousPrices`를 **읽기만** 하고 갱신하지 않는다는 것이 정확히 버그이므로, 이 호출의 존재 자체가 "previousPrices가 바뀐다"는 사실을 뒷받침하지 않는다(오히려 반대).
- L147 `totalLiquidityWeight[uint256(Paths.VADER)] = _totalLiquidityWeight;` — 이 함수가 "실질적인 회계 갱신 작업을 한다"는 사실은 확립하지만, `totalLiquidityWeight`는 `previousPrices`와 다른 state var라 `35_H_12`의 `liquidity`-`secondsPerLiquidity` 관계만큼 밀접하지 않다.

세 후보 모두 `112_H_01`의 L109-110(`pool.handleLpTokenTransfer`, "이 finding의 relation과 연결되지 않는다"고 판정되어 제외된 선례)에 더 가깝다고 판단해 **잠정적으로 0을 기록**하지만, category (c)는 본질적으로 기계적 판정이 아닌 판단 영역이라 확정하지 않고 OPEN QUESTION으로 남긴다.

**require/revert 재점검**: `syncVaderPrice()`에는 require/revert가 없음(확인 완료).

**unique_variables (1, 확정)**: `previousPrices`(state array, 컨테이너 — 인덱스 `0`/`uint256(Paths.VADER)`는 리터럴이라 §1 규칙상 컨테이너만 카운트).

**entities_considered (breadth)**: `setupVader()`/`_addVaderPair()`(같은 컨트랙트) — `previousPrices`의 유일한 writer임을 확인하기 위해 조사했으나, 그 구체적 공식은 step1=no(이 relation이 요구하는 것은 "sync 중 갱신되어야 한다"는 존재 여부이지, 초기화 함수의 구체적 값 계산 방식이 아님). `_updateVaderPrice()` 자체도 위와 동일한 이유로 step1=no. **breadth_recount는 위 OPEN QUESTION 미해결로 잠정 보류** — relevant_statements가 0으로 확정되면 Level 0(target expression만) 또는 Level 1이, category(c) 후보가 채택되면 최소 Level 1이 될 것으로 보이나 확정하지 않는다.

**breadth_recount: 0** (확정 — target statement/expression only)

---

## web3bugs_77_H_01 — @Post

**Intent**: `returnExpression >= 363` (`_totalSupplyOfLiquidityTokens=1000, _tokenQtyAToAdd=4000, _internalTokenAReserveQty=5000, _tokenBDecayChange=4000, _tokenBDecay=9000` 시나리오에서의 known-constant 하한 검사)

버그: `calculateLiquidityTokenQtyForSingleAssetEntry`의 `wGamma`/`liquidityTokenQty` 공식 전체("In the case of Single Asset Entry" — 단일 자산 진입 시 유동성 토큰 발행량 계산)가 리포트의 지적 대상이며, dataset의 bug_line 범위(174-185)가 `wGamma` 계산식 전체를 가리킨다. 원본 소스: `evaluation/RQ1/target_contracts_original/web3bugs_77_H_01.sol`.

- `target_function`: `calculateLiquidityTokenQtyForSingleAssetEntry(uint256 _totalSupplyOfLiquidityTokens, uint256 _tokenQtyAToAdd, uint256 _internalTokenAReserveQty, uint256 _tokenBDecayChange, uint256 _tokenBDecay) public pure returns (uint256 liquidityTokenQty)`, L166–193 (28 lines, require/revert 없음)
- attach: `@Post`(함수 exit), attach line 없음(Post 관례) — named return `liquidityTokenQty`

**함수 전체**:
```solidity
function calculateLiquidityTokenQtyForSingleAssetEntry(
    uint256 _totalSupplyOfLiquidityTokens,
    uint256 _tokenQtyAToAdd,
    uint256 _internalTokenAReserveQty,
    uint256 _tokenBDecayChange,
    uint256 _tokenBDecay
) public pure returns (uint256 liquidityTokenQty) {
    // gamma = deltaY / Y' / 2 * (deltaX / alphaDecay')
    uint256 wGamma =
        wDiv(
            (
                wMul(
                    wDiv(_tokenQtyAToAdd, _internalTokenAReserveQty),
                    _tokenBDecayChange * WAD
                )
            ),
            _tokenBDecay
        ) /
            WAD /
            2;

    liquidityTokenQty =
        wDiv(
            wMul(_totalSupplyOfLiquidityTokens * WAD, wGamma),
            WAD - wGamma
        ) /
        WAD;
}
```

**relevant_statements: 2**
| 라인 | 내용 | category |
|---|---|---|
| 174–186 | `uint256 wGamma = wDiv((wMul(wDiv(_tokenQtyAToAdd, _internalTokenAReserveQty), _tokenBDecayChange*WAD)), _tokenBDecay)/WAD/2;` | a |
| 187–192 | target 자체(`liquidityTokenQty = wDiv(wMul(_totalSupplyOfLiquidityTokens*WAD, wGamma), WAD-wGamma)/WAD;`) | target |

함수 전체가 조건문/require 없는 순수 직선 계산이라 이 두 statement로 closure가 종결됨.

**require/revert 재점검**: 이 함수에는 require/revert가 없음(확인 완료, `pure` 함수).

**unique_variables (8)**: `liquidityTokenQty`(named return, target), `wGamma`(local), `_totalSupplyOfLiquidityTokens`(param), `WAD`(named constant), `_tokenQtyAToAdd`(param), `_internalTokenAReserveQty`(param), `_tokenBDecayChange`(param), `_tokenBDecay`(param)

**entities_considered (breadth)**: `wDiv`/`wMul`(같은 라이브러리 `MathLib`, L42/L66) — step1=yes(이 두 헬퍼의 반올림 방식(`((a*WAD)+(b/2))/b`, `((a*b)+(WAD/2))/WAD`)이 `>=363`이라는 known-constant 경계 판정의 정확한 수치에 직접 영향), step2=protocol-specific(이 프로토콜(Elastic Swap) 자체가 정의한 커스텀 fixed-point 헬퍼이지 외부 범용 라이브러리(PRBMath 등)가 아님 — `16_H_04`의 `getFee`(같은 라이브러리 헬퍼, protocol-specific으로 분류된 선례)와 같은 성격), **level=2**.

**breadth_recount: 2**

---

## web3bugs_78_H_02 — @Post

**Intent**: `_balances[to] <= amount`

버그: `mint()`가 발행할 proxy 토큰 수량을 `proxy = (baseBalance * ONE) / _redeemRate;`(L36)로 계산하는데, `baseBalance`는 `transferFrom` **이후**의 컨트랙트 전체 base-token 잔고(기존 보유분 + 이번에 새로 들어온 `amount` 전부)이지 이번에 새로 들어온 `amount`만이 아니다 — 발행량이 실제 입금액에 비례하지 않고 컨트랙트의 누적 잔고에 비례해 과다 발행된다("wrong minting amount"). 원본 소스: `evaluation/RQ1/target_contracts_original/web3bugs_78_H_02.sol`.

- `target_function`: `mint(address to, uint256 amount) public override returns (uint256)`, L26–38 (13 lines)
- attach: `@Post`(함수 exit), attach line 없음(Post 관례)

**함수 전체**:
```solidity
function mint(address to, uint256 amount)
    public
    override
    returns (uint256)
{
    uint256 _redeemRate = redeemRate();
    require(
        IERC20(baseToken).transferFrom(msg.sender, address(this), amount)
    );
    uint256 baseBalance = IERC20(baseToken).balanceOf(address(this));
    uint256 proxy = (baseBalance * ONE) / _redeemRate;
    _mint(to, proxy);
}
```

**relevant_statements: 5**
| 라인 | 내용 | category |
|---|---|---|
| 31 | `uint256 _redeemRate = redeemRate();` | a |
| 32–34 | `require(IERC20(baseToken).transferFrom(msg.sender, address(this), amount));` | c — require, `amount`가 이미 closure(intent 텍스트의 seed 자체)와 겹침. **동시에** 독립적 사실도 확립: 실제로 `amount`만큼 입금이 성사됐다는 사실(`192_H_01`의 `IERC20(_asset).transferFrom(msg.sender, address(this), _amount)` 선례와 형태까지 동일한 패턴) |
| 35 | `uint256 baseBalance = IERC20(baseToken).balanceOf(address(this));` | a |
| 36 | `uint256 proxy = (baseBalance * ONE) / _redeemRate;` | a |
| 37 | target 자체(`_mint(to, proxy);`) | target |

`_mint(to, proxy)`(OpenZeppelin 표준 `ERC20._mint`, `_balances[account] += amount;`)가 `_balances[to]`의 실제 reaching definition을 확립한다는 사실이 있어야 L37이 target statement임을 알 수 있음(호출 자체는 atomic).

**require/revert 재점검**: L32-34만 존재, `amount` overlap으로 포함(위 표에 반영, 유일한 require).

**unique_variables (10)**: `_balances[to]`(state, target — `to`가 intent 텍스트에 직접 등장하는 구체적 인스턴스), `to`(param, 인덱스), `amount`(param, seed), `proxy`(local), `baseBalance`(local), `_redeemRate`(local), `ONE`(named constant, `TokenProxyLike`에서 상속: `uint constant internal ONE = 1 ether;`), `baseToken`(state, `TokenProxyLike`에서 상속된 `address internal baseToken`, 이 함수 안에서 재정의 없음), `msg.sender`(전역 값), `address(this)`(전역 값)

**entities_considered (breadth)**: `redeemRate()`(같은 컨트랙트, L19-24) — step1=yes(이 함수가 반환하는 교환비가 실제로 1 unit base당 최대 1 unit proxy(`>=ONE`)를 보장하는지가 `proxy<=amount`라는 relation의 타당성 자체를 좌우), step2=protocol-specific(RebaseProxy 자신의 리베이스 교환비 로직, 라이브러리 범용 아님), **level=2**. `IERC20(baseToken).transferFrom`/`.balanceOf`(외부 ERC20) — step1=yes(fee-on-transfer 없는 표준 ERC20 동작을 전제)이지만 범용 ERC20 관례라 step2=generic, breadth엔 미포함. `_mint`(상속된 OpenZeppelin `ERC20`) — step1=yes(set이 아니라 increment 방식이라는 사실이 필요)이지만 표준 OZ 관례라 step2=generic, breadth엔 미포함(`47_H_02`의 `_approve` 선례와 동일 처리).

**breadth_recount: 2**

---

## web3bugs_5_H_07 — @During

**Intent**: `returnExpression == u*A*(2*U*U - 2*U*u + u*u) / (U*U*U)`

버그: `calcAsymmetricShare`의 `numerator` 계산(L273)이 `((part1 * part2) - part3) + part4`로, `part1`(=u*A)이 `part2`(=2*U*U)에만 곱해지고 `part3`(=2*U*u)/`part4`(=u*u)에는 분배되지 않는다 — 올바른 공식(주석 L267-268)은 `part1*(part2-part3+part4)`여야 한다. 원본 소스: `evaluation/RQ1/target_contracts_original/web3bugs_5_H_07.sol`.

- `target_function`: `calcAsymmetricShare(uint u, uint U, uint A) public pure returns (uint)`, L266–276 (11 lines, require/revert 없음)
- `attach_line`: L275, rel.pos = (275-266)/(276-266) = 9/10 = 0.9

**함수 전체**:
```solidity
function calcAsymmetricShare(uint u, uint U, uint A) public pure returns (uint){
    // share = (u * U * (2 * A^2 - 2 * U * u + U^2))/U^3
    // (part1 * (part2 - part3 + part4)) / part5
    uint part1 = (u * A);
    uint part2 = ((U * U) * 2);
    uint part3 = ((U * u) * 2);
    uint part4 = (u * u);
    uint numerator = ((part1 * part2) - part3) + part4;
    uint part5 = ((U * U) * U);
    return (numerator / part5);
}
```

**relevant_statements: 7**
| 라인 | 내용 | category |
|---|---|---|
| 269 | `uint part1 = (u * A);` | a |
| 270 | `uint part2 = ((U * U) * 2);` | a |
| 271 | `uint part3 = ((U * u) * 2);` | a |
| 272 | `uint part4 = (u * u);` | a |
| 273 | `uint numerator = ((part1 * part2) - part3) + part4;` | a |
| 274 | `uint part5 = ((U * U) * U);` | a |
| 275 | target 자체(`return (numerator / part5);`) | target |

조건문/require 없는 순수 직선 계산이라 이 7개로 closure가 종결됨. bare `return numerator/part5;`이므로 `returnExpression` 자체는 별도로 안 세고(named return 아님), `numerator`/`part5`로 이미 흡수됨.

**require/revert 재점검**: `calcAsymmetricShare`에는 require/revert가 없음(확인 완료, `pure` 함수).

**unique_variables (9)**: `numerator`(local, target 피연산자), `part5`(local, target 피연산자), `part1`(local), `part2`(local), `part3`(local), `part4`(local), `U`(param), `u`(param), `A`(param)

**entities_considered (breadth)**: 없음 — 다른 함수/컨트랙트 참조 없이 함수 안에서 전부 완결(리터럴 `2`는 unique variable로도 안 셈, §1).

**breadth_recount: 1**

---

## web3bugs_83_H_01 — @Post

**Intent**: `poolInfo[1].accConcurPerShare(Exit) == poolInfo[1].accConcurPerShare(Entry) + 20000000000000`

버그: `add()`가 `totalAllocPoint`를 늘리기 직전, 이미 존재하는 풀들의 reward-accrual 상태(`accConcurPerShare`)를 동기화하지 않음 — `deposit()`/`withdraw()`는 호출 전 `updatePool(_pid)`를 부르지만 `add()`는 그렇지 않음. `massUpdatePools()`가 이미 만들어져 있지만 안 쓰임.

- `target_function`: `add(address _token, uint _allocationPoints, uint16 _depositFee, uint _startBlock) public onlyOwner`, `evaluation/RQ1/target_contracts_original/web3bugs_83_H_01.sol` L86–101 (16 lines, require 2개)
- attach: `@Post`(함수 exit), attach line 없음(Post 관례) — `poolInfo[1].accConcurPerShare`를 쓰는 statement가 함수 안에 아예 없음(missing-update 패턴, `62_H_03`/`62_H_10`/`35_H_12`류와 동일 구조)

**함수 전체**:
```solidity
function add(address _token, uint _allocationPoints, uint16 _depositFee, uint _startBlock) public onlyOwner {
    require(_token != address(0), "zero address");                              // L87
    uint lastRewardBlock = block.number > _startBlock ? block.number : _startBlock; // L88
    totalAllocPoint = totalAllocPoint.add(_allocationPoints);                    // L89 (target)
    require(pid[_token] == 0, "already registered");                            // L90
    poolInfo.push(
        PoolInfo({
            depositToken: IERC20(_token),
            allocPoint: _allocationPoints,
            lastRewardBlock: lastRewardBlock,
            accConcurPerShare: 0,
            depositFeeBP: _depositFee
        })
    );                                                                            // L91-99
    pid[_token] = poolInfo.length - 1;                                            // L100
}
```

**relevant_statements: 1**
| 라인 | 내용 | category |
|---|---|---|
| 89 | `totalAllocPoint = totalAllocPoint.add(_allocationPoints);` | c — independent constraint: 이 relation("기존 풀의 accConcurPerShare가 갱신돼야 한다")이 성립을 요구하는 이유 자체가 "여기서 totalAllocPoint(모든 풀의 reward-rate 분모)가 실제로 바뀐다"는 사실(R1-1) — `35_H_12`의 `liquidity -= amount` 선례와 동일 논리 |

**L87/L90(require 2개)는 제외**: 조건이 각각 `_token`/`pid[_token]`만 참조, closure(`poolInfo[1].accConcurPerShare`, `totalAllocPoint`, `_allocationPoints`) 어느 것과도 안 겹침 → closure-overlap 기준으로 제외. **L88/L91-100(풀 push 로직)도 제외**: 새 풀(index `poolInfo.length-1`)을 만드는 로직이라 기존 `poolInfo[1]`과 무관.

**unique_variables: 3**
`poolInfo[1].accConcurPerShare`(state, target — Entry&Exit 통합 1개로 셈), `totalAllocPoint`(state), `_allocationPoints`(param)

**OPEN QUESTION (신규, 이번 배치)**: `poolInfo[1]`은 intent 텍스트에 **리터럴 인덱스**로 직접 등장한다(`_asset`/`msg.sender`류의 **식별자** 인덱스가 아니라 숫자 `1`). §1의 mapping/index 규칙 문구("intent 텍스트에 그 index가 **구체적 변수**로 직접 등장")는 식별자 인덱스만 예시로 들고 있어, 리터럴 인덱스가 intent 텍스트에 직접 등장하는 경우를 명시적으로 다루지 않는다. 두 가지 해석이 가능: (A) "spec 작성자가 이 슬롯을 의도적으로 지목했다"는 규칙의 근본 취지가 리터럴 인덱스에도 동일하게 적용된다고 보고 `poolInfo[1].accConcurPerShare`를 구체적 인스턴스(unique variable 1개)로 셈, 인덱스 `1` 자체는 별도의 리터럴-제외 규칙(§1)에 따라 안 셈 — **이번 케이스에서 채택한 잠정 해석, unique_variables=3**. (B) 리터럴은 애초에 "구체적 변수"가 아니므로 이 규칙의 첫 번째 branch 대상이 아니라고 보고 컨테이너(`poolInfo[].accConcurPerShare`, 필드까지는 유지)만 셈 — 이 경우도 결과적으로 동일하게 1개 unique variable이 되어 이 케이스에서는 (A)/(B) 두 해석의 수치 결과가 우연히 같다(리터럴 인덱스는 어느 해석이든 그 자체로는 안 세므로). 따라서 이 케이스의 최종 카운트에는 영향이 없지만, 규칙 문구 자체는 리터럴 인덱스 케이스를 명시적으로 커버하지 않으므로 규칙 문구 보완이 필요한지는 별도 확인 필요.

**entities_considered (breadth)**: `updatePool()`(같은 컨트랙트) — step1=yes(이 relation의 상수 `20000000000000`이 `updatePool`의 정확한 accrual 공식으로부터 오프라인 유도됨 — known-constant rescue, §2), step2=protocol-specific, **level=2**. `getMultiplier()`(같은 컨트랙트) — step1=yes(같은 이유, 상수 유도에 직접 쓰임), step2=protocol-specific, **level=2**(이미 2로 확정). `massUpdatePools()`/`deposit()`/`withdraw()` — step1=no(선택된 relation의 검증/유도 자체는 `updatePool(1)`의 직접 호출만 필요, 이 함수들은 R1-1의 정황 증거일 뿐). `IERC20.balanceOf`(`lpSupply`의 출처) — relation 텍스트에 안 나타남(상수로 이미 접힘), generic.

**breadth_recount: 2**

**require/revert 재점검**: L87(`require(_token != address(0), ...)`), L90(`require(pid[_token] == 0, ...)`) — 둘 다 조건이 closure와 안 겹쳐서 제외.

**phase_reviews 원본과의 비교**: `First Revision/phase_reviews/03_web3bugs_83_H_01/analysis.md`는 옛 A-rule(README §6, "no recursive counting")로 relevant statements=1/unique values=3/breadth=2를 도출했다. 이번 B-rule 재도출은 독립적으로 동일한 수치(1/3/2)에 도달했다 — 이 케이스는 우연히 두 방법론이 일치하는 사례다(missing-update 패턴 + category (c) 단일 rescue라 closure가 매우 얕아서).

---

## numscout_EthereumGod — @During (multi-member, 2 clauses)

**Intent**:
- Member A (L165 attach): `toMarketing == (contractTokenBalance * _marketingFee + (_marketingFee + _liquidityFee) - 1) / (_marketingFee + _liquidityFee)`
- Member B (L177 attach): `newBalance == (fromSwap * half + toSwapForEth - 1) / toSwapForEth`

버그: Numscout `precision_loss_trend` — `swapAndLiquify`가 marketing/liquidity 두 몫으로 나눌 때 각각 floor division으로 한쪽 몫을 구하고 나머지를 다른 쪽이 흡수하는데, floor 대신 ceiling(반대쪽을 먼저 floor로 계산했을 때와 동치)을 쓰는 게 두 사이트 모두에서 지급 몫을 늘린다. 정책적으로 어느 쪽을 우대해야 하는지는 소스에서 결정 불가능하지만(policy-underdetermined-representative-relations 규칙), floor와 절대 일치하지 않는 ceiling이 대표 relation으로 선택됨.

- `target_function`: `swapAndLiquify(uint256 contractTokenBalance) private lockTheSwap`, `evaluation/RQ1/target_contracts_original/numscout_EthereumGod.sol` L164–184 (21 lines, require/revert 없음)
- `attach_line`: member A L165 (rel.pos = (165-164)/20 = 0.05), member B L177 (rel.pos = (177-164)/20 = 0.65)

**함수 전체**:
```solidity
function swapAndLiquify(uint256 contractTokenBalance) private lockTheSwap {
    uint256 toMarketing = contractTokenBalance.mul(_marketingFee).div(_marketingFee.add(_liquidityFee));  // L165 (target A)
    uint256 toLiquify = contractTokenBalance.sub(toMarketing);                                            // L166

    uint256 half = toLiquify.div(2);                                                                       // L168
    uint256 otherHalf = toLiquify.sub(half);                                                                // L169

    uint256 initialBalance = address(this).balance;                                                        // L171

    uint256 toSwapForEth = half.add(toMarketing);                                                           // L173
    swapTokensForEth(toSwapForEth);                                                                         // L174

    uint256 fromSwap = address(this).balance.sub(initialBalance);                                           // L176
    uint256 newBalance = fromSwap.mul(half).div(toSwapForEth);                                               // L177 (target B)

    addLiquidity(otherHalf, newBalance);                                                                     // L179

    emit SwapAndLiquify(half, newBalance, otherHalf);                                                        // L181

    sendETHToMarketing(fromSwap.sub(newBalance));                                                            // L183
}
```

**relevant_statements: 7** (union, finding-level)
| 라인 | 내용 | category |
|---|---|---|
| 165 | target A 자체 — `contractTokenBalance`/`_marketingFee`/`_liquidityFee` 전부 자연 종료점 | target |
| 166 | `uint256 toLiquify = contractTokenBalance.sub(toMarketing);` | a — member B의 `half` 상류 |
| 168 | `uint256 half = toLiquify.div(2);` | a — member B 직접 피연산자 |
| 171 | `uint256 initialBalance = address(this).balance;` | a — `fromSwap`의 상류 |
| 173 | `uint256 toSwapForEth = half.add(toMarketing);` | a — member B 직접 피연산자 |
| 176 | `uint256 fromSwap = address(this).balance.sub(initialBalance);` | a — member B 직접 피연산자 |
| 177 | target B 자체 | target |

**L174(`swapTokensForEth(toSwapForEth)`)는 제외** — 일반 statement(조건문 아님)라 closure의 어떤 추적 대상도 정의하지 않음(`fromSwap`은 L176에서 `address(this).balance`의 재읽기로 정의되지, `swapTokensForEth`의 반환값을 통해서가 아님) — `112_H_01`의 `pool.handleLpTokenTransfer` 제외와 동일 논리. **L169(`otherHalf = toLiquify.sub(half)`)도 제외** — 어느 member의 relation에도 `otherHalf`가 안 나타남.

**require/revert 재점검**: `swapAndLiquify`에는 require/revert가 없음(확인 완료).

**unique_variables: 11** (union, finding-level — member A 4개 전부 member B 11개에 포함)
`toMarketing`(local, target A), `newBalance`(local, target B), `contractTokenBalance`(param), `_marketingFee`(state), `_liquidityFee`(state), `toLiquify`(local), `half`(local), `toSwapForEth`(local), `initialBalance`(local), `address(this).balance`(전역 값, L171/L176 두 지점에서 읽지만 한 번만 셈), `fromSwap`(local)

**entities_considered (breadth)**: `.mul()/.div()/.add()/.sub()`(SafeMath) — generic case note, 미포함. 다른 함수/컨트랙트 참조 없음 — `swapTokensForEth`/`addLiquidity`/`sendETHToMarketing`은 closure에 아예 안 들어옴(L174 제외 근거와 동일). Member A는 target statement 하나로 완결(Level 0), Member B는 같은 함수 내 6개 statement에 의존(Level 1) — finding-level 최댓값 채택.

**breadth_recount: 1**

---

## web3bugs_35_H_10 — @Post (multi-member, 2 clauses)

**Intent**:
- Member A: `reserve0(Entry) - reserve0(Exit) == amount0`
- Member B: `reserve1(Entry) - reserve1(Exit) == amount1`

버그: `burn()`이 `reserve0`/`reserve1`을 감산할 때 실제로 이체되는 전체 금액(`amount0`/`amount1`, principal+fees)이 아니라 fees 성분만(`amount0fees`/`amount1fees`) 뺀다(L264-265) — `reserve0`/`reserve1`이 실제 BentoBox 잔고보다 커져서 이후 `mint()`/`_updateReserves()`의 `require(reserve<=balance)`류 체크가 결국 깨진다.

- `target_function`: `burn(bytes calldata data) public override lock returns (IPool.TokenAmount[] memory withdrawnAmounts)`, `evaluation/RQ1/target_contracts_original/web3bugs_35_H_10.sol` L231–272 (42 lines, require/revert 없음)
- attach: `@Post`(함수 exit), attach line 없음(Post 관례) — 둘 다 L271(`emit Burn`) 직후 텍스트 위치

**함수 전체**:
```solidity
function burn(bytes calldata data) public override lock returns (IPool.TokenAmount[] memory withdrawnAmounts) {
    (int24 lower, int24 upper, uint128 amount, address recipient, bool unwrapBento) = abi.decode(
        data,
        (int24, int24, uint128, address, bool)
    );                                                                          // L232-235

    uint160 priceLower = TickMath.getSqrtRatioAtTick(lower);                    // L237
    uint160 priceUpper = TickMath.getSqrtRatioAtTick(upper);                    // L238
    uint160 currentPrice = price;                                               // L239

    unchecked {
        if (priceLower < currentPrice && currentPrice < priceUpper) liquidity -= amount;  // L241-242 (무관, 제외 — liquidity는 이 relation과 무관)
    }

    (uint256 amount0, uint256 amount1) = _getAmountsForLiquidity(
        uint256(priceLower),
        uint256(priceUpper),
        uint256(currentPrice),
        uint256(amount)
    );                                                                          // L245-250

    (uint256 amount0fees, uint256 amount1fees) = _updatePosition(msg.sender, lower, upper, -int128(amount)); // L252

    unchecked {
        amount0 += amount0fees;                                                 // L254-257
        amount1 += amount1fees;
    }

    withdrawnAmounts = new TokenAmount[](2);                                     // L259 (무관, 제외)
    withdrawnAmounts[0] = TokenAmount({token: token0, amount: amount0});         // L260 (무관, 제외)
    withdrawnAmounts[1] = TokenAmount({token: token1, amount: amount1});         // L261 (무관, 제외)

    unchecked {
        reserve0 -= uint128(amount0fees);                                       // L264 (target A, BUGGY)
        reserve1 -= uint128(amount1fees);                                       // L265 (target B, BUGGY)
    }

    _transferBothTokens(recipient, amount0, amount1, unwrapBento);              // L268 (무관, 제외)

    nearestTick = Ticks.remove(ticks, lower, upper, amount, nearestTick);       // L270 (무관, 제외)
    emit Burn(msg.sender, amount0, amount1, recipient);                         // L271
}
```

**relevant_statements: 9** (union, finding-level — Member A/B가 동일한 상류 체인을 공유)
| 라인 | 내용 | category |
|---|---|---|
| 232-235 | `(lower, upper, amount, recipient, unwrapBento) = abi.decode(data, ...);` | a |
| 237 | `priceLower = TickMath.getSqrtRatioAtTick(lower);` | a |
| 238 | `priceUpper = TickMath.getSqrtRatioAtTick(upper);` | a |
| 239 | `currentPrice = price;` | a |
| 245-250 | `(amount0, amount1) = _getAmountsForLiquidity(priceLower, priceUpper, currentPrice, amount);` | a |
| 252 | `(amount0fees, amount1fees) = _updatePosition(msg.sender, lower, upper, -int128(amount));` | a |
| 254-257 | `unchecked { amount0 += amount0fees; amount1 += amount1fees; }` | a |
| 264 | target A 자체 | target |
| 265 | target B 자체 | target |

**L241-242(`if(...) liquidity -= amount;`)는 제외** — `liquidity`는 이 relation(reserve0/reserve1) 어느 쪽과도 데이터 의존이 없음(별도 회계 변수).

**require/revert 재점검**: `burn()`에는 require/revert가 없음(확인 완료).

**unique_variables: 15** (union, finding-level)
`reserve0`(state, target A), `reserve1`(state, target B), `amount0`(local), `amount1`(local), `amount0fees`(local), `amount1fees`(local), `priceLower`(local), `priceUpper`(local), `currentPrice`(local), `price`(state), `lower`(local), `upper`(local), `amount`(local), `msg.sender`(전역 값 — L252 콜의 인자, 그 콜이 이미 closure의 값(amount0fees/amount1fees)을 정의하므로 인자 전부 포함), `data`(param — abi.decode의 인자)

**entities_considered (breadth)**: `_getAmountsForLiquidity`(같은 컨트랙트, internal pure) — step1=no(relation은 `amount0`/`amount1`을 이미 확정된 opaque 값으로 취급, 구체적 principal 공식과 무관 — `62_H_03`의 `earned()`/`rewardPerToken()` 선례와 동일 논리). `_updatePosition`(같은 컨트랙트) — step1=no(같은 이유, `amount0fees`/`amount1fees`의 구체적 fee-accrual 공식과 무관). `TickMath.getSqrtRatioAtTick` — step1=no(`35_H_08` 선례와 동일). 다른 함수/컨트랙트 없음 — closure가 여러 same-function statement(L232-257)에 걸쳐 있어 **Level 1**(`101_H_01` 선례: 다른 함수/컨트랙트가 load-bearing하지 않아도 target 밖의 같은 함수 statement가 있으면 Level 1).

**breadth_recount: 1**

**phase_reviews 원본과의 비교(참고)**: `First Revision/phase_reviews/36_web3bugs_35_H_10/analysis.md`는 옛 A-rule(README §6, pass-through 인자 배제)로 relevant statements=4/unique values=9/breadth=2(Agent B 리뷰가 이미 5→4로 정정)를 도출했다. 이번 B-rule 재도출은 opaque-operand 정지 없이 전체 dependency chain(L232-257)을 추적하고, `_getAmountsForLiquidity`/`_updatePosition`의 구체적 공식은 breadth에서 Step1=No로 판정해(그 결과 breadth가 2→1로 오히려 줄어듦) 최종 9/15/1로 도출된다 — `62_H_03`/`70_H_04`류에서 이미 확립된 "closure는 넓히고 breadth는 opaque-value 취급으로 좁히는" 패턴과 일치.

---

## web3bugs_36_H_02 — @Post

**Intent**: `ibRatio(Entry) * _totalSupply(Entry) == ibRatio * _totalSupply`

버그: `auctionBurn()`이 몰수된 bond를 소각(`_burn`)하면서도 대응하는 언더라잉 인출이 없어 `_totalSupply`만 줄어드는데, `ibRatio`는 그대로라서 잔여 보유자의 담보 비율이 실제로는 올라가야 하는데도 반영되지 않음(`handleFees()`의 dilution 케이스는 이 재계산을 이미 하고 있음 — 그 패턴이 여기 빠짐).

- `target_function`: `auctionBurn(uint256 amount) onlyAuction external override`, `evaluation/RQ1/target_contracts_original/web3bugs_36_H_02.sol` L102–108 (7 lines, require 없음 — `onlyAuction` modifier에만 있음)
- attach: `@Post`(함수 exit), attach line 없음(Post 관례) — `ibRatio`를 쓰는 statement가 함수 안에 아예 없음(missing-update 패턴)

**함수 전체**:
```solidity
function auctionBurn(uint256 amount) onlyAuction external override {
    handleFees();                          // L103 (target, category a — atomic call, ibRatio/_totalSupply의 잠재적 reaching definition)
    _burn(msg.sender, amount);             // L105 (target, category a — atomic call, _totalSupply의 reaching definition)
    emit Burned(msg.sender, amount);       // L107 (무관, 제외)
}
```

**relevant_statements: 2**
| 라인 | 내용 | category |
|---|---|---|
| 103 | `handleFees();` | a — `ibRatio`(및 `_totalSupply`)의 잠재적 reaching definition, 콜리 내부는 atomic(`45_H_01`의 `accrueInterest()`/`42_H_01`의 `accrueDebt(_id)` 선례와 동일 논리) |
| 105 | `_burn(msg.sender, amount);` | a — `_totalSupply`의 reaching definition(atomic, `_burn`이 `_totalSupply -= amount`를 내부에서 수행), 함수 안에서 `ibRatio`/`_totalSupply`가 등장하는 마지막 지점(target) |

**unique_variables: 4**
`ibRatio`(state, target), `_totalSupply`(state, target), `amount`(param — L105 콜의 인자, 그 콜이 이미 closure 값을 정의하므로 인자 전부 포함, §1), `msg.sender`(전역 값 — 같은 이유로 포함)

**OPEN QUESTION (신규, 이번 배치)**: `msg.sender`가 (직접 relation 텍스트에 없음에도) L105 콜의 인자로서 closure에 편입된 결과, `onlyAuction` modifier의 `require(msg.sender == address(auction));`(L245)도 require-overlap 기준(§1: "condition이 참조하는 identifier가 이미 closure 안에 있는 값과 겹치는 경우에만 포함")을 문자 그대로 적용하면 포함 대상이 될 수 있다. 그러나 이 require는 순수 access-control 게이트로, 기존 케이스에서 이런 게이트는 항상 제외돼 왔다(`62_H_10`/`65_H_01` 선례). 문제는 "call-argument로만 편입된 변수"가 require-overlap 판정에서 seed-level 변수와 동등하게 취급돼야 하는지가 규칙 문구에 명시돼 있지 않다는 점 — `112_H_01`의 `require(msg.sender != account,...)` 선례는 `msg.sender`가 relation 텍스트에 직접 나온(`balances[msg.sender]`) seed 변수였던 경우라 이 케이스와 다르다. **잠정 채택**: 이 require는 제외(unique_variables=4 유지) — 순수 access-control 게이트라는 기존 관례를 우선시함. 하지만 이는 규칙을 엄격히 기계적으로 적용하면 포함 쪽으로도 해석 가능하므로, 확정적 해석이 필요.

**require/revert 재점검**: `auctionBurn()` 자체에는 require/revert 없음. `onlyAuction` modifier의 `require(msg.sender == address(auction));`(L245) — 위 OPEN QUESTION 참고, 잠정적으로 제외.

**entities_considered (breadth)**: `handleFees()`(같은 컨트랙트, private) — step1=yes(이 relation의 soundness가 "handleFees가 선택된 시나리오(직전 settlement로부터 경과시간 0)에서 ibRatio/_totalSupply에 정확히 0의 순효과를 낸다"는 사실에 의존 — known-constant-rescue와 유사한 성격의 시나리오 전제), step2=protocol-specific(Basket 고유 fee-dilution 메커니즘), **level=2**. `_burn`(ERC20Upgradeable 상속, generic) — step1=yes지만 generic bucket(표준 ERC20 소각 semantics), case note로만, 미포함.

**breadth_recount: 2**

**phase_reviews 원본과의 비교**: `First Revision/phase_reviews/37_web3bugs_36_H_02/analysis.md`(옛 A-rule)는 relevant statements=2/unique values=3(msg.sender 제외)/breadth=2를 도출했다. 이번 B-rule 재도출은 relevant statements=2(동일)로 일치하지만, call-argument 포함 규칙(`29_H_08`/`79_H_02` 선례)에 따라 `msg.sender`를 재포함해 unique_variables=4(원본 3)로 정정 — breadth는 2로 동일.

---

## numscout_WANGMI — @During

**Intent**: `tokensForLiquidity(Before) < tokensForLiquidity(After)`

버그: `_transfer`의 sell-분기(L428)에서 `fees.mul(sellLiquidityFee).div(sellTotalFees)`가 정수 나눗셈으로 내림되면서, `fees`가 작을 때 이 몫이 0으로 내려가 `tokensForLiquidity`가 증가하지 않을 수 있음(Numscout `precision_loss_trend`).

- `target_function`: `_transfer(address _from, address to, uint256 amount) internal override`. **소스 경로 참고**: `evaluation/RQ1/target_contracts_original/numscout_WANGMI.json`이 `.sol`이 아니라 case JSON과 동일한 contraction 이벤트-로그 포맷으로만 존재 — 라인 번호가 정확히 일치함을 직접 대조 확인한 평문 소스 `Dataset/Numscout/contraction/div_in_path/WANGMI_contraction.sol`을 대신 사용. L383–445 (63 lines, require 5개)
- `attach_line`: L428 (rel.pos = (428-383)/62 ≈ 0.726)

**함수 전체**:
```solidity
function _transfer(address _from, address to, uint256 amount) internal override {
    require(_from != address(0), "transfer from the zero address");                                          // L384
    require(to != address(0), "transfer to the zero address");                                                // L385
    require(amount <= maxTxLimit || isExcludedFromTxLimit[_from] || isExcludedFromTxLimit[to], "Tx Amount too large"); // L386
    require(balanceOf(to).add(amount) <= maxWalletLimit || isExcludedFromWalletLimit[to], "Transfer will exceed wallet limit"); // L387
    require(isLaunched || isExcludedFromFees[_from] || isExcludedFromFees[to], "Waiting to go live");          // L388
    require(!isBlacklisted[_from], "Sender is blacklisted");                                                   // L389

    if(amount == 0) {                                                                                          // L391
        super._transfer(_from, to, 0);
        return;
    }

    uint256 totalTokensForFee = tokensForLiquidity + tokensForTax;                                             // L396
    bool canSwap = totalTokensForFee >= swapAtAmount;                                                          // L397

    if(                                                                                                        // L399-403
        _from != uniswapV2Pair &&
        canSwap &&
        !swapping
    ) {
        swapping = true;                                                                                       // L404 (무관, 제외 — 아래 참고)
        swapBack(totalTokensForFee);                                                                            // L405
        swapping = false;                                                                                       // L406
    } else if(
        _from == uniswapV2Pair &&
        to != uniswapV2Pair &&
        block.number < launchBlock + 2 &&
        !isExcludedFromFees[to]
    ) {
        _setBlacklist(to, true);
    }

    bool takeFee = !swapping;                                                                                  // L416

    if(isExcludedFromFees[_from] || isExcludedFromFees[to]) {                                                  // L418
        takeFee = false;                                                                                        // L419
    }

    if(takeFee) {                                                                                               // L422
        uint256 fees;

        if (to == uniswapV2Pair) {                                                                              // L425
            uint256 sellTotalFees = sellLiquidityFee.add(sellTxFee);                                            // L426
            fees = amount.mul(sellTotalFees).div(100);                                                          // L427
            tokensForLiquidity = tokensForLiquidity.add(fees.mul(sellLiquidityFee).div(sellTotalFees));         // L428 (target)
            tokensForTax = tokensForTax.add(fees.mul(sellTxFee).div(sellTotalFees));
        }
        else {
            uint256 buyTotalFees = buyLiquidityFee.add(buyTxFee);
            fees = amount.mul(buyTotalFees).div(100);
            tokensForLiquidity = tokensForLiquidity.add(fees.mul(buyLiquidityFee).div(buyTotalFees));
            tokensForTax = tokensForTax.add(fees.mul(buyTxFee).div(buyTotalFees));
        }

        if(fees > 0){
            super._transfer(_from, address(this), fees);
            amount = amount.sub(fees);
        }
    }

    super._transfer(_from, to, amount);
}
```

**relevant_statements: 19** — "atomic call이 tracked state var를 갱신한다"는 규칙(`45_H_01`/`42_H_01`/`36_H_02` 선례)이 **함수 안의 다른 함수(`swapBack`)를 거쳐 재귀적으로 적용된 사례** — `swapBack()`이 내부에서 `tokensForLiquidity -= liquidityTokens.mul(2)`를 수행하므로, target(L428)의 "Before" 값 자체가 `swapBack()` 호출 여부(L399-403의 조건)에 의존한다.

| 라인 | 내용 | category |
|---|---|---|
| 384 | `require(_from != address(0), ...)` | c — `_from` overlap |
| 385 | `require(to != address(0), ...)` | c — `to` overlap |
| 386 | `require(amount <= maxTxLimit \|\| isExcludedFromTxLimit[_from] \|\| isExcludedFromTxLimit[to], ...)` | c — `amount`/`_from`/`to` overlap |
| 387 | `require(balanceOf(to).add(amount) <= maxWalletLimit \|\| isExcludedFromWalletLimit[to], ...)` | c — `to`/`amount` overlap |
| 388 | `require(isLaunched \|\| isExcludedFromFees[_from] \|\| isExcludedFromFees[to], ...)` | c — `_from`/`to`/`isExcludedFromFees` overlap |
| 389 | `require(!isBlacklisted[_from], ...)` | c — `_from` overlap |
| 396 | `totalTokensForFee = tokensForLiquidity + tokensForTax;` | a |
| 397 | `canSwap = totalTokensForFee >= swapAtAmount;` | a |
| 399-403 | `if(_from != uniswapV2Pair && canSwap && !swapping)` | b — L405(tokensForLiquidity 잠재적 재정의)/L406(swapping 재정의)를 gate |
| 405 | `swapBack(totalTokensForFee);` | a — `tokensForLiquidity`의 잠재적 reaching definition(atomic call) |
| 406 | `swapping = false;` | a — `takeFee`(L416)가 읽는 `swapping`의 reaching definition |
| 416 | `takeFee = !swapping;` | a |
| 418 | `if(isExcludedFromFees[_from] \|\| isExcludedFromFees[to])` | b — L419를 gate |
| 419 | `takeFee = false;` | a |
| 422 | `if(takeFee)` | b — target을 구조적으로 gate |
| 425 | `if (to == uniswapV2Pair)` | b — target을 구조적으로 gate |
| 426 | `sellTotalFees = sellLiquidityFee.add(sellTxFee);` | a |
| 427 | `fees = amount.mul(sellTotalFees).div(100);` | a |
| 428 | target 자체 | target |

**L404(`swapping = true;`)는 제외** — L406(`swapping = false;`)이 사이에 다른 분기 없이 곧바로 덮어써서 L416 시점의 reaching definition이 아님(dead store).

**unique_variables: 22**
`tokensForLiquidity`(state, target), `fees`(local), `sellLiquidityFee`(state), `sellTotalFees`(local), `sellTxFee`(state), `amount`(param), `takeFee`(local), `to`(param), `swapping`(state), `canSwap`(local), `totalTokensForFee`(local), `tokensForTax`(state), `swapAtAmount`(state), `_from`(param), `uniswapV2Pair`(state), `isExcludedFromFees`(state, mapping container — index `_from`/`to` intent 텍스트에 안 나옴), `maxTxLimit`(state), `isExcludedFromTxLimit`(state, mapping container), `isExcludedFromWalletLimit`(state, mapping container), `maxWalletLimit`(state), `isLaunched`(state), `isBlacklisted`(state, mapping container)

**entities_considered (breadth)**: `swapBack()`(같은 컨트랙트, private) — step1=no(이 relation은 `tokensForLiquidity`의 "Before" 값이 구체적으로 얼마인지와 무관하게, target statement 자신의 증가분만 검사 — `swapBack`의 정확한 회계 공식이 바뀌어도 relation의 타당성 자체는 그대로, `62_H_03`의 `earned()`/`rewardPerToken()` 선례와 동일 논리). `balanceOf(to)`(같은 컨트랙트, L387 require의 피연산자) — step1=no. 다른 함수/컨트랙트 없음 — closure가 여러 same-function statement에 걸쳐 있어 **Level 1**.

**breadth_recount: 1**

**require/revert 재점검**: `_transfer()`의 require 6개(L384-389) 전부가 closure-overlap을 통과해 포함됨 — `_from`/`to`/`amount`가 여러 경로(L399-403의 gate, L425/427의 target 상류 체인)로 이미 closure 깊숙이 들어와 있어서(`42_H_01`의 `_id`가 여러 require를 관통한 선례와 동일 패턴, 다만 이번엔 6개 전부라는 점에서 더 극단적).

---

## numscout_Nokon — @During

**Intent**: `amountToBuy * ethRateFix >= msg.value * 250000`

버그: `amountToBuy = msg.value / ethRateFix * calculateRate()`가 나눗셈을 먼저 수행(division-first)해서 정밀도 손실 — `msg.value`가 `ethRateFix`보다 작을 때 `amountToBuy`가 0으로 내려감(사용자가 토큰을 못 받음).

- `target_function`: `buy() public payable`. **소스 경로 참고**: `evaluation/RQ1/target_contracts_original/numscout_Nokon.json`이 `.sol`이 아니라 contraction 이벤트-로그 포맷으로만 존재 — 라인 번호가 정확히 일치함을 직접 대조 확인한 평문 소스 `Dataset/Numscout/contraction/exchange_problem/Nokon_contraction.sol`을 대신 사용. L48–61 (14 lines, require 3개)
- `attach_line`: L51 (rel.pos = (51-48)/13 ≈ 0.231)

**함수 전체**:
```solidity
function buy() public payable {
    require(presell, "presell is closed");                                     // L49 (무관, 제외)
    uint256 minBuy = 50000000000000000;                                        // L50 (무관, 제외)
    uint256 amountToBuy = msg.value / ethRateFix * calculateRate();            // L51 (target)
    uint256 dexBalance = balanceOf(address(this));                             // L52 (무관, 제외)
    require(msg.value >= minBuy, "minimum buy is 0.05 eth");                   // L53 (무관, 제외 — target 이후)
    require(amountToBuy < dexBalance, "not enough token in reserve");          // L54 (무관, 제외 — target 이후)

    balances[address(this)] = balances[address(this)] - amountToBuy;           // L57 (무관, 제외)
    balances[msg.sender] = balances[msg.sender] + amountToBuy;                 // L58 (무관, 제외)
    emit Transfer(address(this), msg.sender, amountToBuy);                     // L59 (무관, 제외)
    emit Bought(amountToBuy);                                                  // L60 (무관, 제외)
}
```

**relevant_statements: 1**
| 라인 | 내용 | category |
|---|---|---|
| 51 | target 자체 — `msg.value`/`ethRateFix`/`calculateRate()` 전부 자연 종료점(callee atomic) | target |

**L49(require(presell,...))는 제외** — `presell`이 closure와 안 겹침. **L53/L54(require 2개)는 제외** — target(L51)보다 **뒤**에 있어서, `@During`이 검사하는 시점(L51 실행 시점)에는 아직 실행되지 않은 statement이므로 애초에 "target에 도달하는 경로" 밖(overlap 여부와 무관하게 시간적으로 제외).

**unique_variables: 3**
`amountToBuy`(local, target), `ethRateFix`(state), `msg.value`(전역 값)

**require/revert 재점검**: 위 표에 반영됨 — 함수 안의 require 3개 모두 closure와 무관하거나(L49) target 이후(L53/L54)라 전부 제외.

**entities_considered (breadth)**: `calculateRate()`(같은 컨트랙트, private) — **known-constant rescue**(§2): 이 relation의 리터럴 `250000`은 `calculateRate()`의 최하위 티어 반환값을 오프라인으로 그대로 가져온 것 — 이 리터럴의 도출 타당성 자체가 `calculateRate()`의 구체적 tier 로직(잔고 임계값별 666666/333333/250000 분기)에 의존하므로 step1=yes, step2=protocol-specific(Nokon 고유의 tiered-rate 스킴), **level=2**.

**breadth_recount: 2**

---

## flyinointment_SwordCrowdsale — @Post

**Intent**: `weiRaised(Entry) > weiRaised(Exit)`

버그: `refundMoney()`가 기여자에게 ETH를 환불(`_address.send(amount)`)하면서도 전역 모금액 장부 `weiRaised`를 전혀 갱신하지 않음(missing-update) — 환불된 만큼 컨트랙트에 ETH가 영구히 갇힌다.

- `target_function`: `refundMoney(address payable _address) public onlyOwner`. **소스 경로 참고**: `evaluation/RQ1/target_contracts_original/numscout_SwordCrowdsale.json`이 `.sol`이 아니라 contraction 이벤트-로그 포맷으로만 존재(참고: 이 case_id는 `flyinointment_SwordCrowdsale`이지만 target_contracts_original 파일명은 `numscout_SwordCrowdsale.json`) — 라인 번호가 정확히 일치함을 직접 대조 확인한 평문 소스 `Dataset/Numscout/contraction/greedy_contract/SwordCrowdsale_contraction.sol`을 대신 사용. L75–82 (8 lines, require 없음 — `onlyOwner`에만 있음)
- attach: `@Post`(함수 exit), attach line 없음(Post 관례) — `weiRaised`를 쓰는 statement가 함수 안에 아예 없음(missing-update 패턴)

**함수 전체**:
```solidity
function refundMoney(address payable _address) public onlyOwner {
    uint256 amount = contributorList[_address].contributionAmount;             // L76
    if (amount > 0 && _address.send(amount)) {                                  // L77 (target)
        contributorList[_address].contributionAmount = 0;                      // L78 (무관, 제외)
        contributorList[_address].tokensIssued = 0;                            // L79 (무관, 제외)
    }
}
```

**relevant_statements: 2**
| 라인 | 내용 | category |
|---|---|---|
| 76 | `uint256 amount = contributorList[_address].contributionAmount;` | a |
| 77 | `if (amount > 0 && _address.send(amount))` | c — independent constraint: 이 relation("weiRaised가 감소해야 한다")이 성립을 요구하는 이유 자체가 여기서 `amount`(ETH)가 실제로 컨트랙트 밖으로 나간다는 사실(`_address.send(amount)`) — `62_H_03`/`62_H_10`의 transfer-statement rescue와 동일 논리 |

**L78/L79는 제외** — `contributorList[...]`의 다른 필드를 0으로 리셋하는 로직이라 `weiRaised`와 데이터 의존 없음.

**unique_variables: 4**
`weiRaised`(state, target), `amount`(local), `contributorList[_address].contributionAmount`(state, mapping+struct — index `_address`가 intent 텍스트에 안 나오므로 필드 경로까지만 컨테이너로 셈), `_address`(param — L77의 `.send()` 콜 receiver로서 값 취급되어 별도로 셈, §1 method-call receiver 규칙)

**require/revert 재점검**: `refundMoney()` 자체에는 require/revert 없음. `onlyOwner` modifier의 소유자 확인 require는 조건이 closure와 안 겹쳐서 제외.

**entities_considered (breadth)**: `_address.send(amount)` — 네이티브 EVM 저수준 호출(커스텀 함수 아님), generic. 다른 함수/컨트랙트 없음 — closure가 L76(같은 함수 다른 statement)을 포함해 **Level 1**.

**breadth_recount: 1**

---

## numscout_BoostToken_operator — @During (multi-member, 2 clauses)

**Intent**:
- Member A (L141 attach): `transfer.arg[0] >= amount * 5 / 12`
- Member B (L142 attach): `transfer.arg[0] >= amount * 2 / 9`

버그: `sendETHToTeam`이 4개 지갑에 ETH를 나눠 보내면서 `amount.div(12).mul(5)`/`amount.div(9).mul(2)`처럼 나눗셈을 먼저 수행(division-first)해서 정밀도 손실 — 의도된 몫(각각 `amount*5/12`, `amount*2/9`)보다 실제 전송액이 작아질 수 있음.

- `target_function`: `sendETHToTeam(uint256 amount) private`. **소스 경로 참고**: `evaluation/RQ1/target_contracts_original/numscout_BoostToken_operator.json`이 `.sol`이 아니라 contraction 이벤트-로그 포맷으로만 존재 — 라인 번호가 정확히 일치함을 직접 대조 확인한 평문 소스 `Dataset/Numscout/contraction/operator_order_issue/BoostToken_contraction.sol`을 대신 사용. L139–144 (6 lines, require 없음)
- `attach_line`: member A L141 (rel.pos = (141-139)/5 = 0.4), member B L142 (rel.pos = (142-139)/5 = 0.6)

**함수 전체**:
```solidity
function sendETHToTeam(uint256 amount) private {
    _devWalletAddress.transfer(amount.div(4));                                  // L140 (무관, 제외)
    _marketingWalletAddress.transfer(amount.div(12).mul(5));                   // L141 (target A)
    _dipWalletAddress.transfer(amount.div(9).mul(2));                          // L142 (target B)
    _marketingWalletAddress2.transfer(amount.div(9));                          // L143 (무관, 제외)
}
```

**relevant_statements: 2** (union, finding-level — 각 member가 자기 자신의 target statement 하나로 완결)
| 라인 | 내용 | category |
|---|---|---|
| 141 | target A 자체 — `amount`(param)/`_marketingWalletAddress`(receiver) 전부 자연 종료점 | target |
| 142 | target B 자체 — `amount`/`_dipWalletAddress`(receiver) 전부 자연 종료점 | target |

**unique_variables: 3** (union)
`amount`(param), `_marketingWalletAddress`(state — member A의 `.transfer()` receiver, §1 method-call receiver 규칙), `_dipWalletAddress`(state — member B의 receiver)

**require/revert 재점검**: `sendETHToTeam()`에는 require/revert가 없음(확인 완료).

**entities_considered (breadth)**: 없음 — `.transfer()`는 네이티브 EVM 저수준 호출, 다른 함수/컨트랙트 참조 없음. 각 member가 target statement 자기 자신만으로 완결(Level 0).

**breadth_recount: 0**

---

## numscout_BoostToken_indivisible — @During (multi-member, 4 clauses)

**Intent** (4개 member 전부 동일 형태): `transfer.arg[0] > 0`
- Member A (L136 attach)
- Member B (L137 attach)
- Member C (L138 attach)
- Member D (L139 attach)

버그: `sendETHToTeam`의 4개 `.transfer()` 호출(`amount.div(4)`, `amount.div(12).mul(5)`, `amount.div(9).mul(2)`, `amount.div(9)`) 각각이 `amount`가 충분히 작으면(예: 나누는 수보다 작을 때) 정수 나눗셈으로 0이 될 수 있음 — 팀 지갑 중 하나 이상이 아무것도 못 받는데도 트랜잭션은 성공.

- `target_function`: `sendETHToTeam(uint256 amount) private`, `evaluation/RQ1/target_contracts_original/numscout_BoostToken_indivisible.sol` L135–140 (6 lines, require 없음)
- `attach_line`: member A L136 (rel.pos = (136-135)/5 = 0.2), member B L137 (0.4), member C L138 (0.6), member D L139 (0.8)

**함수 전체**:
```solidity
function sendETHToTeam(uint256 amount) private {
    _devWalletAddress.transfer(amount.div(4));                                  // L136 (target A)
    _marketingWalletAddress.transfer(amount.div(12).mul(5));                   // L137 (target B)
    _dipWalletAddress.transfer(amount.div(9).mul(2));                          // L138 (target C)
    _marketingWalletAddress2.transfer(amount.div(9));                          // L139 (target D)
}
```

**relevant_statements: 4** (union, finding-level — 각 member가 자기 자신의 target statement 하나로 완결)
| 라인 | 내용 | category |
|---|---|---|
| 136 | target A 자체 | target |
| 137 | target B 자체 | target |
| 138 | target C 자체 | target |
| 139 | target D 자체 | target |

**unique_variables: 5** (union)
`amount`(param), `_devWalletAddress`(state, member A receiver), `_marketingWalletAddress`(state, member B receiver), `_dipWalletAddress`(state, member C receiver), `_marketingWalletAddress2`(state, member D receiver)

**require/revert 재점검**: `sendETHToTeam()`에는 require/revert가 없음(확인 완료).

**entities_considered (breadth)**: 없음 — `.transfer()`는 네이티브 EVM 저수준 호출. 각 member가 자기 target statement만으로 완결(Level 0).

**breadth_recount: 0**

**같은 함수, 다른 케이스와의 관계**: `numscout_BoostToken_operator`와 정확히 같은 `sendETHToTeam` 함수(같은 컨트랙트, 파일명만 `BoostToken_indivisible.sol`/`BoostToken_contraction.sol`로 다름)를 서로 다른 관계(operator-order-issue: `>=` 부등식 2개 vs. indivisible-amount: `>0` 4개)로 프로파일한 자매 케이스.

---

## numscout_HIT — @During

**Intent**: `toGive => msg.value` (grammar의 `Implication` production, `intentValue '=>' intentValue`, `Parser/Solidity.g4:326` — "toGive가 nonzero면 msg.value도 nonzero여야 한다"는 논리적 함의)

버그: `getTokens()`가 `toGive = value + msg.value * 10000000`를 계산해 토큰을 지급하는데, `msg.value == 0`이어도 `toGive`는 `value`(기본 5000e18) 이상으로 nonzero — 대가 지불 없이(free) 토큰을 받을 수 있음.

- `target_function`: `getTokens() payable canDistr onlyWhitelist public`, `evaluation/RQ1/target_contracts_original/numscout_HIT.sol` L54–80 (27 lines, require 1개 — 모디파이어에 2개 더)
- `attach_line`: L69 (rel.pos = (69-54)/26 ≈ 0.577)

**함수 전체**:
```solidity
function getTokens() payable canDistr onlyWhitelist public {
    if (value > totalRemaining) {                                              // L55
        value = totalRemaining;                                                // L56
    }

    require(value <= totalRemaining);                                          // L59

    address investor = msg.sender;                                             // L61

    uint256 toGive = value + msg.value * 10000000;                             // L63

    if (totalRemaining<=200000000e18){                                         // L65
        toGive = value + 10000e18;                                             // L66
    }

    distr(investor, toGive);                                                   // L69 (target)

    if (toGive > 0 && balanceOf(investor)>=100000e18) {                        // L71 (무관, 제외 — target 이후)
        blacklist[investor] = true;
    }

    if (totalDistributed >= totalSupply) {                                     // L75 (무관, 제외 — target 이후)
        distributionFinished = true;
    }

    value = value.div(100000).mul(99999);                                      // L79 (무관, 제외 — target 이후)
}
```

**relevant_statements: 8**
| 라인 | 내용 | category |
|---|---|---|
| 55 | `if (value > totalRemaining)` | b — L56을 gate |
| 56 | `value = totalRemaining;` | a |
| 59 | `require(value <= totalRemaining);` | c — require, `value`/`totalRemaining` 둘 다 이미 closure |
| 61 | `address investor = msg.sender;` | a — target(L69) 콜의 인자 `investor`의 reaching definition |
| 63 | `uint256 toGive = value + msg.value * 10000000;` | a — `toGive`의 최초 정의 |
| 65 | `if (totalRemaining<=200000000e18)` | b — L66(toGive 조건부 재정의)를 gate |
| 66 | `toGive = value + 10000e18;` | a — `toGive`의 조건부 재정의 |
| 69 | target 자체 — `distr(investor, toGive)`, 인자 `investor`/`toGive` 모두 closure | target |

**L71/L75/L79는 제외** — 전부 target(L69)보다 **뒤**에 있어서 During이 검사하는 시점(L69)에는 아직 실행되지 않음(시간적으로 무관, overlap 여부와 무관하게 제외).

**unique_variables: 6**
`toGive`(local, target), `msg.value`(전역 값, seed), `value`(state), `totalRemaining`(state), `investor`(local), `msg.sender`(전역 값 — `msg.value`와 별개 표현으로 구분해서 셈)

**require/revert 재점검**: `canDistr`의 `require(!distributionFinished)`, `onlyWhitelist`의 `require(blacklist[msg.sender] == false)` — 둘 다 조건이 closure와 안 겹쳐서 제외. L59는 위에서 포함.

**entities_considered (breadth)**: `distr(investor, toGive)`(같은 컨트랙트, private) — step1=no(relation은 `toGive`/`msg.value`가 이미 계산된 시점의 관계만 검사, `distr`이 이후 토큰 장부를 어떻게 갱신하는지와 무관). `balanceOf(investor)`(L71) — closure 밖(target 이후). 다른 함수/컨트랙트 없음 — closure가 여러 same-function statement(L55-66)에 걸쳐 있어 **Level 1**.

**breadth_recount: 1**

---

