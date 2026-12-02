---
doc_type: progress
created_at: "2026-11-18"
document_lifecycle: active
approval: {state: accepted, accepted_at: "2026-12-01", accepted_by: main}
work_status: complete
step_ref: R029-D/S01
work_ref: R029-D/r029-d-integration-verification
key:
  id: key.work.r029-d.progress.live-verification
  refs: [key.work.r029-d.integration-verification.order]
---

# Mac 실환경 검증

2026-12-01 S01 완료. 사용자 결정에 따라 실제 토큰 만료와 만료 후 재로그인 안내는 미검증으로 남긴다. Main은 아래 실환경 결과와 제한을 함께 수락했다.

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

2026-11-30. E의 실제 비공개 시험 저장소에서 키체인 재사용, 원격 생성·복제, push, PR 병합과
ff-only 동기화를 확인했다. [S01 통합 기록](key-progress.md#s01-복제본별-조항-식별과-실환경-근거)에
해당 근거를 연결했다. Mac 신규 브라우저 로그인·취소·만료, 새 trusted 세션의 권한 적용 및 Windows 실기 검증이 남아 있다.

2026-12-01. macOS의 새 Codex 세션에서 신뢰된 프로젝트의 권장 권한이 적용되어 작업 파일 생성에 성공했다. 신뢰되지 않은 프로젝트와 더 엄격한 시작 옵션에서는 같은 파일 생성이 거부됐다. [세션별 설정 출처와 쓰기 결과](key-progress.md#s01-새-세션의-실행-권한)를 통합 기록에 추가했다. Mac 신규 브라우저 로그인·취소·만료와 Windows 실기 검증은 남아 있다.

2026-12-01. Mac에서 빈 시험용 Keychain 공간의 신규 GitHub 로그인과 별도 프로세스의 자격 증명 재사용을 확인했다. 무효한 시험 자격 증명으로 실제 GitHub API 거부도 확인했다. [신규 로그인과 인증 거부의 조건별 결과](key-progress.md#s01-mac-github-로그인과-인증-거부)에 근거를 기록했다. Mac 브라우저의 명시적 취소와 실제 토큰 만료는 미확인이다. Windows 실기 시험은 사용자 결정으로 S01에서 제외하고 실제 사용 중 오류가 발생하면 해당 사례를 확인한다.

2026-12-01 후속 실험. Mac에서 인증 요청을 먼저 열고 사용자가 시험 계정을 선택해 Cancel을 눌렀다. Connect는 300초 제한 뒤 시간 초과로 종료됐고, 후속 비대화형 인증 조회도 실패했다. [취소 조작과 Connect 진단](key-progress.md#s01-mac-github-로그인과-인증-거부)을 함께 기록했다. S01의 남은 macOS 인증 검증 항목은 실제 토큰 만료다.

2026-12-01 만료 시험 준비. 설치본과 GCM의 기본 로그인 요청을 확인했다. 현재 시험 기록에는 서버 만료 시각이 확인된 자격 증명이 없어 만료 전후 대조는 보류했다. [적용 조건과 재개 절차](key-progress.md#mac-토큰-만료-시험의-재개-조건)를 따른다.
