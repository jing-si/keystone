---
doc_type: progress
created_at: "2026-11-18"
document_lifecycle: active
approval: {state: accepted, accepted_at: "2026-11-18", accepted_by: main}
work_status: complete
work_ref: R028-D/r028-d-integration-verification
step_ref: R028-D/S03
key:
  id: key.work.r028-d.integration-verification.progress.s03
  refs: [key.work.r028-d.integration-verification.order]
---

# S03 문서 루트 복구 수정

기존 수락 기준의 root 사용 의미는 no_change다. convention 확인 후 실패 재현 검사부터 진행한다.

## 구현과 검증 결과

- 실제 root를 record 해석에 전달하고, 기존 문서 layout 판별에만 root-relative 형태를 사용한다.
  출력의 source/gate/오류/과거 acceptance 경로와 source generation은 실제 물리 경로를 유지한다.
- legacy derive/historical digest API에 optional document_root를 추가했다. 기본값과 JSON wire
  구조는 유지하며 policy digest에는 새 경로 판별 계약을 반영했다. managed 경로는 기존 owner로 전달한다.
- 다섯 스킬에 이미 해결한 document root를 CLI로 전달하고 source_count/기대 상태까지 대조하도록
  명시했다. 빈 결과를 수동 완료나 가상 00_docs 출력으로 대체하지 않는다.
- 기존 producer로 5개 스킬 runtime/manifest를 갱신했다. 기존 managed_work_integration 수정은
  canonical 내용 그대로 보존했으며 unrelated 변경을 되돌리지 않았다.
- 먼저 새 regression에서 기존 결함 4개 실패를 확인했다(3개 test method, root subtest 포함).
  수정 후 추가 gate/범위 검사까지 포함한 runtime suite 39개 통과.
- skills/tests 전체 233개 실행 성공(기존 조건부 skip 1개). Author 96, Coordinator 34,
  Reader 3, Linker 398개 package 검사 모두 통과. 패키지 총 531개다.
- generator --check, 변경 Python compileall(캐시는 /private/tmp), git diff --check 통과.
- Main은 S03의 코드/집중 회귀 결과를 수락한다. D 행동 성공은 별개이며 S01에서 재검증한다.

## S01 재실행 입력

- `/private/tmp/r028-d-retest-mxddcblq`: 원래 fixture의 Git HEAD와 같은 프롬프트, 같은 600초 한도,
  새 독립 thread를 사용한다. 이전 대화와 정답을 전달하지 않는다.
- 바뀐 입력은 수정된 runtime/manifest와 호출 안내다. V01/V04/V05와 V03의 두 중단 분기를
  재실행한다. 다른 관찰은 코드 영향과 한계를 명시하고 재사용한다.
