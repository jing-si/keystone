---
doc_type: work_order
created_at: "2026-11-26"
document_lifecycle: active
approval: {state: accepted, accepted_at: "2026-11-30", accepted_by: main}
key:
  id: key.work.r029-f.standards-separation.order
  defined_steps: [S01, S02]
  refs: [key.work.round.r029-f.index, key.work.r029.criteria.standards-separation]
  relations:
    depends_on:
      - target: key.work.r029-e.init-new.order
work_gates:
  - dependency: key.work.r029-e.init-new.order
    applies_to:
      steps: [S01, S02]
      work_completion: true
    condition:
      work_status: complete
      approval_state: accepted
    optional: false
---

# R029-F 기준서 분리 상황 작업서

## 공통 시험 데이터

[E의 진행 기록](../../r029-E/init/key-progress.md)에서 팀 일정표 프로젝트의 설정과 내부 기준서 경로를 가져온다. 사용자가 확인한 기존 생성·연결 결과를 재사용하고, 운영 중 추가·이전은 같은 소비 프로젝트에서 이어 간다. 각 결과와 그다음 실행에 필요한 값을 [진행 기록](key-progress.md)에 남긴다.

| 사례 | 가져올 상태 | 다음 사례가 사용할 결과 |
|---|---|---|
| 최초 준비 | E와 WorldClock에서 이미 확인한 내부 작성·새 외부 생성·기존 외부 연결 | 각 실행의 근거와 실제 진입점. E의 운영 중 팀 일정표 사본을 이어 쓴다. |
| 운영 중 추가 | 내부 작성 결과의 Git 기준점, 기존 내부 규칙과 진행 중인 작업, 별도 공통 용어집 | 내부 규칙과 외부 용어집이 함께 열리는 프로젝트. 등록 경로·원격·기준 브랜치와 두 Git의 추적 상태를 기록한다. |
| 운영 중 이전 | 용어집 연결을 유지한 프로젝트에서 내부 규칙을 가리키는 문서 두 개와 무관한 미커밋 파일을 준비 | 원문 ID·본문, 두 링크, 양쪽 기준 브랜치 커밋, 외부만 반영됐을 때의 재개 지점, 새 소비 복제본에서 확인한 소유 Git |

### R029-F/S01 · 기준서 분리 실사용 검증

[검증 기준서](../key-standard-standards-separation.md)에 따라 최초 준비의 기존 근거를 확인한다. 운영 중인 제품에 용어집을 추가하고, 그 결과에서 기존 내부 규칙만 외부로 이전한다. 기존 용어집 연결과 미커밋 수정을 함께 대조한다. 임시 Git 원격과 모의 GitHub 응답을 쓴 결과에는 해당 실행 범위를 표시한다.

### R029-F/S02 · 결과와 기준 연결 점검

최초 선택한 원문부터 이전 후의 원문까지 진행 기록을 따라가며 각 조항의 ID, 사용처, 소유 Git을 확인한다. 부분 반영 중에는 성공한 작업과 남은 작업을 구분할 수 있고, 전환 뒤 새 복제본에서도 두 링크가 같은 절을 열어야 한다. 확인 결과와 미확인 범위를 [부모 R029](../../00_key-index.md)에 연결한다.
