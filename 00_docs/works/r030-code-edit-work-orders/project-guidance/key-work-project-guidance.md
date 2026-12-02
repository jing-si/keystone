---
doc_type: work_order
created_at: "2026-12-01"
document_lifecycle: active
approval: {state: accepted, accepted_at: "2026-12-01", accepted_by: main}
key:
  id: key.work.r030.guidance.order
  defined_steps: [S01, S02, S03]
  refs: [key.work.round.r030.index, key.standard.skill.init, key.runtime.project-guidance, key.test.project-guidance]
---

# R030 코드 수정 전 작업서 필요 여부 판단

기능 점검에서 발견한 문제에 사용자가 수정 동의를 표시하면 필요한 작업서까지 건너뛰는 사례가 있었다.
코드 편집을 제안할 때 어떤 작업 근거로 진행하는지 밝히고, 필요한 작업서를 코드보다 먼저 준비한다.
이미 검토한 완료 조건과 기능에 영향이 없는 국소 교정은 기존 합의에 따라 처리한다.

| Step | 목표와 범위 | 완료 조건과 검증 | 산출물 |
|---|---|---|---|
| R030/S01 | Init의 프로젝트 진입 안내 기준을 정합화한다. | 작업서에서 발견한 결함, 기능 점검, 기능 변경, 국소 교정을 같은 기준으로 판단할 수 있는지 사용자 합의와 대조한다. | 수정된 Init 기준 조항 |
| R030/S02 | S01 기준을 Init 스킬과 프로젝트 루트 `AGENTS.md` 생성·갱신에 반영한다. | 신규 생성과 이전 안내 갱신 결과에서 판단 기준을 확인하고 사용자 지침 보존 및 재적용을 테스트한다. | Init 계약·생성 문구·회귀 테스트 |
| R030/S03 | 작업서·기준서·생성된 지침의 연결과 적용 범위를 점검한다. | 같은 SQL 수정이 요구사항 변경인지 기존 목표 복원인지, 이미 검토한 사례와 사소한 교정을 구별하는지 대조한다. Work State에서 R030을 복구한다. | 검증 근거와 확인 범위를 담은 진행 기록 |

근거는 [Init 기준서](../../../standards/skills/init/key-standard-init.md)의 프로젝트 진입 안내와
[프로젝트 기준서](../../../standards/01_key-project-standard.md)의 STD-KEYSTONE-026·062다.
S01을 마친 뒤 S02를 진행하고 S03에서 결과를 확인한다. 새 Round 권한이나 기존 사용자 지침과
충돌하는 의미 변경이 필요하면 해당 변경을 보류하고 사용자 판단을 받는다.
