---
doc_type: progress
created_at: "2026-12-01"
document_lifecycle: active
approval: {state: accepted, accepted_at: "2026-12-01", accepted_by: main}
work_status: complete
work_ref: R030/r030-project-guidance
step_ref: R030/S02
key:
  id: key.work.r030.guidance.progress.implementation
  refs: [key.work.r030.guidance.order]
---

# R030/S02 프로젝트 안내 구현

Init 스킬과 `project_guidance.py`에 합의한 지침을 반영했다.
`python3 -B -m unittest discover -s skills/tests -p test_project_guidance.py -v` 10건 통과.
신규 파일과 이전 관리 구역 모두 같은 문구를 받았고, 사용자 구역 보존과 재적용 시 무변경을 확인했다.
