---
doc_type: progress
created_at: "2026-11-16"
document_lifecycle: active
approval: {state: accepted, accepted_at: "2026-11-18", accepted_by: main}
work_status: complete
work_ref: R029-A/r029-a-planning
key:
  id: key.work.r029-a.planning.progress
  refs:
    - key.work.r029-a.planning.order
---

# R029-A 문제 조사와 계획 구체화 진행 기록

## 현재 상태

- Active Steps: []
- Planned Steps: []
- Resume point: A 내부 재개 항목 없음. 다음은 R029-B의 기준 정합화이며, A 수락만으로
  B·C·D 실행이나 실제 원격 작업을 승인하지 않는다.
- 실행·검증 결과: 조사·질답·계획 구체화·제한적 연결 점검을 완료하고 Main이 수락했다.
  제품 구현·인증·원격 동작 검증은 후속 C·D에 남아 있다.

## 2026-11-16 생성 기록

- 사용자의 부모 Round와 A~D 준비 요청을 문서화했다.
- 문제 관찰, 초기 대안 후보, 미확정 질문과 후속 계획 구체화 범위를 기록했다.
- planned/pending으로 생성했으며 조사·구현·설치·이전·권한 변경을 수행하지 않았다.
- 기존 legacy 상태 소유 구조를 유지한다. managed 이전·review mode 선택은 이번 범위가 아니다.

## 2026-11-18 계획 구체화 기록

- 사용자의 명시적 계속 요청에 따라 [질답 로그](clarify/20261118T070733Z-external-standards-workflow.md)와
  현재 대화의 로컬 트리 합의를 A 작업서 및 부모 범위 요약에 반영했다.
- B는 대상 기준과 완료 조건, C는 구현 후보·기술 검증·중단 조건, D는 다섯 저장 조합·접근·인증·
  변경 확인·충돌·부분 병합 재개 시나리오를 구체화했다.
- 내부·외부 저장 위치와 공통·프로젝트 권위를 분리하고, 연결된 공통 기준의 프로젝트 예외와
  조문 완전 편입을 구분했다. 오프라인 허용은 현재 작업에만 적용한다.
- 기존 runtime의 단일 repository-relative 문서 root와 현재 저장소 상태 소유는 제한적으로
  관찰했다. 전체 구현 영향·graph 검토나 OS별 인증 검증을 완료한 것으로 보지 않는다.
- 현재 변경은 계획 문서 개정이다. Work/Step 상태·수락, 기준서·스킬·코드, 실제 소비 프로젝트와
  원격 저장소는 변경하지 않았다. 기존 Step 정의·B→C→D 선행 gate를 유지한다.
- 문서 검증: 변경 전 사본과 비교해 수정 파일 6개 및 frontmatter 불변을 확인했고, 로컬 링크,
  Step 정의·선언 일치, 표 열 수와 후행 공백 검사를 통과했다. 상태 전이가 없어 Work State
  재평가와 제품 테스트는 실행하지 않았다. 전체 Round 연결 점검은 이 문서 검사와 구분한다.

## 2026-11-18 기술 조사·제한적 연결 점검 후속 기록

- 사용자 계속 요청에 따라 단일 root scanner·Work State·직접 실행 안내·runtime producer와
  관련 기준을 조사했다. 외부 clone의 Git 추적 제외는 문서 탐색 제외와 다르며, 하위 저장소
  identity·문서 ID·revision 및 외부 전용 초기화의 계약 보강이 필요하다.
- GitHub 공식 문서에서 gh 브라우저 로그인과 Git credential helper 연결 경로를 확인했다.
  OS 보안 저장소의 평문 fallback 문제를 B·C·D에 넘겼다. 실로그인·설치·원격 실행은 하지 않았다.
- Linker targeted로 명시 source 28개를 읽었으며 오류 0, 경고 47(owner 미확인 41,
  locator 5, bounded coverage 1)을 보고했다. R029 direct refs와 세 선행 gate는 해소되었고
  gate 결과는 모두 waiting이다. 경고를 숨기거나 전체 graph pass로 보고하지 않았다.
- 기존 locator 경고의 본문·배치를 확인해 B의 관련 조항 정합화 항목으로 넘겼다. 범위 밖
  owner를 자동 전수 탐색하거나 기존 기준서·코드·메타데이터를 수정하지 않았다.
- A 조사 결과와 B의 계약 대상, C의 재사용/보강 후보, D의 실패 검증 항목을 연결했다.
  이번 후속 변경은 A·B·C·D 작업서와 이 진행 기록 5개다. Step 상태·수락은 유지했다.

## 2026-11-18 최종 완료 조건 검토·Main 수락

사용자의 계속 요청 범위에서 A의 실제 산출물을 완료 조건과 대조했다. 추가 사용자 정책 결정이
필요한 미결 쟁점은 발견하지 못했다. 아래 수락은 조사·계획 결과에 한정하며 현행 기준 변경이나
후속 구현을 선행 수락하지 않는다.

| Step | 판정 | 완료 근거와 후속 경계 |
|---|---|---|
| R029-A/S01 | complete / accepted | 작업서의 초기 문제·현행 관찰·기술 조사에서 단일 root, repository identity, ID, freshness, 외부 전용 초기화 차이를 확인했다. 실제 권한·OS 인증은 미확인으로 구분했다. |
| R029-A/S02 | complete / accepted | 초기 대안 표와 합의 방향에서 독립 원천의 로컬 clone을 선택한 이유·운영 부담·실패 흐름을 비교했다. gh는 검증 후보이며 확정 구현으로 취급하지 않는다. |
| R029-A/S03 | complete / accepted | 질답 Q01~Q05 및 로컬 트리 합의를 작업서에 반영하고 B의 기준 대상, C의 구현 후보·중단 조건, D의 검증 시나리오를 구체화했다. |
| R029-A/S04 | complete / accepted | 명시 source 28개 제한 점검과 Main의 의미 대조를 수행했다. owner 미확인 41개와 coverage 한계는 범위 제한으로, locator 5개는 B의 관련 조항 검토로 처리했다. 전체 graph 검증으로 확대 해석하지 않는다. |

- 기존 기준과 제안의 차이는 B의 정합화 대상이다. C 구현 산출물 부재는 조사 Round의 결함이 아니다.
- 작업서는 합의한 계획으로 수락한다. Aggregate Progress가 Work의 complete/accepted를 소유하고
  하위 Round index는 A의 accepted를 기록한다. B·C·D와 부모의 상태는 변경하지 않는다.
- Windows/macOS 보안 저장소·평문 fallback·계정 재사용·Git/PR 인증, 다중 저장소 부분 성공과
  충돌 처리는 C·D의 검증 항목이다. 설치·로그인·원격 변경은 수행하지 않았다.
- 최종 문서 검사: 변경 전 사본과 대조해 7개 문서의 A 상태·근거·현재 요약만 변경했으며,
  로컬 링크와 후행 공백 검사를 통과했다. Work State는 pass, 오류 0·경고 0이며 A는 accepted,
  B의 A 선행 gate는 satisfied, C·D 선행 gate는 waiting으로 복구됐다. 이는 기존 제한적
  graph 점검의 경고 47개 해소나 제품 검증 성공을 뜻하지 않는다.
