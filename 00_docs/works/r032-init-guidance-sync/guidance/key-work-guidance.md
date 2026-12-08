---
doc_type: work_order
created_at: "2026-12-04"
document_lifecycle: active
approval: {state: accepted, accepted_at: "2026-12-04", accepted_by: main}
key:
  id: key.work.r032.guidance.order
  defined_steps: [S01, S02, S03]
  refs: [key.work.round.r032.index, key.standard.project.std-keystone-050, key.standard.bootstrap, key.standard.skill.init]
---

# R032 프로젝트 지침 자동 갱신 작업서

2026-12-04 사용자가 관리 구역 갱신, 기준서·작업서 개정 및 구현·검증을 승인했다.
일치할 때에는 별도 안내 없이 기존 현재 설정 화면을 유지한다.

| Step | 작업 | 완료 조건 |
|---|---|---|
| S01 | 프로젝트 기준 §050, Bootstrap, Init의 쓰기 권한과 요청별 진입 기준을 맞춘다. | 단독 호출·명시적 조회·충돌의 권한과 출력 차이를 대조해 Main이 수락한 뒤 S02를 시작한다. |
| S02 | 설치용 Init 지침과 기존 안내 비교 도구에 단독 호출 경로를 반영한다. | 누락·구버전이면 관리 구역만 갱신하고 변경 요약을 표시한다. 최신이면 파일 쓰기와 상태 알림이 없다. 명시적 조회는 구버전에서도 읽기만 한다. |
| S03 | 실행 결과와 문서 연결을 검토한다. | 설정 화면, 조회, 반복 적용, 충돌, 구역 밖 보존을 점검하고 기준·작업서·구현 연결을 확인한다. |

[Init 기준](../../../standards/skills/init/key-standard-init.md) · [진행 기록](key-progress.md)
