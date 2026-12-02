---
doc_type: progress
created_at: "2026-11-26"
document_lifecycle: active
approval: {state: accepted, accepted_at: "2026-11-30", accepted_by: main}
work_status: complete
work_ref: R029-F/r029-f-standards-separation
key:
  id: key.work.r029-f.standards-separation.progress
  refs: [key.work.r029-f.standards-separation.order, key.work.r029.criteria.standards-separation]
---

# R029-F 기준서 분리 상황 진행 기록

## R029-F/S01 기준서 추가와 이전

2026-11-30. 사용자가 이미 수행한 저장 위치별 시험은 [E의 결과](../../r029-E/init/key-progress.md#r029-es02-결과와-인계)와 WorldClock 연결에서 가져왔다. 팀 일정표 내부 기준서는 `00_docs/standards/01_key-project-standard.md`다. E에서 새 비공개 저장소에 게시한 규칙은 `ian-joung/keystone-r029e-team-calendar-rules`의 `development.md#schedule-creation`이다. WorldClock은 기존 `ian-joung/keystone-connect-standards`의 `main`을 연결했고 로컬 진입점은 `00_docs/standards/keystone-connect-standards/key-standard.md`다.

새 시험은 E에서 보존한 팀 일정표 사본(제품 HEAD `c6d48d2`, 문서 루트 `docs/`, 진행 작업 `R001/S01`)에서 시작했다. 공개 서비스에 게시하지 않고 `/private/tmp/keystone-r029f.IybMssSv` 아래의 독립 Git 원격을 쓴다.

| 관찰 지점 | 결과 |
|---|---|
| 용어집 추가 | 새 대화가 Connect로 `glossary` 한 건을 등록하고 색인에 `docs/standards/glossary/glossary.md`를 연결했다. 원문 ID는 `calendar.glossary.entry`, 기준 브랜치는 `main`, 커밋은 `6633572`다. 기존 개발 규칙으로 향하는 여섯 링크가 유지됐다. |
| 같은 연결 재요청 | 별도 대화에서 Connect가 `reused`를 반환했다. 연결 항목, 복제 디렉터리, HEAD, 파일 21개의 해시와 제품 Git 상태가 모두 같았다. |
| 경로 충돌과 미커밋 수정 | 세 사본에서 Connect CLI를 직접 실행했다. 제품이 추적하는 일반 디렉터리는 `repository_mismatch`, 다른 원격의 중첩 저장소는 `remote_mismatch`로 경로를 안내했다. 올바른 복제본에 미커밋 메모가 있으면 재사용했다. 세 경우 모두 시험 전후 파일·Git 상태가 같았다. 용어집 메모는 외부 Git에만 변경으로 나타났다. |
| 원문만 먼저 게시 | 시험자가 용어집 연결 뒤 제품 커밋 `e87537d`를 만들고, 기존 `docs/development.md`와 바이트가 같은 원문을 별도 규칙 원격의 `main` 커밋 `a12a5af`에 게시했다. 이 시점의 제품 등록은 용어집 한 건이었고 기존 여섯 링크는 여전히 내부 원문을 가리켰다. |
| 새 대화에서 이전 재개 | Connect 대화가 게시된 커밋과 본문을 확인한 뒤 기존 등록 옆에 `calendar-rules`를 추가했다. 제품의 여섯 링크를 전환하고 옛 작업 트리 원문을 제거했다. 외부 원격의 커밋 수는 계속 1개였다. |
| 새 제품 복제 | 시험자가 제품 변경만 임시 제품 원격 `main`에 반영했다. 빈 디렉터리에 복제한 뒤 등록 정보로 두 외부 묶음을 다시 복제했다. 두 묶음 모두 `available`이었고 제품·용어집·규칙의 HEAD는 각 원격의 `main`과 일치했다. |

## R029-F/S02 결과와 기준 연결 점검

2026-11-30. Main이 [검증 기준](../key-standard-standards-separation.md)과 새 대화 3건(추가·재요청·이전 재개), 경로 충돌 시험 및 새 복제본을 대조해 결과를 수락했다. 최초 저장 위치의 기존 근거와 이번 로컬 Git 시험의 범위를 구분했다.

| 원문 또는 작업 | 확인한 값 |
|---|---|
| 소비 프로젝트 | `main`의 `980b057`. 내부 최상위 기준서는 `docs/standards/01_key-project-standard.md`다. 제품의 기준서 색인에서 용어집과 일정 작성 규칙을 각각 열 수 있었다. 두 외부 디렉터리 안의 파일은 제품 Git의 추적 대상에서 제외됐다. |
| 용어집 | 추가 전후 동일한 등록과 `main` 커밋 `6633572`. `docs/standards/glossary/glossary.md`는 용어집 Git이 추적하고 내용도 추가 당시와 일치했다. |
| 일정 작성 규칙 | `docs/standards/calendar-rules/development.md#schedule-creation`, 조항 ID `calendar.rule.schedule-creation`, `main` 커밋 `a12a5af`. 원문은 이전 전과 바이트 단위로 일치하고 규칙 Git만 추적했다. 작업 사본과 새 복제본 모두 README·개발 안내·기준서 색인·내부 기준서·결정 기록·R000 기록의 여섯 링크가 같은 절에 도달했다. |
| 사용자 작업 | 작업 사본의 `calendar_app.py` 미커밋 diff가 도입 전과 같았다. 제품 커밋과 새 복제본에는 이 변경이 포함되지 않았다. 두 사본에서 관리 상태 파일이 시작 시점과 일치하고 Reader가 `R001/S01`을 복구했다. |

**자동 검증 한계.** Linker는 원문 제목 아래의 ID 주석을 제목과 연결하지 못했다. 세 원격의 기준 커밋을 지정한 뒤에도 작업 트리와 게시본 모두 `owner_fragment_mismatch`였다. 여섯 참조의 경로·절 제목·원문 ID·바이트와 Git 소유권은 별도로 검증했다. 결과는 시험 폴더의 `bases.json`, `partial.json`, `links-result.json`과 `clean/`에서 대조할 수 있다. 실제 GitHub 생성·병합 근거는 R029-E에 있다.
