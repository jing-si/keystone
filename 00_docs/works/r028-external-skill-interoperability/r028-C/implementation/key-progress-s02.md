---
doc_type: progress
created_at: "2026-11-18"
document_lifecycle: active
approval: {state: accepted, accepted_at: "2026-11-18", accepted_by: main}
work_status: complete
work_ref: R028-C/r028-c-implementation
step_ref: R028-C/S02
key:
  id: key.work.r028-c.implementation.progress.s02
  refs: [key.work.r028-c.implementation.order]
---

# R028-C/S02

## 구현 결과

- Init `Project Entry Guidance`와 package-local `scripts/project_guidance.py`: 신규·기존 AGENTS.md의
  명시적 관리 구역만 생성/갱신. 사용자 영역 바이트 보존, 사용자 지정 root, 재적용 no_change,
  잘못된 마커·symlink·변경된 baseline 거부. CLI 기본은 읽기 전용 plan이며 apply에는 검토 확인과
  이전 baseline이 필요하다. 기존 사용자 지침의 의미 충돌 판단은 Init/AI 책임이다.
- Reader `External Documents and Resume`: 관련 외부 절의 승인 질문 없는 읽기, 사용자 지정,
  읽기와 실행 권한 분리, 현재/과거/계획 구분 및 미반영 복구.
- Author `External Plan Adoption and Reflection`: 구현 전 채택 연결, 최소 현재 의미와 상세 참조,
  추가·변경·삭제·근거 있는 no_change·미확정 구분, Main 직접 수행에도 동일한 반영 책임.
- Coordinator `External Plan Adoption and Durable Closure`: 위 계약을 회수 경계에 연결하고
  외부 DONE과 Keystone 종료를 분리. pending 개발 기준서 전체를 구현 근거로 승격하지 않았다.
- 새 파일 동작 검사 `skills/tests/test_project_guidance.py`; 기존 self-host E2E의 명시적
  owner/verification edge 기대 목록에 새 helper·test 연결만 추가했다.

## 검증과 수락

- 파일 동작 집중 검사 9개 통과. 임시 fixture에서 실제 CLI plan/apply와 파일 바이트를 검증했다.
- 계약 suite 52개 실행, 성공(기존 조건부 skip 1개). 모델 행동 검증이 아니다.
- 전체 skills/tests 228개 실행, 성공(기존 skip 1개). 최초 임시 Git fixture 정리 오류는
  반복되었고, 검사 프로세스에만 gc.auto=0/maintenance.auto=false를 주어 재검증했다.
  저장소·전역 Git 설정이나 기존 검사 로직은 변경하지 않았다.
- 중간 graph 검사에서 새 metadata의 artifact_kind 오류를 code로 바로잡았다.
  self-host E2E의 명시적 edge 목록은 새 verifies 연결을 반영했다. 최종 재검증으로 확인했다.
- compileall(캐시는 /private/tmp), git diff --check 통과.
- Main은 C의 구현·집중 검사 범위만 수락한다. 실제 새 세션 로딩·모델의 의미 충돌 판단·
  중단 후 반영 행동은 D에서 검증해야 하며 이번 결과로 보장하지 않는다.

