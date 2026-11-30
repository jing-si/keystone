---
doc_type: progress
created_at: "2026-11-16"
document_lifecycle: active
approval: {state: accepted, accepted_at: "2026-11-16", accepted_by: main}
work_status: complete
work_ref: R028-A/r028-a-planning
step_ref: R028-A/S02
key:
  id: key.work.r028-a.planning.progress.options
  refs: [key.work.r028-a.planning.order]
---

# S02 대안 비교와 선택

Main은 작업서의 대안 비교를 S01 문제 목록과 대조하고 S02 결과를 수락했다.

- 링크만 유지하면 현재 정책을 외부의 과거 계획에서 다시 추정해야 한다.
- 전체 복제는 사용자 요구인 중복 기재 방지에 어긋나고 이중 관리가 생긴다.
- 사용자는 현재 의미 요약과 외부 상세 참조를 선택했고, AI의 필요 판단에 따른 외부 문서
  읽기를 별도 승인 없이 허용했다. 사용자 직접 지정도 지원한다.
- 선택한 방식은 Keystone의 지속적인 의미 복구와 외부 상세 계획의 재사용을 함께 충족한다.
  반영 누락 방지의 실제 효과는 아직 검증되지 않았다.
- 진입·변경·종료·재개 흐름은 S03 설계 초안으로 남겼으며, 전체 스킬 호환이나 호스트별
  자동 연동을 수락된 구현 결과로 취급하지 않는다.
