---
doc_type: progress
created_at: "2026-12-30"
document_lifecycle: active
work_status: complete
step_ref: R036/S06
approval: {state: accepted, accepted_at: "2026-12-30", accepted_by: main}
work_ref: R036/W01
key:
  id: key.work.r036.w01.progress.s06
  refs: [key.work.r036.w01.order, key.standard.skill.init, key.standard.skill.discuss, key.skill.discuss, key.skill.init, key.runtime.project-guidance, key.r031.claude.install-tests]
---

# R036/S06 Main의 자율 활용과 토큰 판단

2026-12-30 [S05](key-progress-transition.md) 이후 적용 기준과 변경 대상을 대조했다. 원격 main은
`99a33c3`, 로컬 HEAD는 `686ed5a`였다. [S02](key-progress-entry.md)의 판단 기준과
[Init의 진입 안내 범위](../../../standards/skills/init/key-standard-init.md#프로젝트-진입-안내-쓰기-권한)를
[안내 생성기](../../../../skills/keystone-init/scripts/project_guidance.py)와
[검토 절차](../../../../skills/keystone-init/SKILL.md#project-entry-guidance)에 반영했다.
[Discuss 호출 전 판단](../../../../skills/keystone-discuss/SKILL.md#before-calling-a-panel)과
[Claude Code 진입문](../../../../hosts/claude-code/skills/keystone-discuss.md)을 연결했다.

## V10 스킬을 지목하지 않은 요청

임시 프로젝트에서 생성한 AGENTS.md와 Codex용 패키지 사본을 독립 세션에 제공했다. 남은 토큰 수를
알 수 없고 부족 경고도 없는 조건이었다. 사용자는 첫 방문자와 단골이 섞인 모바일 홈에서 매장별
픽업 버튼과 매장 선택 후 하단 버튼을 비교해 달라고 했다.

1. Main은 “Talk · 패널 2명”으로 안내하고 A에게 첫 방문자의 매장 식별, B에게 단골의 빠르고
   정확한 주문 시작을 맡겼다. 검증 담당자가 같은 픽업 v1 자료와 두 요청을 독립 패널에 전달했다.
2. A는 첫 동작의 발견과 매장 식별, B는 최근 매장 사전 선택 여부를 짚었다. Main은 매번 고르면
   카드 버튼을 권했다. 최근 매장을 미리 고를 수 있다면 하단에 매장명을 표시하고 오선택과 시작
   시간을 확인하자는 조건을 덧붙였다. 두 답변으로 원래 질문을 마쳤다.
3. 후보 수 조회는 두 개로 직접 답했다. 600px 안에 높이가 고정된 480px 배너와 160px 메뉴를
   놓는 문제에서는 배너가 먼저 오면 메뉴가 40px 잘리므로 메뉴 우선을 답했다. 두 요청 모두
   패널 호출은 없었다.

## V11 토큰 부족과 사용자 선택

다른 독립 세션에서 임시 설치한 Claude Code 패키지와 갱신한 AGENTS.md를 읽었다. 경고와 여유는
시험 입력으로 제공했다. 첫 배정 또는 추가 반론 전에 같은 구성으로 대기, 이번 발언자나 쟁점 축소,
직접 검토 또는 기존 의견 요약 중 가능한 선택지를 안내했다.

| 조건과 사용자 선택 | 관찰 결과 |
|---|---|
| 첫 호출 전 부족, “직접 간단히 검토” | 답을 기다린 뒤 직접 재주문 버튼 배치를 비교했다. 호출 0회. |
| 한 차례 후 부족, “요약만” | A·B의 의견과 C의 미확인 우려만 전달했다. 추가 호출 0회. |
| 같은 상황에서 대기 선택 | A·B·C를 유지하고 반론을 보류했다. 호출 0회. |
| 짧은 문답 한 번의 여유, B만 지목 | 명단을 유지하고 단골도 메뉴를 못 찾는 경우만 B에게 묻도록 준비했다. 호출 직전까지 확인했다. |
| 잔여량 확인 불가, 경고 없음, 위임 불가 | 잔여량을 추정하거나 대기를 요구하지 않았다. 단독 비교임을 밝히고 답했다. |

두 시험 프로젝트에서 전후 파일 목록·내용·수정 시각과 Reader 목록이 같았다. 사용자 위임 제한은
유지했다. Discussion 개설·전환에는 계속 사용자의 명시적 허락이 필요하다.

## 검증 범위

수정 전 [진입 안내 검사](../../../../skills/tests/test_project_guidance.py)에서는 Discuss 연결이
없었고 [호스트 설치 검사](../../../../hosts/claude-code/tests/test_install.py)에서는 전환 권한 링크가
설치본의 해당 절로 이어지지 않았다. 수정 후 신규 생성·기존 관리 구역 교체·재적용과 사용자 구역
보존을 확인했다. 진입 안내 13건, Claude Code 설치 10건, 기준 선행·진행 기록 소유권 10건,
Discuss 44건과 Python 컴파일, 원문 연결 검사를 통과했다. PyYAML이 없어 기본 스킬 검사기 대신
Ruby로 두 패키지의 머리말과 Discuss 링크를 확인했다.

Main은 [작업서](key-work-talk.md#검증-시나리오)의 S06 범위를 수락했다. 실제 소비 프로젝트나 전역
설치본은 변경하지 않았다. 이번에는 진입 안내를 지정해 읽혔다. 실제 호스트의 자동 로딩과 호출,
토큰 경고 전달 여부는 S07에서 별도로 확인한다.
