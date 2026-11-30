---
doc_type: progress
created_at: "2026-11-18"
document_lifecycle: active
approval: {state: pending}
work_status: in_progress
step_ref: R029-D/S01
work_ref: R029-D/r029-d-integration-verification
key:
  id: key.work.r029-d.progress.live-verification
  refs: [key.work.r029-d.integration-verification.order]
---

# Mac 실환경 검증

Connect 구현 선행 완료 후 S01을 재개한다. 실제 GitHub 대상·범위를 정하여 Mac 인증·생성·연결·PR 검증을 진행한다. 로컬 테스트 통과는 실환경 완료가 아니다.
상세 변경·검증·제한은 [Aggregate Progress](key-progress.md)에 기록한다.

2026-11-20 S05/S06 후속 완료 후 재개: 설치된 helper의 auth-check로 실행 경계를 먼저 확인하고,
필요한 호스트 승인 경로에서 login→새 프로세스 재사용→대상 Git 전송을 별도로 검증한다.
기존 테스트의 통과를 실제 Keychain 접근 성공으로 해석하지 않는다.

2026-11-20 S07/S08 보완 후 재개: 미초기화에는 설정 목록이 없고, 중단 상태는 기존 선택을
복구하며, ready/목적 불명확에서만 실제 설정 목록을 보여주는지 확인한다. Init에서 Connect를
직접 호출한 경우와 같은 설치·호스트 승인·인증·복구 절차로 이어지는지 실제 세션에서 검증한다.

2026-11-20 S09/S10 뒤 추가 확인: 현재/제안 승인 값의 실제 안내, 별도 동의, 최소 config patch,
새 trusted 세션의 실제 정책 확인을 각각 검증한다. 상위 정책 금지·설정 거절·제목 거절과 독립
처리도 확인한다. 파일 생성만으로 권한 적용 성공을 판정하지 않는다.
