---
doc_type: progress
created_at: "2026-12-28"
document_lifecycle: active
work_status: complete
step_ref: R036/S01
approval: {state: accepted, accepted_at: "2026-12-28", accepted_by: main}
work_ref: R036/W01
key:
  id: key.work.r036.w01.progress.s01
  refs: [key.work.r036.w01.order, key.standard.project, key.standard.skill.discuss, key.standard.skill.init]
---

# R036/S01 기준 정합화

2026-12-28 [작업서](key-work-talk.md)의 합의와 V01~V15를 기준서에 대조했다. 원격 main은
`99a33c3`, 로컬 HEAD는 `686ed5a`였다. 로컬 기준서에 이미 반영된 R035 변경을 보존했다.

## 바뀐 기준과 적용 범위

- [프로젝트 기준](../../../standards/01_key-project-standard.md)의 Discuss 역할과 용어 (25),
  §030에서 Main의 자율 Talk와 사용자가 개설을 결정하는 Discussion을 구분했다.
  [Init의 프로젝트 진입 안내](../../../standards/skills/init/key-standard-init.md#프로젝트-진입-안내-쓰기-권한)에
  S06에서 전달할 범위를 명시했다. 기존 위임 제한과 사용자 지침을 그대로 적용한다.
- [Discuss 선택 기준](../../../standards/skills/discuss/key-standard-discuss.md#talk와-discussion의-선택)에
  문서 작성 권한이 없어도 가능했던 세션 검토를 Talk로 명시했다. 직접 답변, 토큰 부족 시 대기,
  패널 자동 구성, 기록 없는 인계, 개설과 진행의 구분을 S02·S03·S05·S06에 적용한다.
  기본 상한은 Talk 3차례, Discussion 6차례로 정했다. 적정성은 S07에서 확인한다.
- [정지 중 입력](../../../standards/skills/discuss/key-standard-discuss.md#일시정지-중-사용자-입력)은
  거절과 정지를 동시에 받은 경우에 더해 정지 후 답변과 전제 정정도 보존하도록 정했다.
  [기존 복구 지침](../../../../skills/keystone-discuss/references/records.md#actions-and-recovery)은
  먼저 재개하도록 안내하고 [상태 처리](../../../../skills/keystone-discuss/scripts/discussion.py)는
  정지 중 답변을 거부한다. S04에서 두 경로를 함께 수정한다.

## 유지한 기준과 검증

§001·007·026·031·032·062·064의 원천 문서, 위임, Round 생성과 실행, 메모의 권한은 그대로다.
Talk가 파일을 남기지 않으므로 [Reader](../../../standards/skills/reader/key-standard-reader.md)의
목록·조회 기준과 [Ideas](../../../standards/skills/ideas/key-standard-ideas.md)의 저장 기준도 유지했다.

V01~V03·V07~V09·V13은 요청별 기록과 실행 권한, V04~V06은 명단과 발언 범위, V10~V11은
자율 호출과 토큰 판단, V12·V14·V15는 복구와 자료 정정 기준을 대조했다. 기준 선행 및 진행 기록
소유권 검사 10건과 관련 원문 연결 검사를 통과했다. Main은 기준서 범위만 수락했다.
스킬 동작과 새 세션에서의 검증은 S02~S07에 남아 있다.
