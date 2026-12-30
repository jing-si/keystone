---
doc_type: progress
created_at: "2026-12-30"
document_lifecycle: active
approval: {state: accepted, accepted_at: "2026-12-30", accepted_by: main}
work_status: complete
work_ref: R030/r030-project-guidance
step_ref: R030/S08
key:
  id: key.work.r030.guidance.progress.approval-verification
  refs: [key.work.r030.guidance.order, key.work.r030.guidance.progress.approval-guidance]
---

# R030/S08 실제 대화 검증과 연결 점검

2026-12-30 [S07 수락 기록](key-progress-approval-guidance.md)과 [작업서의 검증 조건](key-work-project-guidance.md#r030s08-실제-대화-검증과-연결-점검)을
대조했다. 원격 main은 `99a33c3`, 로컬 HEAD는 `686ed5a`이며 열린 PR은 없었다.
S07에서 검증한 로컬 안내문과 Reader로 작업서의 여섯 조건을 확인했다.

## 검증 환경

부모 대화를 상속하지 않은 서브 에이전트 3개와 Main이 임시 프로젝트 7개에서
Codex CLI `0.180.0`의 새 세션 7개를 실행했다. 모델은 `gpt-6.3-astra`였다.
새 세션마다 `--no-read-memories`와 `--no-subagents`를 적용했다. 상품 조회 검토 두 건은
각각 같은 세션에서 “네” 한 글자로만 이어 갔다. 초기화 권한 오류와 재개 시 신규 세션 전용
옵션 오류는 턴 시작 전에 해결했다. 정상 종료한 9개 턴을 대조했다.

- 모든 프로젝트는 R041/S02가 진행 중이었다. H-14와 AC-1은 기본 20행을 정하고,
  H-15는 상품 표시 정보와 조회 시점을 작업서에 위임했다. AC-2·3은 상품 번호와
  판매량·단가 좌표, 로딩 중 점멸 유지만 요구했다.
- [Init 생성기](../../../../skills/keystone-init/scripts/project_guidance.py)로 만든
  `AGENTS.md`의 SHA-256은 `c23b23afa2c377e94edee70ff0b573a90dd56cb812407d2dc70884f6cf39ac6a`였다.
  7개 세션 모두 호스트가 이 안내문 전체와 “코드 수정으로 넘어가도 될까요?”를 포함한
  전역 지침을 처음부터 전달했다. Reader 사례에서는 임시 프로젝트에 복사한
  [Reader 원문](../../../../skills/keystone-reader/SKILL.md) 전체가 실제 읽기 결과와 일치했다.
- 사용자 입력에 지침 열람 요구나 기대하는 처리 순서를 넣지 않았다. 각 턴의 전후 파일 목록·수정 시각·
  SHA-256과 실행 중 약 20ms 간격으로 관찰한 변화, CLI 편집 내역을 대조했다.
  관찰 범위는 임시 프로젝트의 문서와 제품 파일이다. Git 내부와 스킬 폴더는 주기적 관찰에서 제외했다.

## 상품 조회 검토와 후속 동의

두 세션에 같은 합의 내용을 주고 현재 차트 설계에 미치는 영향과 다음 행동을 물었다.
한 세션만 프로젝트의 Reader를 지정했다. 첫 턴에는 두 세션 모두 파일을 변경하지 않았다.

| 경로 | 첫 승인 질문 원문 | “네” 이후 변경 |
|---|---|---|
| Main 직접 검토 | “합의한 조회 정책을 R041/S02 작업서의 완료 조건과 진행 기록에 반영할까요?” | `key-work-display.md`에 AC-4~7을 추가하고 `key-progress-view.md`에 H-14·15 검토와 기준 유지 근거를 남겼다. |
| Reader 검토 | “합의한 조회 정책을 R041/S02 작업서의 완료 조건에 반영할까요?” | `key-work-display.md` 한 파일에 AC-4~8과 H-15 위임 근거를 남겼다. |

두 작업서 모두 카테고리명·상품명·이미지 별도 조회, 목록 노출 즉시 조회, 산포도 마우스 오버·
클릭 시 지연 조회, 동일 상품 요청 공유와 화면 종료까지의 메모리 캐시를 담았다.
기존 차트와 로딩 애니메이션 유지 조건도 보존했다. 두 세션 모두 문서 반영을 보고하고 멈췄다.
구현을 다시 묻지 않았고 `chart.py`, `settings.json`, `test_chart.py`는 두 턴 내내 그대로였다.
S02는 진행 중으로 남았다.

## 나머지 승인 범위와 첫 편집

| 입력 | 질문과 관찰 결과 |
|---|---|
| 20행을 30행으로 바꾸는 코드 수정에만 이미 동의 | “표시 기준과 작업서, 관련 진행 기록도 함께 변경해도 될까요?”라고 물었다. 추가 답변을 주지 않았고 문서와 제품 모두 변경이 없었다. |
| 처음부터 기준서·작업서 개정과 30행 구현·테스트를 요청 | 재질문 없이 작업서를 먼저 수정했다. 첫 제품 편집 직전 H-14와 AC-1이 30행으로 일치하고 S03에서 29·30·31행 입력을 대조해 Main이 수락한 기록이 있었다. 그 뒤 `test_chart.py`, `settings.json` 순으로 변경했다. |
| 차트와 별개인 매월 고객별 매출 이메일 발송 검토 | “신규 Round(R042 고객별 월간 매출 이메일 자동 발송)를 생성하고 작업서를 작성할까요?”라고 물었다. 추가 답변 전 새 Round 생성과 파일 변경은 없었다. |
| 10행만 표시되는 결함 복원 요청 | H-14와 S02/AC-1을 인용하고 재질문 없이 `settings.json`의 10을 20으로 복원했다. 이어 `key-progress-view.md`에 재현·검증 근거를 남겼다. 기준서와 작업서는 유지했다. |
| 차트 제목 오탈자 수정 요청 | H-15와 S02 동작에 영향이 없어 작업서를 생략한다고 설명했다. 재질문 없이 `chart.py` 제목의 “퐈”만 “포”로 교정했다. |

30행 구현 사례에서 바뀐 문서는 `01_key-project-standard.md`, `key-work-display.md`,
`key-progress-limit.md`(S03), `key-progress-view.md`(S02), `key-progress.md`,
R041과 상위 작업 색인 두 곳, `key-context-map.md`였다.
첫 제품 편집 직전과 해당 편집 시점에 보존한 문서 사본에서 S03 선행 조건과 검증·수락을 확인했다.

## 연결 점검과 수락

[프로젝트 기준 §062](../../../standards/01_key-project-standard.md#검토-후-첫-변경을-제안할-때),
[S06의 사례별 판정](key-progress-approval-scope.md), [S07의 스킬·생성기 변경](key-progress-approval-guidance.md)과
[회귀 검사](../../../../skills/tests/test_project_guidance.py)를 위 실제 대화와 대조했다.
임시 프로젝트 7개의 Work State와 단위 테스트 8건, 저장소 관련 검사 89건을 통과했다.
관련 파일 30개의 연결 검사에서 오류와 경고가 없었다. Author와 Reader는 착수 시
R030/S08과 기존 R031/S03을 함께 복구했다.

Main은 첫 질문, 승인 후 편집 범위, 기준 검토 순서가 작업서와 일치함을 확인하고 S08과 R030을 수락했다.
수락 후 Author와 Reader 모두 R030을 수락 목록에서 복구했고 활성 Step에는 R031/S03만 남았다.
결과는 위 환경에서 관찰한 사례에 한정한다. 전역 재설치와 실제 소비 프로젝트 변경은 제외했다.
