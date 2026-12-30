---
doc_type: progress
created_at: "2026-12-30"
document_lifecycle: active
work_status: complete
step_ref: R036/S03
approval: {state: accepted, accepted_at: "2026-12-30", accepted_by: main}
work_ref: R036/W01
key:
  id: key.work.r036.w01.progress.s03
  refs: [key.work.r036.w01.order, key.standard.skill.discuss, key.skill.discuss, key.artifact.r034.discussion-tests]
---

# R036/S03 패널 구성과 토론

2026-12-30 [S02](key-progress-entry.md) 이후 적용 기준과 스킬의 변경이 없음을 확인했다.
원격 main은 `99a33c3`, 로컬 HEAD는 `686ed5a`였다. [Discuss 기준](../../../standards/skills/discuss/key-standard-discuss.md#공통-패널-운영)에 따라
[스킬](../../../../skills/keystone-discuss/SKILL.md#talk)에서 [명단 구성과 발언자 선택](../../../../skills/keystone-discuss/references/participation.md#choose-the-panel)을
연결했다. Talk의 의견과 반론은 대화 안에만 두고, Discussion의 파일 기록과 접수 절차를 분리했다.

## V04 명단과 발언자

독립 세션에서 아래 요청을 각각 제시해 사회자가 초대 전에 정한 구성을 확인했다. 이 검증에서는
패널을 실제로 호출하지 않았다.

| 요청 | 확인한 판단 |
|---|---|
| 옵션 80개를 비교하는 화면, 역할 미지정 | 첫 방문 탐색, 재방문 시 선택 복원, 상품 간 차이 비교를 맡을 3명을 구성했다. |
| 3명 중 B만 반품 담당자로 지정 | B를 유지하고 신청 동선과 주문번호 입력 오류를 살필 A와 C를 구성했다. |
| 첫 명단 A~D 중 “A와 C만 먼저” | 네 명일 때는 선정을 기다렸다. 후속 지시로 A·C만 확정했다. |
| 이미 A·B·C가 있는 Talk에서 A·C만 요청 | B를 명단에 남기고 A·C만 발언자로 정했다. |
| 사용자가 직접 구성할 Discussion | 인원만 묻고 등록과 초대를 보류했다. |
| 짧은 문구 비교 또는 위임 불가 | 문구 비교에는 한 명을 선택했다. 위임 불가 사례는 단일 에이전트 검토로 안내했다. |

[CLI 회귀 검사](../../../../skills/keystone-discuss/tests/test_discussion.py)의 임시 프로젝트에서
A·C의 T01 발언을 접수하고 T02에는 A의 주장에 대한 C의 반론만 접수했다. B·D 투입과 T02의
A 작업은 차단됐고 A의 프로필·진행 단계·마지막 접수는 유지됐다.

## V05 판단 변화와 재검증

합성 자료 UI-v1의 목표는 모바일 주문 목록에서 10초 안에 배송 조회를 찾는 전체 사용자 비율이다.
카드 안 버튼 X는 신규 18/20·기존 60/80, 하단 고정 버튼 Y는 신규 56/80·기존 18/20이 성공했다.
다음 달 사용자 구성은 알려 주지 않았다.

1. 별도 세션에서 A(첫 사용 경험)는 X→Y, C(자료 해석)는 Y→X 순으로 검토했다. 서로의 답과
   사용자 선호를 공개하기 전에 둘 다 X를 잠정 추천했다. A는 첫 사용자, C는 성공률이 더 낮은
   집단을 우선했다. 두 기준 모두 사용자가 정하지 않은 우선순위였다.
2. 같은 A·C에게 상대의 근거와 사회자의 반론을 전달했다. 평가 순서와 사용자 선호를 바꾸고
   신규 비중 30%를 가정하자 둘 다 Y를 추천했다. A는 X 추천을 첫 사용자에 한정했고 C는
   최저 집단 성적을 기준으로 한 추천을 철회했다. 실제 비중을 몰라 전체 판단은 유보했다.
3. [독립 판단 지침](../../../../skills/keystone-discuss/references/participation.md#independent-judgment)에
   합의한 목표와 역할별 관찰을 구분하도록 명시했다. 새 세션 두 곳에서 같은 첫 질문을 다시
   주자 A·C 모두 첫 답변부터 전체 추천의 조건을 밝혔다.

집단별 성공률이 유지된다고 가정하면 신규 비중이 3/7일 때 동률이고, 낮으면 Y, 높으면 X가 앞선다.
신규 30%일 때 X 79.5%, Y 84%로 직접 검산했다. 이 수치는 지침 검증용 가정이며 실제 사용자 조사
결과로 해석할 수 없다. 패널 호출은 최초 두 차례 각 2명과 보완 후 재검증 2명이었다.

Discuss 38건과 기준 선행·진행 기록 소유권 10건, Python 컴파일과 관련 원문 연결 검사를 통과했다.
PyYAML이 없어 기본 스킬 검사기는 실행하지 못했다. Ruby로 스킬 머리말, 표와 패키지 내 링크
19개를 확인했다. Main은 [작업서](key-work-talk.md#검증-시나리오)의 S03 범위를 수락했다.
실제 호스트별 자동 호출과 전체 회귀 검증은 S07에서 다룬다.
