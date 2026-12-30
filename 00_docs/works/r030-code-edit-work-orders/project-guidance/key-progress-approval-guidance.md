---
doc_type: progress
created_at: "2026-12-30"
document_lifecycle: active
approval: {state: accepted, accepted_at: "2026-12-30", accepted_by: main}
work_status: complete
work_ref: R030/r030-project-guidance
step_ref: R030/S07
key:
  id: key.work.r030.guidance.progress.approval-guidance
  refs: [key.work.r030.guidance.order, key.work.r030.guidance.progress.approval-scope]
---

# R030/S07 Init과 Reader의 승인 안내 반영

2026-12-30 [S06 수락 기록](key-progress-approval-scope.md)과 [작업서](key-work-project-guidance.md)를
대조했다. 원격 main은 `99a33c3`, 로컬 HEAD는 `686ed5a`이며 열린 PR은 없었다.
S06에서 수락한 로컬 기준을 적용하고 기존 Talk·미션 관련 변경을 보존했다.

## 승인 안내 변경

[Init](../../../../skills/keystone-init/SKILL.md)과
[프로젝트 안내문 생성기](../../../../skills/keystone-init/scripts/project_guidance.py)에
첫 질문 전에 기준서와 기존 Step의 완료 조건을 대조하도록 명시했다. 새 동작에 합의하고
구현을 요청하지 않았다면 승인받아야 할 작업서·기준서 변경만 묻는다. 문서 반영에 대한 “네”는
해당 문서에만 적용한다. 반영 결과를 보고하고 구현을 제안하거나 코드·설정·테스트를 수정하지 않는다.

[Reader](../../../../skills/keystone-reader/SKILL.md)는 빠진 완료 조건과 승인 범위를 Main에
알리고 읽기 전용으로 유지한다. 코드만 승인한 경우에는 첫 편집 전에 누락된 문서 범위만 확인한다.
둘 다 요청받았으면 재질문 없이 문서를 먼저 반영한다. 기존 결함 복원과 기능 영향이 없는
국소 교정의 예외는 유지했다.

## 검증과 수락

- [회귀 검사](../../../../skills/tests/test_project_guidance.py)에서 변경 전 신규 생성·기존 안내 갱신
  두 경우에 문서와 구현을 함께 묻는 문구가 남고 Init·Reader에 새 안내가 빠져 실패함을 확인했다.
  수정 후 Python 3.12에서 관련 검사 89건이 모두 통과했다.
- 임시 프로젝트에서 새로 생성한 `AGENTS.md`와 기존 설치본이 만든 관리 구역을 갱신한 결과를
  대조했다. 두 관리 구역은 같았고 사용자 구역의 한국어 코드 승인 문구와 줄바꿈을 포함한
  앞뒤 바이트가 보존됐다. 두 경우 모두 재실행 결과가 `no_change`였다.
- 대상 27개 파일의 연결 검증에서 오류와 경고가 없었다. Author와 Reader 모두 착수한
  R030/S07과 기존 R031/S03을 복구했다.

Main이 S07을 수락했다. 전역 설치본과 실제 소비 프로젝트는 변경하지 않았다.
새 세션에서 Main과 Reader가 실제로 보이는 첫 질문과 답변별 편집 순서는 S08에서 확인한다.
