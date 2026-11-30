---
doc_type: progress
created_at: "2026-11-18"
document_lifecycle: active
approval: {state: accepted, accepted_at: "2026-11-18", accepted_by: main}
work_status: complete
work_ref: R029-C/r029-c-implementation
step_ref: R029-C/S01
key:
  id: key.work.r029-c.implementation.preflight.progress
  refs: [key.work.r029-c.implementation.order]
---

# 구현 전 기준 재확인

B의 수락된 STD-KEYSTONE-065~067, 관련 스킬 기준과 convention을 대조했다.
기준 변경은 필요하지 않다. 기존 수정은 보존하며 현재 작업 위치에서 구현한다.
공통 runtime은 scripts에서 소유하고 기존 producer로 package-local 사본을 생성한다.
기존 graph wire는 유지하고 연결 조회용 별도 envelope에서 repository/ID를 구분한다.
작업 상태 복구 runtime의 root/legacy/managed 소유는 변경하지 않는다.
실제 인증·원격 작업은 실행하지 않고 격리 Git 저장소와 stub으로 실패 경계를 검증한다.
