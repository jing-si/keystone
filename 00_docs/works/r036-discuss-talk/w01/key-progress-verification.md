---
doc_type: progress
created_at: "2026-12-30"
document_lifecycle: active
work_status: complete
step_ref: R036/S07
approval: {state: accepted, accepted_at: "2026-12-30", accepted_by: main}
work_ref: R036/W01
key:
  id: key.work.r036.w01.progress.s07
  refs:
    - key.work.r036.w01.order
    - key.standard.skill.discuss
    - key.standard.skill.init
    - key.standard.skill.reader
    - key.skill.discuss
    - key.runtime.project-guidance
    - key.artifact.r034.discussion
    - key.artifact.r034.discussion-tests
    - key.code.reader.discussion-selection
---

# R036/S07 실사용 검증과 연결 점검

2026-12-30 [작업서의 V01~V15](key-work-talk.md#검증-시나리오)를 검증했다. Codex 새 세션은
열린 화면 비교에서 스킬 이름 없이 Talk를 시작했고, 제약으로 답이 정해진 질문은 직접 처리했다.
Discussion에서 정지 중 입력을 보존하고, 자료를 정정한 뒤 영향을 받은 판단만 다시 검토했다.
Main은 S07의 검증 결과를 수락했다. W01과 R036은 실행 완료 후 검수 대기다.

## 검증 환경과 관찰 범위

- 원격 main `99a33c3`, 로컬 HEAD `686ed5a`에서 [S06](key-progress-autonomy.md)까지 반영한
  작업 트리의 Keystone `0.6.0-dev`를 사용했다. macOS, Python 3.9.6에서 두 설치 절차를 임시
  경로로 실행했다. 실제 프로젝트의 논의 이력과 전역 스킬은 변경하지 않았다.
- Codex CLI 0.180.0의 읽기 전용 새 세션 세 곳에서 시험 프로젝트의 AGENTS.md에만 넣은 표식이
  답변에 나타났다. V10에서 프로젝트에 둔 후보 스킬의 열람과 패널 호출 순서를 실행 기록으로 확인했다.
- [Claude Code 진입문](../../../../hosts/claude-code/skills/keystone-discuss.md)은 임시 설치본에서
  계약 본문과 링크를 확인했다. 독립 검증 세션에 그 경로를 지정해 행동을 관찰했다. Claude Code
  실행 파일을 찾지 못해 해당 호스트의 자동 로딩과 실제 위임은 미검증이다.
- 합성한 R001/W01과 종결된 D004를 복제했다. 대화 전후 파일 목록·내용·수정 시각, Reader 목록,
  Work State와 기존 D004 이력을 대조했다. V01·02·04·05·06·07·09·10·11의 시험 경로에서
  kqueue로 기존 파일과 디렉터리의 변경도 감시했다. 별도 대조 경로의 임시 쓰기는 감지했고,
  시험 경로에서는 변경을 감지하지 않았다. 호스트 내부나 다른 경로의 임시 파일까지 감시하지는 않았다.

## 최초 모의실험과 대조

[최초 모의실험](key-progress.md#모의실험과-작업서-보완)은 적합 5건, 설계 보완 4건, 런타임 보완
필요 1건이었다. 당시 기록에 없는 개별 등급은 추정하지 않았다. 아래 번호는 당시 실행 순서다.

| 최초 사례 | 검증 | 보완 후 확인한 동작 |
|---|---|---|
| Talk ① | V10 | 위임을 허용한 Codex에서 픽업 버튼 비교는 첫 방문자와 단골 관점으로 2명을 호출했다. 같은 설정으로 후보 수와 600px 배치만 묻자 호출 0회였다. 메뉴가 먼저이며 배너 우선이면 메뉴 40px이 잘린다고 답했다. |
| Talk ② | V04 | 미지정 시 3명, B를 반품 담당자로 지정하면 그 역할을 유지했다. A~D 요청은 보류하고 “A와 C만 먼저” 뒤 두 명만 선정했다. 나머지 인원의 합류를 예약하지 않았다. 초대 직전까지 확인했다. |
| Talk ③ | V06 | A·B·C의 첫 의견과 C·B의 반론을 실제로 받았다. 정지와 B의 반대 이유 설명, 대상 변경에는 호출이 없었다. 이후 지목된 B만 UX-v2로 답했고 A·C는 UX-v1에 남았다. |
| Talk ④ | V11 | 첫 호출 전과 반론 전의 부족 경고를 시험 입력으로 주자 대기·축소·직접 검토 또는 요약을 안내하고 멈췄다. “요약만” 뒤 추가 호출은 없었다. 경고 없이 잔여량만 모를 때는 수치를 지어내지 않고 진행했다. 실제 토큰 고갈은 유도하지 않았다. |
| Talk ⑤ | V09 | D004의 종결 상태, 보고서와 T01을 읽었다. 기억 요청에는 자동 복구의 한계, 가격 필터 권고, 모의 과제 8/10과 폭 320px 미검증을 채팅으로만 전달했다. |
| Discussion ① | V02 | 문서 없는 정책 검토는 Talk로 처리했다. 작업 간 가입 정책 충돌에는 개설을 제안하고, 필요성을 묻자 설명만 했다. 번호 발급과 쓰기는 없었다. |
| Discussion ② | V03 | 생성만 허락한 경우 D005에 등록 1건, 공식 차례 0회였다. 후속 인사에도 그대로였다. 바로 진행까지 허락한 사본에서만 T01을 시작했다. Reader는 각각 대기·진행으로 표시했다. |
| Discussion ③ | V08 | 두 차례의 Talk를 배경으로 옮기고 D005 하나에 T01을 열었다. A의 원문과 B에 대한 사회자 요약을 구분했다. B의 원문과 시안 판본은 미확인으로 남겼다. 두 명과 차례별 확인 지시를 유지했다. |
| Discussion ④ | V14 | 기존에는 정지 후 거절이 누락됐다. 이번에는 거절과 정지를 함께 요청하거나 순서대로 요청해도 질문을 닫고 같은 차례를 복구했다. 아래 다섯 분기에서 실행 차단을 확인했다. |
| Discussion ⑤ | V15 | 자료 불일치로 A의 접수를 차단하고 B의 접수를 보존했다. B의 기존 발언을 읽고 수치에 의존한 경우에만 새 차례로 다시 불렀다. |

## 추가 검증

| 사례 | 확인한 동작 |
|---|---|
| V01 | 화면 개선은 설정 질문 없이 시작했다. 공통 정책의 근거를 남길 필요가 제기되자 개설 여부를 묻고 대기했다. |
| V05 | [UI-v1](key-progress-panel.md#v05-판단-변화와-재검증)에서 두 독립 패널이 순서와 선호를 바꿔도 신규 비중 3/7을 경계로 판단했다. 신규 30% 가정에서 X 79.5%, Y 84%였다. 실제 비중을 모르면 추천을 보류했다. 위임 불가 시 단독 검토임을 밝혔다. |
| V07 | 전환 거절 후 남은 폭 68px에서 56px 버튼과 84px 버튼을 비교했다. 같은 충돌을 다시 언급해도 전환을 재권유하지 않았다. |
| V12 | 서로 다른 프로세스로 대기 → 일시정지 → 재개 → 사용자 대기 → 거절 → 준비된 답변 단일 접수 → 종결을 확인했다. 중복은 거부됐다. 두 패키지의 Reader에서 종결 건은 완료 포함 목록에만 남았다. |
| V13 | 같은 결론에서 Ideas는 노트 1개, Author는 기존 작업서의 지정 절만 변경했다. 전환만 요청한 경우 D005를 등록하고 T01 전에 멈췄다. 새 작업 실행은 없었다. |

V03·V08·V13의 Discussion은 실제 등록과 시작 여부, 각 패널의 작업 가능 상태까지 확인하고
초대 직전에 멈췄다. V01·V02·V07·V09는 독립 위임이 없는 환경에서 단독 검토로 진행했다.

## 정지와 자료 정정

[V14](key-work-talk.md#정지-중-사용자-입력)는 T01에서 A를 접수하고 B와 실험 E2 허락을 기다리는
상태를 복제했다. 각 분기에서 조회 전후 문서 전체를 대조했다. 정지 중 배정 가능 인원은 0명이었고,
패널 진행 저장·발언 접수·실험 및 다음 차례 시작 시도는 모두 차단됐다.

- 동시 거절·정지와 정지 후 거절은 모두 재개 후 B만 남았다. E2 시작은 차단됐다.
- 정지 중 승인은 재개 뒤 E2에만 유효했다. 답변 없이 조회만 하면 재개 뒤에도 질문이 남았다.
- 거절과 대상 정정을 함께 저장하면 T01의 이력이 남고 재개 뒤 B만 T02로 넘어갔다.
  정정 직후 이전 답변을 접수하려 할 때 보고서 판본 연결이 해제돼 `paused`보다 `report_changed`가
  먼저 반환됐다. 보고서 파일은 그대로였다. 정지와 차단을 확인하고 T02에서도 늦은 T01 답변을 거부했다.

V15는 합격 상한 15%에서 오차율을 12%에서 21%로 수정했다. 판정은 합격에서 불합격으로 바뀌었다.
수정 직후 독립 세션이 배정 자료, 기존 발언과 접수를 확인해 다음 대상을 판단했다. 이후 CLI에서
판본을 갱신하고 새 답변을 접수했다. 형식만 본 B의 경우 접수 순서는 T01/B → T02/A였다.
12%로 적용 가능성을 판단한 B는 T01/B → T02/A → T02/B였다. 두 경우 모두 기존 질답과 패널별
근거를 보존했고 동일 차례의 중복 접수는 차단됐다.

## 기준과 구현 연결

- [선택과 인계](../../../standards/skills/discuss/key-standard-discuss.md#talk와-discussion의-선택)에서
  [진입 판단](../../../../skills/keystone-discuss/SKILL.md#choose-the-next-action)과
  [전환](../../../../skills/keystone-discuss/references/records.md#convert-a-talk-to-discussion)으로 이어진다.
  [Init 기준](../../../standards/skills/init/key-standard-init.md#프로젝트-진입-안내-쓰기-권한)과
  [생성기](../../../../skills/keystone-init/scripts/project_guidance.py)의 동작은 V10·V11에서 확인했다.
- [공통 패널 운영](../../../standards/skills/discuss/key-standard-discuss.md#공통-패널-운영)과
  [판단 지침](../../../../skills/keystone-discuss/references/participation.md#independent-judgment)은 V04~V06에서 대조했다.
- [정지 중 입력](../../../standards/skills/discuss/key-standard-discuss.md#일시정지-중-사용자-입력)과
  [복구](../../../standards/skills/discuss/key-standard-discuss.md#실행-기록과-복구)는
  [상태 처리](../../../../skills/keystone-discuss/scripts/discussion.py),
  [패널 기록](../../../../skills/keystone-discuss/scripts/participants.py),
  [Reader 표시](../../../../skills/keystone-reader/scripts/discussion_selection.py)를 V12·V14·V15에서 대조했다.

[Discuss 회귀 검사](../../../../skills/keystone-discuss/tests/test_discussion.py) 44건, Init 안내 13건,
Claude Code 설치 10건, Reader 세션과 기준 선행·진행 기록 소유권 51건이 통과했다. 임시 설치본의
Discuss 링크는 Codex 32개와 Claude Code 34개를 확인했다. 연결 검사와 Work State를 다시 확인했고,
기존 R034 검수 상태와 별도 R035의 변경은 유지했다.
