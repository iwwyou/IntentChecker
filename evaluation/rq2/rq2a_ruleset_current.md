# RQ2-A Metric Ruleset — Current (Agent-Facing)

**이 파일은 규칙만 담습니다.** 왜 이렇게 정해졌는지의 논의/역사는 `rq2a_fresh_recount_methodology.md`에 있고, 그 문서는 여러 라운드의 논쟁·번복 과정이 섞여 있어 그대로 agent에게 주기엔 부적합합니다. 이 파일은 **가장 최근에 합의되어 실제로 `112_H_01`/`58_H_02`/`59_H_04`/`3_H_04`/`45_H_01`/`101_H_01`/`29_H_11` 재도출에 적용된 규칙**만 뽑아 정리한 것입니다. 새 케이스에 이 방법론을 적용할 agent는 이 파일만 읽으면 됩니다.

영어: 규칙/스키마 정의(그대로 적용). 한국어: 규칙 적용 시 판단 기준을 설명하는 보충 코멘트.

---

## 1. Relevant Statements & Unique Variables

**정의(B규칙, dependency closure)** — opaque-operand 정지 규칙은 폐기됨. intent가 참조하는 값에서 출발해 자연 종료점까지 data/control dependency를 전부 따라감.

```
seed = { intent(target relation)가 참조하는 identifier/expression 전부 }
worklist = seed
repeat:
  for v in worklist:
    - v의 reaching definition 문장을 relevant statement로 추가
    - 그 정의문의 RHS에 나오는 모든 identifier를 worklist에 추가
    - 그 정의문(또는 그 정의로 도달하는 경로)을 gate하는 모든 조건문(if/for 조건, 그리고
      require(cond, ...)/revert류 — require(cond,...)는 사실상 if(!cond){revert;}와
      동일한 conditional construct이므로 if/for와 다르게 취급할 이유가 없음, "reachability
      gate라서 배제"는 이제 없음)을 relevant statement로 추가, 그 조건식에 나오는 identifier도
      worklist에 추가. 단, 조건문이 아닌 일반 statement(예: 그냥 다른 함수를 호출하는 문장)는
      "이론상 revert할 수도 있다"는 이유만으로는 포함하지 않음 — control dependence의 대상은
      명시적 conditional construct뿐, 임의의 statement 전체로 확장하지 않음.
    - **require/revert 포함 여부의 구체적 판정 기준**: "target에 도달하는 경로 위에 있다"는 것만으로
      포함하면 함수 맨 위의 무관한 전제조건 require까지 전부 딸려와서 범위가 무한정 커짐. 그래서
      **그 require의 condition expression이 참조하는 identifier가 이미 closure 안에 있는 값과
      겹치는 경우에만** 포함 — 이건 새 규칙이 아니라 원래 있던 "정의문의 RHS/USE를 따라간다"는
      data-dependency 규칙을 require의 condition에도 그대로 적용한 것. (예: `112_H_01`의
      `require(balances[msg.sender] >= amount, ...)`은 `balances[msg.sender]`/`amount`가 이미
      closure에 있어서 포함, `45_H_01`의 `require(amount >= minBorrow, ...)`은 `amount`/
      `minBorrow`가 relation의 관심사(`borrowIndex`)와 전혀 안 겹쳐서 제외.) if/for 조건은 기존
      region_condition_map(구조적 nesting) 방식을 그대로 유지 — 이 규칙은 require/revert에만
      추가로 적용.
until fixpoint
```

Target statement 자신도 relevant statement에 포함.

**Category (c) — Independent constraint (복원, 2026-09-09)**: closure algorithm을 기계화하면서 README 원문에 있던 세 번째 카테고리가 누락돼 있었다. 원문(README §6):

> "(c) establish an **independent constraint the relation's soundness depends on**, even if that constraint's own variables never appear in the annotation text — e.g. a same-function statement establishing a non-negativity fact the bound's validity rests on."

이건 (a)data-dependency나 (b)control-gate로 기계적으로 찾아지지 않는, **판단이 필요한 별도 카테고리**다. README 자체도 "formal (a)/(b)/(c) labeling은 불필요하지만, 관련성이 명확하지 않을 때(대개 (c)-type)는 왜 관련 있는지 한 줄로 남겨라"라고 명시한다 — 원래부터 기계화 대상이 아니라 판단하고 근거를 남기는 항목이다.

**적용 기준**: 그 statement가 정의하는 값이 relation 텍스트에 안 나타나더라도, relation이 의미 있는 명세로서 성립하기 위해 전제하는 **독립적 사실**을 확립하는가? 반환값이 안 쓰이는 bare 함수 호출이라도 이 기준을 통과하면 포함 — "함수 호출은 반환값 안 쓰면 무조건 제외"가 아니다. 포함할 때마다 "이 relation의 soundness가 어떤 독립적 사실에 의존하는지"를 한 줄로 남길 것.

**해결 (2026-09-09, `35_H_12` 사례로 확정)**: (c)로 편입된 statement도 자신의 RHS/조건을 (a)/(b)처럼 계속 추적한다. 이유: (c)가 확립하는 "독립적 사실"은 종종 그 자체가 조건부이거나(예: `if(cond) X`에서 "X가 일어난다"는 사실은 `cond`가 참이어야 성립) 특정 피연산자에 의존하는데(예: "liquidity가 amount만큼 바뀐다"는 amount 자체를 모르면 불완전), 그 조건/피연산자를 모르면 (c)가 확립하는 사실 자체가 미완결이다. 따라서 (c)-type도 편입된 이후엔 일반 statement와 동일하게 worklist에 그 RHS/조건을 추가해 계속 추적한다 — 정지 규칙은 (a)/(b)/(c) 공통으로 §3.2의 자연 종료점뿐이다.

**자연 종료점 (여기서 멈춤, 단 unique variable로는 셈)**:
- Literal / constant — **단, intent(target relation) 텍스트 자체에 직접 등장하는 리터럴은 unique variable로도 안 셈** (2026-09-09 확정). "Unique relevant PROGRAM VALUES"는 코드에서 읽어야 하는 프로그램 값을 세는 것이지, 스펙 작성자가 relation에 직접 써넣은 상수(예: `debts >= increasingDebt + 800`의 `800`, known-constant rescue로 만든 `result == 450000000000000000000000`)는 애초에 코드를 읽어서 알아내는 값이 아니므로 대상이 아님. 기존 27개 케이스도 전부 이미 이 방식으로 처리돼 있었음(코드 안의 bare numeric literal도 지금까지 한 번도 unique variable로 카운트된 적 없음) — 이번 확정으로 규칙 문구가 실제 관행과 일치하게 됨.
- 함수 파라미터
- 전역/환경 값 (`msg.sender`, `block.timestamp`, `address(this)` 등)
- State variable read로, 현재 함수(모디파이어 포함, 아래 참고) 내부에 그 state var에 대한 reaching write가 없는 경우 — 있으면 그 write까지 계속 추적
- 함수 호출의 반환값: 호출문 자체(및 인자로 쓰인 값들)는 포함하되, callee 본문 안으로는 안 들어감(atomic). Callee 자체가 breadth(§2)에서 세어질지는 별도 판정.

**Modifier**: target 함수에 걸린 modifier 본문은 별도 함수 호출(atomic)이 아니라 같은 함수의 일부로 간주 — closure를 그대로 따라감.

**Loop closure**: loop 안에서 tracked variable이 정의/갱신되면:
- loop body 안에서 tracked variable에 도달하는 모든 assignment/update 문장을 각각 relevant statement로 포함(단일 정의로 뭉뚱그리지 않음)
- loop의 iteration control(조건식)은 control dependency로 포함 — loop index 변수 자체는 unique variable로 안 셈
- loop 내부의 다른 조건문이 특정 정의 경로를 gate하면 그것도 포함
- loop 진입 전 초기값도 정의문이면 포함

**Unique variables 예외 규칙**:
- bare `return expr;`의 `returnExpression`은 안 셈(named return variable이면 셈)
- loop index 변수 자체는 안 셈(container나 추출된 값은 셈)
- Mapping/struct index `container[index]` — **판정 기준은 intent(target relation) 텍스트 자체**(확정, 2026-09-09):
  - intent 텍스트에 그 index가 **구체적 변수로 직접 등장**(예: `totalLocked[_asset] == totalLocked[_asset](Entry) + _amount`의 `_asset`, `balances[msg.sender]`의 `msg.sender`) → 구체적 인스턴스(`container[index]`)를 하나의 unique value로 셈, index 자체도 별도로 셈
  - intent 텍스트에 안 나오고 closure 추적 중에(내부적으로) 발견된 index → **literal이든 named constant든 loop 변수든 전부 컨테이너만 셈**(`container`). 판단 기준은 "index가 literal이냐 identifier냐"가 아니라 "intent가 그 index를 직접 언급하느냐"임 — named constant index(`112_H_01`의 `currentAddresses[_LP_GAUGE]`)와 loop-index 배열(`58_H_02`의 `tvls[i]` 등) 둘 다 intent 텍스트엔 안 나오므로 이 규칙으로 컨테이너만 셈, 확정.

**함수 호출 / receiver**: 함수 이름 자체는 relevant statement/unique variable로 안 셈(atomic). Method-call의 receiver(`x.foo()`의 `x`)는 값으로 취급해 일반 규칙대로 추적.

**Multi-member (During/Post set)**: finding-level로 합산해서 하나의 숫자로 기록 (개별 member 값은 내부적으로 남겨도 되지만, 보고는 finding 단위 하나).

---

## 2. Context Breadth

이 지표만 별도의 Load-bearing 2단계 판정을 씁니다 (relevant statements/unique variables는 §1의 closure 규칙만 씀, 이 판정 안 씀):

- **Step 1 (load-bearing filter)**: 이 entity의 구체적인 보장/성질이 바뀌면 target relation의 도출·타당성이 바뀌는가? 아니면 어디에도 안 세고, 맞으면 Step 2로.
- **Step 2 (generic vs. protocol-specific)**: Step 1을 통과한 것만. SafeMath 등 프로토콜 무관 범용 primitive는 case note로만 남기고 breadth엔 안 넣음. 이 컨트랙트/프로토콜 특화된 것만 셈.

```
Level 0 = target statement/expression only
Level 1 = same-function context (모디파이어 포함)
Level 2 = other function(s) in same contract/library
Level 3 = cross-contract/library context
```

(Level 4였던 "external protocol/domain specification"은 별도 축("External specification required" Yes/No)이라 여기서 안 씀.)

**Reachability gate와 breadth의 관계**: gate 조건 자체가 cross-function/cross-contract entity를 참조하면(예: `if(x!=address(0))`가 다른 컨트랙트 호출을 gate) 그 entity가 Step 1/2를 통과하는지로 판정 — "reachability gate라서 자동 제외"는 없음.

**Multi-member**: finding-level로 가장 넓은 레벨 하나만 기록 (어느 member가 최댓값을 만들었는지는 내부 기록에 남김).

**Known-constant rescue로 만든 literal/formula의 breadth (확정, 2026-09-09, `52_H_04`/`52_H_34` 사례로)**: relation이 특정 상수(예: `10**18` 같은 scaling factor, 또는 시나리오별로 오프라인 계산한 bare literal, 예: `450000000000000000000000`)를 쓸 때, 그 상수가 유도되는 과정에서 기댄 외부 사실(예: "이 두 토큰이 `decimals()`를 override 안 한다")이 있으면, 그 사실도 통상적인 entity와 똑같이 Step 1/2 판정 대상이다. Step 1의 문구가 "도출(derivation) **또는** 타당성"이라 relation을 **검증**하는 데 그 사실이 직접 필요한지가 아니라, relation이 **애초에 맞는 relation인지(도출 타당성)**가 그 사실에 의존하는지로 판단한다 — literal 자체를 unique variable로 안 세는 것(§1)과는 별개 축: unique variables는 "코드에서 읽어야 하는 프로그램 값"만 세지만, breadth는 "이 relation이 타당하려면 뭘 알아야 하는가"를 묻는 더 넓은 질문이라 literal의 유도 근거도 대상이 된다. Step 2(generic vs protocol-specific)는 그대로 적용 — "이 프로토콜이 실제로 쓰는 특정 토큰들이 18 decimals다"는 protocol-specific(카운트), "ERC20 decimals 기본값이 18이다"라는 라이브러리 자체의 일반 컨벤션은 generic(case note만).

---

## 3. 추가로 같이 기록할 것

- `target_function_start_line` / `end_line` / `total_lines` (원본 소스 `evaluation/RQ1/target_contracts_original/<case_id>.sol` 기준)
- `@During`만: `attach_line`(target statement의 원본 라인)과 `relative_position = (attach_line - start_line) / (end_line - start_line)`. Multi-member면 member마다 따로.
- `@Post`: attach line 없음, 함수 전체 길이만 기록.
- 비율만 보지 말고 raw 라인 번호와 비율을 같이 남길 것.

---

## 4. 미해결 사항

(전부 해결됨, 2026-09-09 — §1의 "Mapping/struct index" 규칙으로 통합 확정. Named constant index/loop-index 배열 둘 다 "intent 텍스트가 그 index를 직접 언급하는가"라는 하나의 기준으로 판정하며, 둘 다 언급 안 하므로 container만 셈. 기록으로 남겨둠: `currentAddresses[_LP_GAUGE]`(`112_H_01`)와 `tvls[i]`류(`58_H_02`)가 이 규칙의 최초 적용 사례.)

---

## 5. 케이스별 기록 포맷

```
case_id
target_function_start_line / end_line / total_lines
attach_line / relative_position          # @During only, per member if a set

relevant_statements:
  - line, text, category (a|b|c), justification (1 line)
unique_variables: [list]

entities_considered:                     # every cross-code entity examined (breadth only)
  - name/description
    step1_load_bearing: yes/no + one-line justification
    step2_bucket: generic | protocol-specific   # only if step1 = yes
    level: 1|2|3                                 # only if counted

relevant_statements_recount: N
unique_variables_recount: N
breadth_recount: 0|1|2|3

recorded_xlsx: {relevant_statements: N, unique_values: N, context_breadth: 0-3}
discrepancy: none | <tag + one-line note>   # tag set: dep_structure_analysis_design.md §5
```
