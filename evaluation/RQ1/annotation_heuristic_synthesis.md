# Intent Annotation Guidelines — Data-Grounded Re-Derivation (Draft for Review)

**목적**: `paper/first_revision/main.tex` §sec:disc:guidelines(L2203-2314, "Intent Annotation Guidelines")를 48개 RQ1-expressible findings 전체를 case-by-case 검토해서 근거 있게 재도출하기 위한 분석 문서. **아직 main.tex에는 반영 안 함** — 검토용 초안.

**데이터 소스**: [`annotation_heuristic_evidence.md`](annotation_heuristic_evidence.md) — 48개 케이스 전체의 intent 텍스트, During/Post, annotation-form 태그(8종), snapshot-qualified-arithmetic 사용 여부, 한 줄 버그 설명을 담은 raw evidence table. 이 문서의 모든 case-count·인용은 그 테이블에서 나옴.

**현재 main.tex 초안(3개 guideline)**:
1. Specify expected state effects, including updates that are absent from the implementation.
2. Relate a target value to program quantities that constrain its intended result.
3. Express the intended arithmetic independently of the implementation sequence.

---

## 1. 배경 — 왜 재검토하는가

Guideline 1의 현재 정당화 문구("This is particularly important for omission errors...")가 이미 폐기된 L5(bug-awareness) taxonomy의 잔재라는 우려가 제기됐다. RQ1 섹션은 이미 L5를 없애고 Value/Algorithm-level + Usable/Unusable 두 축으로 재편됐는데, Discussion의 G1만 옛 taxonomy에 기대는 정당화를 그대로 쓰고 있다면 논문 내적으로 불일치가 생긴다. 그래서 48개 전체를 다시 훑어서 (a) G1이 실제로 omission-specific인지, (b) 기존 3개 guideline이 recurring pattern으로 충분히 뒷받침되는지, (c) 통합/삭제/대체가 필요한지를 데이터로 확인한다.

## 2. main.tex 표(`tab:rq1-annotation-form`) 자체의 stale 이슈 — ✅ 수정 완료 (2026-09-09)

evidence table을 만드는 과정에서 논문 표(13D+16P Equality/bound, 0D+3P Return-value)가 실제 phase_reviews 문서들의 R1-5 분류(13D+12P, 0D+7P)와 다르다는 걸 발견했다 — `3_H_04`/`3_H_05`/`52_H_34`/`59_H_04`/`70_H_05` 다섯 케이스가 각자의 analysis.md에 `ReturnExprCmp`로 명시돼 있는데 논문 표에는 Equality/bound로 잡혀 있었다. `main.tex` L1560-1562(표)와 L1576(서술 문단, "29 of the 48"→"25 of the 48" + Return-value 7건 서술 추가)에 반영 완료. 합계(20 During/28 Post/48 total)는 원래도 맞았어서 변화 없음.

## 3. Guideline 1 검증 — omission이 정말 주된 근거인가?

"State transition across observation boundary" 형태로 표현된 케이스(Entry/Exit 8개 + snapshot-arithmetic Equality/bound 중 상태-추적형)를 버그 성격으로 나누면:

**순수 omission** (필드/갱신이 아예 코드에 없음, 6개): `web3bugs_192_H_01`("does not update totalLocked"), `web3bugs_42_H_01`("fails to track debt correctly"), `web3bugs_36_H_02`("missing ibRatio update"), `web3bugs_83_H_01`("was missing from the accrual"), `web3bugs_35_H_12`("secondsPerLiquidity should be modified... " 체크포인트 누락), `flyinointment_SwordCrowdsale`("weiRaised -= amount missing")

**값은 갱신되지만 틀림** (omission 아님, 4개 이상): `web3bugs_29_H_11`(reserve/balance 피연산자 swap), `web3bugs_35_H_11`(feeGrowthOutside0/1 필드 바뀜), `web3bugs_56_H_02`(overwrite vs increment), `web3bugs_35_H_08`(경계 조건 틀림)

**결론**: omission이 다수이긴 하지만, 상당수가 "값은 갱신되는데 틀렸다"는 유형이고 이것도 Entry/Exit 스타일 명세로 동일하게 잘 잡힌다. G1을 "omission이라서 중요하다"로 좁히면 안 되고, "observation boundary를 가로지르는 상태 전이를 명시하라"는 **형태 자체**가 defect 유형과 무관하게 유용하다는 게 데이터로 확인된다 — 리프레이밍이 정당화됨.

## 4. 제안하는 4개 candidate heuristic

### H1. Specify state transitions across observation boundaries
*(기존 G1을 대체 — omission 근거 삭제, 형태 중심으로 재정의)*

- **해당 finding (~18개)**: Entry/Exit 전체(8) + Before/After(1) + State-change(2) + snapshot-arithmetic Equality/bound 중 상태-추적형(`192_H_01`, `42_H_01`, `36_H_02`, `83_H_01`, `35_H_08`, `35_H_10`, `35_H_12`)
- **대표 annotation**: `totalLocked[_asset] == totalLocked[_asset](Entry) + _amount`(`192_H_01`), `weiRaised(Entry) > weiRaised(Exit)`(SwordCrowdsale), `ibRatio(Entry) * _totalSupply(Entry) == ibRatio * _totalSupply`(`36_H_02`)
- **During/Post**: 압도적 Post(함수 exit에서 평가). Before/After 1개·State-change 1개만 During.
- **taxonomy 관계**: Entry/Exit 폼과 거의 1:1 + Equality/bound 중 snapshot-qualified arithmetic을 쓰는 부분집합.
- **grammar 지원**: `X(Entry)`/`X(Exit)`/`X(Before)`/`X(After)` 스냅샷 참조.
- **snapshot-qualified arithmetic으로 새롭게 가능해진 사례**: `web3bugs_83_H_01` — 원본 문서가 명시적으로 "구 grammar로는 약한 부등식(`P_ee`)만 가능했는데, 이번 revision의 snapshot-qualified arithmetic으로 `(Entry)` 항과 리터럴을 섞은 정확한 등식으로 격상됐다"고 적어놓은 가장 깔끔한 직접 인용 사례. `web3bugs_192_H_01`, `web3bugs_62_H_10`도 유사 패턴.
- **heuristic 제한**: defect 유형과 무관하게 유용하다는 건 확인됐지만, "developer가 사전 지식 없이 이 패턴을 먼저 떠올릴지"는 미측정 — guideline이 아니라 heuristic/design implication으로 남겨야 함.

### H2. Relate target values to semantically related quantities
*(기존 G2에 해당, 표현만 다듬음)*

- **해당 finding (~25-30개)**: Equality/bound(25) 대부분 + Return-value(7) 전체 — 가장 큰 그룹.
- **대표 annotation**: `newQuote <= position.quote - quoteChange`(`16_H_04`), `returnExpression == total*10000/(count-initialIndex)`(`59_H_04`), `currentLockRatio == balanceInLock`(`31_H_01`)
- **During/Post**: 거의 반반(13D+12P Equality/bound, 0D+7P Return-value) — 값이 정의되는 지점이면 During, 함수 반환이면 Post로 자연 분화.
- **taxonomy 관계**: Equality/bound + Return-value 전체.
- **grammar 지원**: 기존 grammar로도 대부분 가능(리터럴 대신 프로그램 값 참조).
- **heuristic 제한**: 코드를 이미 읽어야 나오는 조언이라 사전 지식 없는 개발자의 자연스러운 채택 가능성은 미측정.

### H3. Specify implementation-independent arithmetic relationships
*(기존 G3에 해당)*

- **해당 finding (~10-12개)**: Call-argument(3) 전체 + Equality/bound 일부(정밀도 손실/연산 순서 버그) — `numscout_WANGMI`, `numscout_BoostToken_operator`/`indivisible`, `web3bugs_29_H_11`, `web3bugs_79_H_02` 등.
- **대표 annotation**: `amountToBuy * ethRateFix >= msg.value * 250000`(Nokon, division 대신 곱셈으로 재표현), `transfer.arg[0] >= amount*5/12`(BoostToken, `div→mul` 순서를 뒤집어 명시)
- **During/Post**: During 위주(Call-argument 3개 전부 During) — 연산 도중 값이 대상이라 자연스럽게 During.
- **taxonomy 관계**: Call-argument(3) 전체 + Equality/bound 일부.
- **grammar 지원**: 산술식 전체를 구현과 다른 순서로 그대로 씀.
- **H2와의 관계**: 배타적 카테고리가 아니라 같은 케이스에 동시 적용 가능한 두 개의 다른 축("무엇과 관계 지을지" vs "어떻게 표현할지") — 서술에서 명시 추천.

### (승격 보류) Conditional-implication / Feasibility
- `numscout_HIT`(`toGive => msg.value`), `web3bugs_51_H_02`(`require feasible`) — 표본 2개뿐이라 recurring pattern 주장에는 너무 약함. 별도 heuristic으로 승격하지 말고 H2/H3 서술의 각주 정도로 처리 추천.

## 5. 결론 및 추천

- 3개 유지(H1/H2/H3), **H1의 정당화 근거를 "omission" → "state transition across observation boundary" 자체로 교체** — §3의 데이터로 뒷받침됨.
- H2/H3는 상호 배타 카테고리가 아니라 같은 케이스에 동시 적용되는 두 축이라고 명시.
- Call-argument/Conditional/Feasibility(합 5개)는 표본 부족으로 별도 heuristic 승격 대신 각주 처리.
- ~~별도 조치 필요: `tab:rq1-annotation-form`(main.tex L1550-1572) 자체가 stale~~ — ✅ 수정 완료(§2).

---

*이 문서는 main.tex에 아직 반영되지 않은 검토용 초안입니다. 다른 LLM 의견을 구하기 위해 작성.*
