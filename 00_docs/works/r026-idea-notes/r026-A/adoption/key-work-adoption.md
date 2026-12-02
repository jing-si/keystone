---
doc_type: work_order
created_at: "2026-12-01"
document_lifecycle: active
approval: {state: accepted, accepted_at: "2026-12-01", accepted_by: main}
key:
  id: key.work.r026-a.adoption.order
  defined_steps: [S01, S02, S03]
  refs: [key.work.round.r026-a.index, key.standard.skill.ideas, key.standard.skill.author, key.skill.author, key.skill.ideas]
---

# R026-A 작업서에 온전히 반영한 아이디어의 삭제 확인

사용자가 2026-12-01 R026의 하위 작업으로 생성·실행을 요청했다. 작업서 작성자가
저장된 작업서에서 아이디어의 목적과 내용을 전부 복구할 수 있는지 확인하고, 그 직후 작업자에게
원본 노트를 지울지 묻는다. 보관과 삭제는 작업자의 선택이다.

| Step | 목표·범위 | 완료 조건·검증 | 결과물 |
|---|---|---|---|
| R026-A/S01 | Ideas 기준에 소비 시점과 삭제 권한을 명시하고 Author 기준에서 연결한다. | 전체·부분 반영과 단순 참조를 구별하고 확인 시점을 작업서 작성 직후로 고정한다. | Ideas·Author 기준 |
| R026-A/S02 | Author 진입과 Ideas에서 작업으로 넘기는 흐름에 질문 주체와 응답 처리를 반영한다. | 작업자는 항목과 반영 위치를 확인할 수 있고, 삭제 동의는 같은 아이디어에만 유효하다. | 두 설치용 스킬 원문 |
| R026-A/S03 | 기준서·스킬·기존 CRUD 경로의 연결을 점검한다. | 전체·부분·단순 참조, 삭제·유지·무응답과 대상 변경을 대조하고 Ideas 회귀와 Work State를 검증한다. | 진행 기록 |

S01 정합화 후 S02를 진행한다. 작업서 저장 실패, 원본 내용 변경 또는 ID 재사용으로
대상 동일성을 확인할 수 없으면 삭제를 보류한다. 실제 프로젝트의 아이디어 정리는 이 작업의 범위 밖이다.

[Ideas 기준](../../../../standards/skills/ideas/key-standard-ideas.md) · [Author 기준](../../../../standards/skills/author/key-standard-author.md)
