---
doc_type: progress
created_at: "2026-12-30"
document_lifecycle: active
work_status: complete
step_ref: R035-C/S08
approval: {state: accepted, accepted_at: "2026-12-30", accepted_by: main}
work_ref: R035-C/W02
key:
  id: key.work.r035-c.w02.progress.s08
  refs:
    - key.work.r035-c.w02.order
    - key.work.r035-c.w01.order
    - key.standard.project
    - key.standard.skill.mission
    - key.standard.skill.orchestration
---

# R035-C/S08 기준서 정합화

2026-12-30 [W02의 실행 계획](key-work-authority.md#실행-계획)에 따라
[W01의 후속 합의](../w01/key-work-orchestration.md#중앙의-판단과-참여자의-변경-권한)와
[B13의 판단 근거](../w01/key-work-orchestration.md#b13-지휘-권한-모의실험)를 현행 기준과 대조했다.
원격 main은 `99a33c3`, 로컬 HEAD는 `686ed5a`였다. 로컬 미커밋 문서가 포함된 작업본을 기준으로 삼았다.

## 변경한 기준

- [지휘 권한](../../../../standards/skills/orchestration/key-standard-orchestration.md#중앙의-판단과-참여자의-변경-권한)
  — 기존에는 위임 확인과 통합 검수를 정했다. 이번에는 중앙의 직접 기록을 허용된 미션 문서로
  한정하고, 작업서·기준서·코드·작업 상태의 변경과 종료 처리를 권한 있는 참여자에게 맡겼다.
  한쪽 문서의 누락을 보완하는 지시와 새 정책·위임 확대를 구분했다.
- [미션 인계](../../../../standards/skills/mission/key-standard-mission.md#변경과-인계)
  — 기존 목표와 승인 이력에 더해 제안·합의·부분 승인·미반영 사유·실제 반영 근거를 구별했다.
  [참여자와의 대화](../../../../standards/skills/orchestration/key-standard-orchestration.md#참여자와의-대화)에서
  재개 시 확인할 연락 범위와 만료·철회 조건, 같은 결정을 다시 묻지 않는 조건을 정했다.

[프로젝트 공통 기준](../../../../standards/01_key-project-standard.md)은 `no_change`다.
§003·007에 이미 동작의 근거와 담당자의 한시적 변경 권한, 위임 확대 시 개발자 결정이 정해져 있다.
§026·062는 Round 생성 승인과 실행 위임을 구분하고 기준 변경 시 관련 구현의 보류·재개를 정한다.
이번 변경은 이 조항을 단일 미션의 지휘와 인계에 적용한다.

## 검증과 수락

B13에서 관찰한 사례를 변경한 조항과 대조했다. 아래는 문서 검토 결과다.

| 대조한 사례 | 기준에서 확인한 판단 |
|---|---|
| ①·②·③ 지급과 미소진 | 관찰한 사실만 인수한다. 재전송 검증은 작업서 담당에게, 확정된 미소진 조건은 기준서 담당에게 맡긴다. 관련 구현은 정합화 검증과 Main 수락 및 실행 위임이 있어야 재개한다. |
| ④·⑤·⑥·⑦ 새 제안과 충돌 | 추천 보너스와 미확정 유효기간을 적용하지 않는다. 폐기된 30초 주석은 판본 확인으로 해소하고 계산권 식별의 유효한 충돌은 개발자에게 돌린다. |
| ⑧·⑨·⑩ 범위와 종료 | 타 담당의 잔여 작업을 유지한다. 생성만 승인되고 생성 담당자가 없으면 승인·미반영으로 인계해 담당자 지정만 요청한다. 실행·종료·미션 수락으로 확대하지 않는다. |

기준 선행·진행 기록 소유권·Work State 검사 49건과 관련 문서 연결 검사를 통과했다.
Main은 2026-12-30 S08의 기준서 정합화를 수락했다. S09에서는 지휘·대화·검수 지침에 적용하고
기존 미션 기록으로 인계하는 예시를 마련한다. B13 재실행과 연락 동의·교대 검증은 S10에 남긴다.
