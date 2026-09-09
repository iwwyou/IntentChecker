> **에이전트에게 작업 시킬 땐 이 파일 대신 [`rq2a_ruleset_current.md`](rq2a_ruleset_current.md)를 주세요.** 이 파일은 논의 과정(여러 번 번복된 판단 포함)이 그대로 섞여 있는 히스토리 기록이고, 위 파일이 최종 합의된 규칙만 깔끔하게 뽑아놓은 버전입니다.

# RQ2-A Fresh Recount 방법론 — Relevant Statements / Unique Variables / Context Breadth 통합

**상태: 방법론만 정리, 아직 케이스 실행 전.** `main.tex`의 `\subsubsection{Specification Requirements}`(1792줄 근처)에 들어갈 세 지표 — Relevant statements, Unique relevant variables, Context breadth — 를 **같은 케이스에 대해 한 번에** fresh하게 재도출하기 위한 문서입니다.

지금까지 `web3bugs_58_H_02`/`101_H_01`/`112_H_01`/`45_H_01`/`29_H_11` 다섯 케이스를 손으로 파면서 relevant statements/unique variables 쪽 규칙을 여러 번 고쳤고(특히 reachability-gate 뒤집기), 그 과정에서 나온 규칙들을 breadth에도 그대로/일관되게 적용해야 한다는 게 확인됐습니다. 그래서 세 지표를 따로 진행하지 않고 한 문서, 한 케이스 단위로 같이 봅니다.

이 문서는 방법론이라 스키마/규칙 정의는 영어로 남기고, 그 규칙이 왜 이렇게 정해졌는지에 대한 설명·검토 코멘트는 한국어로 씁니다.

## 0. 왜 다시 세는가

`dep_structure_pilot_results.md`에서 mechanical(제가 만든 CFG 기반 슬라이서)과 manual(기록된 xlsx 값)을 대조하다가, `58_H_02`에서 처음엔 20/16이 overcount인 줄 알았는데 실제로 README 규칙을 끝까지 따라가 보니 20/16에 근접한 숫자가 다시 나왔습니다. 그 과정에서 두 가지가 분명해졌습니다:

1. **기존에 기록된 숫자(xlsx)를 그대로 믿을 수 없다** — `29_H_11`/`112_H_01`은 post-revision 분석 문서(`phase_reviews`)가 있어서 대조가 됐지만, 나머지 대부분은 그런 문서 자체가 없어서 검증 불가능한 상태였습니다.
2. **규칙 자체도 케이스를 실제로 파봐야 애매한 지점이 드러난다** — reachability gate를 셀지 말지, opaque operand로 취급할지 load-bearing으로 취급할지 같은 판단이 처음 규칙만 봐서는 answer가 안 나오고, 실제 소스를 붙잡고 씨름해야 나왔습니다.

그래서 48개 전체를 한 번에 돌리기 전에, 이미 속속들이 파악한 5개 케이스로 **relevant statements + unique variables + breadth를 동시에** fresh하게 재도출해보고, 방법론이 안정되면 나머지로 넓히자는 계획입니다.

## 1. Context Breadth 전용: Load-bearing 판정 (Step 1 / Step 2)

**이 판정은 이제 Context Breadth(§4, cross-code entity 카운팅)에만 적용됩니다.** Relevant statements / Unique variables는 더 이상 이 판정을 쓰지 않고, §3의 dependency closure 규칙을 씁니다 — 이유는 §3 서두에 정리.

(README §6, 문구 그대로 유지)

- **Step 1 (load-bearing filter)**: 이 entity의 *구체적인* 보장/성질이 바뀌면 target relation의 도출이나 타당성이 바뀌는가? ("만약 이게 아무 값이나 취할 수 있다면"이 아니라, "실제로 의존하고 있는 그 구체적 성질"을 기준으로 판단) — 아니라면 어디에도 안 세고(케이스 노트로도 안 남김), 맞다면 Step 2로.
- **Step 2 (generic vs. protocol-specific)**, Step 1을 통과한 것만: SafeMath나 범용 fixed-point 라이브러리처럼 프로토콜과 무관한 범용 primitive는 case note로만 남기고 breadth엔 안 넣습니다. 이 컨트랙트/프로토콜에 특화된 것만 셉니다.

## 2. Reachability-gate — 더 이상 별도 규칙 아님 (§3에 흡수됨)

`58_H_02` 논의에서 처음엔 "relation이 참조하는 값을 재정의하지 않고 reachability만 gate하는 statement는 배제"였던 규칙을 뒤집기로 결정했었습니다(`if(baseSupply==0){...return;}`, `if(performanceFee>0)` 등을 relevant statement로 셈). 이후 §3에서 relevant statements 규칙을 **data + control dependency closure**로 전면 재정의하면서, reachability gate는 target statement의 control dependency 중 하나로 **자동으로 포함**됩니다 — 더 이상 "뒤집힌 특별 규칙"이 아니라 closure 원칙의 자연스러운 결과입니다. 별도로 `reachability_gate_reversal_applied` 플래그를 남길 필요 없음(그냥 control dependency로 기록).

Breadth 쪽(cross-function/cross-contract를 gate하는 경우, 예: `112_H_01`의 `if(lpGauge!=address(0))`가 `userCheckpoint` 호출을 gate)은 여전히 §1의 Step 1/Step 2로 판단하되, "reachability gate라서 자동 제외"는 이제 없다는 점만 유지 — 즉 gate 조건이 cross-code entity를 참조하면 그 entity 자체가 Step 1/2를 통과하는지로 판단합니다.

## 3. Relevant Statements / Unique Variables — Dependency Closure 규칙 (B안 채택)

### 3.0 왜 이렇게 바뀌었는가

기존에는 "relation이 값을 opaque operand로 취급하는지(→ 추적 중단) 아니면 그 계산 방식에 의존하는지(→ 계속 추적)"를 Step 1식으로 케이스마다 판단했습니다(`29_H_11`의 `liquidity`/`_totalSupply`를 opaque로 본 것이 대표적 예). 그런데 이 "opaque operand"와 "load-bearing operand"를 가르는 경계 자체가 기계적으로 정의되지 않고, 결국 "이 finding이 검증하려는 것과 관련 있는가"라는 사람의 사후적 semantic 판단에 의존한다는 문제가 드러났습니다(`amount0`은 왜 추적하고 `liquidity`는 왜 멈추는지에 대한 원칙적 답이 없었음).

그래서 **정지 규칙을 없애고, intent가 참조하는 값에서 출발해 도달 가능한 data/control dependency를 함수 내부에서 자연 종료점(natural termination point)까지 전부 따라가는 것으로 통일**합니다. 이렇게 하면:
- 판단 개입이 최소화되어 재현 가능
- 이미 만든 mechanical CFG 슬라이서의 원래 동작(opaque-operand 예외를 넣기 전)과 자연스럽게 일치 — cross-check가 더 의미 있어짐
- §2의 reachability-gate 뒤집기도 별도 규칙 없이 자동으로 흡수됨

**주의(중요)**: 이건 "developer가 최소한 이해해야 할 문장 수"를 재는 게 아니라 **"intent와 관련된 intraprocedural dependency context의 크기"**를 재는 것으로 metric의 의미 자체가 바뀝니다. `main.tex`의 서술은 사용자가 직접 수정할 예정.

### 3.1 정의

Relevant statement = intent(target relation)가 참조하는 값들에서 시작해, 그 값들의 reaching definition과 그 정의가 사용하는 값들을 재귀적으로(backward data-dependence) 따라가고, 각 경로마다 control-dependence closure(그 정의/도달 가능성을 gate하는 모든 조건문)까지 포함한, 함수 내부의 모든 statement. Target statement 자신도 포함.

```
seed = { intent가 참조하는 identifier/expression 전부 }
worklist = seed
repeat:
  for v in worklist:
    - v의 reaching definition 문장을 relevant statement로 추가
    - 그 정의문의 RHS에 나오는 모든 identifier를 worklist에 추가
    - 그 정의문(또는 그 정의로 도달하는 경로)을 gate하는 모든 if/for 조건을 relevant statement로 추가,
      그 조건식에 나오는 identifier도 worklist에 추가
until fixpoint
```

### 3.2 자연 종료점 (Termination points) — 명시

다음에 도달하면 그 지점에서 멈춥니다(더 이상 거슬러 올라가지 않음, 단 그 지점 자체는 unique variable로는 셈):

- **Literal / constant**
- **함수 파라미터** (그 함수 스코프 안에서는 정의문이 없으므로 자연 종료)
- **전역/환경 값** (`msg.sender`, `block.timestamp`, `address(this)` 등)
- **State variable read**로, 현재 함수(§3.3 참고) 내부에 그 state var에 대한 reaching write가 없는 경우 — 있으면 그 write까지 계속 추적
- **함수 호출의 반환값**: 호출문 자체(및 인자로 쓰인 값들)는 relevant statement/추적 대상에 포함하지만, callee 본문 안으로는 들어가지 않고 atomic 처리(호출 자체는 §1 Step1/Step2로 breadth 쪽에서 별도 판정)
- **Loop closure**: §3.4 참고

### 3.3 Modifier는 같은 함수 스코프로 취급

Target 함수에 걸린 modifier의 본문은 별도 함수 호출(atomic 처리 대상)이 아니라 **같은 함수의 일부**로 간주하고 dependency closure를 그대로 따라갑니다(예: modifier가 state var를 읽거나 쓰면 그 문장도 target 함수 안에 인라인된 것처럼 추적). Breadth 판정에서도 Level 1(same-function)로 취급.

### 3.4 Loop / SCC closure

Relevant value가 loop 안에서 정의되거나 갱신되는 경우(예: `58_H_02`의 `minLpPriceFactor`처럼 반복마다 갱신):

- loop body 안에서 tracked variable에 도달하는 **모든** assignment/update 문장을 relevant statement로 포함 (단일 정의로 뭉뚱그리지 않음 — 매 iteration의 갱신이 서로 다른 relevant statement)
- loop의 iteration control(`init`/`cond`/`incr`, 또는 `for`/`while`의 조건식)은 control dependency로 포함 — 단 loop index 변수 자체는 기존 규칙대로 unique variable로 안 셈(§3.5)
- loop 내부의 다른 조건문이 tracked value의 특정 정의 경로를 gate하면 그것도 포함(3.1의 일반 규칙과 동일)
- loop 진입 전 초기값(pre-loop initialization)도 정의문이면 포함
- `dependency_depth`(SCC condensation 기반 통계)는 여전히 §9.5(다른 문서)로 미룸 — 이건 relevant-statement counting 자체와는 별개의 부가 통계

### 3.5 Unique variables 예외 규칙

- bare `return expr;`의 `returnExpression`은 안 셈(named return variable이면 셈)
- loop index 변수 자체는 안 셈(container나 추출된 값은 셈)
- **Mapping/struct index (신규 확정)**: intent 또는 추적 과정에서 나온 접근이 `container[index]` 형태일 때
  - `index`가 identifier/variable(예: `balances[msg.sender]`)이면, **그 구체적 인스턴스**(`balances[msg.sender]`)를 하나의 unique value로 셈 — index 자체(`msg.sender`)도 별도 unique variable로 셈
  - `index`가 literal(예: `balances[1]`)이면, 구체적 인스턴스 대신 **컨테이너 자체**(`balances`)를 unique variable로 셈 (literal index는 "이 특정 슬롯"을 의미론적으로 구분해서 추적할 이유가 약하다고 판단)

**⚠️ OPEN QUESTION (에이전트 배치 작업 중 발견, 미확정)** — 위 두 갈래(identifier/literal)로 다 안 덮이는 경우 2개:
  1. **Named constant를 index로 쓸 때** (예: `112_H_01`의 `currentAddresses[_LP_GAUGE]`, `_LP_GAUGE`는 `bytes32 internal constant`) — 문법적으로는 identifier지만 값이 고정이라 의미상 literal에 가까움. 어느 쪽으로 취급할지 미정.
  2. **Loop 변수로 index할 때** (예: `58_H_02`의 `tvls[i]`/`baseTvls[i]`, `i`는 for-loop 인덱스) — `i` 자체는 위 규칙대로 안 세지만, 그럼 `tvls[i]`를 "identifier index"로 구체적 인스턴스 취급할지 아니면 container(`tvls`)만 셀지 불명확. Container-only가 사실상 유일하게 말이 되는 해석으로 보이지만(그렇지 않으면 반복마다 다른 "인스턴스"가 무한정 생김), 명시적으로 확정된 적은 없음.

두 사례 다 `dep_structure_pilot_results.md`의 해당 케이스 섹션에서 일단 조건부(제 추천은 두 경우 다 "literal처럼 취급, container만 셈")로 처리하고 OPEN QUESTION으로 표시해뒀습니다 — 확정되면 이 문단 지우고 위 규칙에 "constant/loop-index는 literal과 동일 취급" 한 줄 추가.

### 3.6 함수 호출 / receiver

함수 호출은 atomic — 함수 이름 자체는 relevant statement/unique variable로 안 세고, load-bearing/protocol-specific 판정(§1)을 거쳐 "Additional functions/contracts required"로 별도 기록. 단 method-call의 receiver(`x.foo()`의 `x`)는 값으로 취급해 일반 규칙대로 추적(함수 이름과는 다른 대상).

### 3.7 Multi-member(During/Post set)

finding-level로 합산해서 하나의 숫자로 기록(개별 member 값도 내부적으로 남겨두되, 보고는 finding 단위) — 기존 결정 유지.

## 4. Context Breadth

```
Level 0 = target statement/expression only
Level 1 = same-function context
Level 2 = other function(s) in same contract/library
Level 3 = cross-contract/library context
```

(Level 4였던 "external protocol/domain specification"은 이미 별도 축("External specification required" Yes/No)으로 분리되어 있으므로 여기서 다시 안 씀.)

**Breadth = 위 §1의 2단계 판정을 통과한 entity 중 가장 넓은 레벨.** relevant statements/unique variables와 같은 Step 1/Step 2 판정을 재사용하므로, 이 세 지표는 사실 하나의 분석 과정에서 자연스럽게 같이 나옵니다 — relevant statement를 하나씩 판정하면서 그게 함수 내부 값인지(Level 0-1), 같은 컨트랙트의 다른 함수인지(Level 2), 다른 컨트랙트인지(Level 3)를 같이 기록하면 됩니다.

Multi-member는 §3과 동일하게 finding-level 하나로(`29_H_11`의 analysis.md가 combined (A)+(B) 세트에 "Context breadth: 2" 하나만 기록한 선례를 따름) — 다만 어느 member가 그 최댓값을 만들었는지는 내부 기록에 남깁니다.

## 5. 추가로 같이 기록할 것: 함수 라인/attach 위치

- `target_function_start_line` / `end_line` / `total_lines` (원본 소스 `target_contracts_original/` 기준)
- `@During`만: `attach_line`(target statement의 원본 라인)과 `relative_position = (attach_line - start_line) / (end_line - start_line)`. multi-member면 member마다 따로 기록(이건 breadth와 달리 finding-level로 합칠 이유가 없는, statement 각각의 위치 정보라서).
- `@Post`: attach line 없음(정의상 함수 진입/종료 시점), 대신 함수 전체 길이는 비교를 위해 기록.

비율(%)만 보면 안 됩니다 — 6줄짜리 함수의 80%와 78줄짜리 함수의 80%는 의미가 다르니, raw 라인 번호와 비율을 같이 남깁니다.

## 6. 케이스별 기록 포맷

```
case_id
target_function_start_line / end_line / total_lines
attach_line / relative_position          # @During only, per member if a set

relevant_statements:
  - line, text, category (a|b|c), justification (1 line)
unique_variables: [list]

entities_considered:                     # every cross-code entity examined
  - name/description
    step1_load_bearing: yes/no + one-line justification
    step2_bucket: generic | protocol-specific   # only if step1 = yes
    level: 1|2|3                                 # only if counted
    reachability_gate_reversal_applied: yes/no

relevant_statements_recount: N
unique_variables_recount: N
breadth_recount: 0|1|2|3

recorded_xlsx: {relevant_statements: N, unique_values: N, context_breadth: 0-3}
discrepancy: none | <tag + one-line note>
```

Discrepancy tag는 `dep_structure_analysis_design.md` §5의 것을 재사용하고, breadth 전용으로 필요하면 `reachability_gate_rule_change` / `generic_vs_protocol_specific_reclassification`을 추가로 씁니다.

## 7. 진행 순서 (합의된 것, B안 반영)

1. 이 문서 작성/개정 (완료 — Step 1/2는 breadth 전용으로 축소, relevant statements/unique variables는 §3의 dependency closure로 전면 교체)
2. `dep_structure_pilot.py`(mechanical CFG 슬라이서)는 이제 **manual 숫자를 만드는 도구가 아니라 별도 cross-check 도구**로만 씁니다. Manual 재도출은 이 문서(§3)의 규칙을 직접 소스에 적용해서 손으로/에이전트로 진행 — `58_H_02`/`101_H_01`에서 이미 했던 fresh-recount 방식 그대로, 이번엔 B 규칙 기준으로. **먼저 `web3bugs_29_H_11`부터**(이번 논의의 실제 예시였던 케이스) 다시 도출하고, 그다음 같은 opaque-operand 예외 전례를 썼던 `59_H_04`/`3_H_04`, 그리고 나머지 두 pilot 케이스(`112_H_01`, `45_H_01`)도 B 기준으로 재확인.
3. 각 케이스의 manual 재도출이 끝나면, `dep_structure_pilot.py`의 opaque-operand 예외를 제거한 버전으로 같은 케이스를 mechanical 돌려서 대조(둘이 얼마나 가까워지는지 확인 — B 채택의 실제 검증).
4. 한 케이스 끝날 때마다 검토 — breadth 쪽도 케이스마다 새로운 판단 문제가 나올 수 있음(예: `112_H_01`의 `lpGauge` guard가 cross-function 호출을 gate하는 경우 breadth Step1/2 판정에 실제로 영향 주는지).
5. 몇 케이스 연속으로 새로운 이슈가 안 나오면 그때 나머지 ~43개로 병렬 처리 전환.
6. 병렬 결과도 샘플링해서 손으로 검토 — 에이전트 결과를 그대로 믿지 않음.
