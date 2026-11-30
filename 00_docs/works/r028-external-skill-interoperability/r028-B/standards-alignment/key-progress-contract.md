---
doc_type: progress
created_at: "2026-11-18"
document_lifecycle: active
approval: {state: accepted, accepted_at: "2026-11-18", accepted_by: main}
work_status: complete
work_ref: R028-B/r028-b-standards-alignment
step_ref: R028-B/S01
key:
  id: key.work.r028-b.standards-alignment.progress.contract
  refs: [key.work.r028-b.standards-alignment.order, key.standard.project.std-keystone-006, key.standard.project.std-keystone-050, key.work.decisions.dec-works-037]
---

# S01 병용 기준 정합화

## 변경 전후와 범위

2026-11-18 사용자가 B 기준 정합화 진행을 요청했다. A의 수락된 방향과 B 작업서의 표를
기준으로 다음 변경을 수행했다. 원천 기준 개정이며 실제 설치본 동작 변경은 아니다.

| 기준·조항 | 이전 의미·공백 | 반영 또는 no_change | C·D 연결 |
|---|---|---|---|
| Project STD-KEYSTONE-006 | 외부 스킬 보조 역할은 있으나 진입·채택·새 의미·직접 실행 회수의 연결이 약함 | 현재 의미 요약과 상세 참조, AI 외부 읽기, 채택 시 연결, 새 의미 영향, Main 종료·재개 책임 추가 | C Reader/Author/Coordinator; D V01, V03~V10 |
| Project STD-KEYSTONE-050 | Init은 scaffold·R000만 작성 | AGENTS.md 관리 구역 진입 안내, 기존 프로젝트 명시적 갱신, 실제 로딩과 foundation 분리 | C Init; D V01~V02 |
| Init write authority·workflow·safety·verification | AGENTS.md가 쓰기 범위에 없음 | 관리 구역 생성·갱신과 사용자 지침 보존, 반복·충돌·경계·configured root 및 행동 검증 명시 | C Init 집중 검사; D V01~V02 |
| Reader Common workflow | 외부 상세 읽기와 외부 명령 실행의 차이가 부족함 | 필요한 절의 승인 없는 읽기, 사용자 지정, 공백·현재/과거 의미 복구 | C Reader; D V03~V04, V06~V10 |
| Author 작업서 작성 규칙 | 외부 계획 채택과 종료 반영의 최소 요약 기준이 부족함 | 채택 시 참조, 새 의미/변경/삭제/no_change, 미래/실제 구분, 중복 없는 반영 | C Author; D V03~V10 |
| Bootstrap 초기화 상태·R000 | Init의 생성 범위를 scaffold로 한정 | 진입 안내 예외와 기존 ready corpus의 별도 적용 상태를 정합화 | C Init; D V02 |
| Project STD-KEYSTONE-001/009/014/040/042/043/062 | 원천 권위·역할·기준 선행·중간 정합화가 이미 정의됨 | no_change. STD-006/050의 상세 추가와 함께 적용하며 기존 권위·실행 승인 경계를 유지 | C S01 및 D V06 |
| Coordinator 기준 전체 | pending 개발 명세; 외부 주입·결과 회수 구조는 존재 | no_change. 미수락 문서를 권위로 승격하지 않는다. 공통 완료 책임은 accepted Project·Author가 소유하며 C에 그 입력 경계를 명시 | C Coordinator; D V04 |
| Subagent external coding skill contract | assignment authority ceiling·범위·보고 경계가 이미 존재 | no_change. 외부 문서 읽기나 계획 참조가 worker 권한 확대를 만들지 않음 | C 기존 권한 보존; D V06,V08 |

## 결정과 구현 재개 경계

- 공통 결정은 DEC-WORKS-037에 기록했다. A의 합의를 넘어 자동 외부 스킬 실행·전역 hook·
  소비 문서 일괄 복구·다른 호스트 지원을 추가하지 않았다.
- Coordinator의 pending 상태를 전체 승인하지 않았다. C의 공통 종료 책임 구현은 Project
  STD-KEYSTONE-006/043과 Author 계약을 권위 입력으로 사용한다.
- 기준 개정 전후 의미를 Main이 검토하고 수락한 뒤 C의 선행 조건으로 사용한다.
  스킬 source·runtime·설치본 변경과 실제 행동 검증은 C·D에 남긴다.
- 2026-11-18 Main은 위 전후 의미와 사용자 합의의 일치를 확인해 S01 및 변경 기준 5개의
  현재 의미를 수락했다. 기존 Coordinator pending 문서와 무관한 정책은 수락 대상에서 제외했다.
