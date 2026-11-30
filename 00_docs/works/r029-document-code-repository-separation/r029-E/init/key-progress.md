---
doc_type: progress
created_at: "2026-11-26"
document_lifecycle: active
approval: {state: pending}
work_status: in_progress
step_ref: R029-E/S01
work_ref: R029-E/r029-e-init-new
key:
  id: key.work.r029-e.init-new.progress
  refs: [key.work.r029-e.init-new.order, key.work.r029.criteria.init]
---

# R029-E Init 상황 진행 기록

[공통 작업서](key-work-init.md)의 순서에 따라 신규 Init부터 검증 중이다. 이후의 기존 제품 도입·복구·정상 재호출 결과도 여기에 기록한다.

## R029-E/S01 신규 Init

2026-11-26.

시험 입력은 빈 디렉터리, 팀 일정표 프로젝트, 일반형 운영, 내부 기준서 한 개, 제목 표시 끄기였다.
macOS에 설치한 Keystone 0.6.0-dev의 Init·Reader 도구를 사용했다.

| 관찰 지점 | 실행 결과 |
|---|---|
| 빈 폴더에서 조회 | 연결 묶음 0개, 활성 Step 0개, 프로젝트 안내 파일 없음. 네 가지 읽기·미리보기 실행 뒤 생성 파일 0개. |
| 기반 문서를 준비한 뒤 R000 복구 | 시험용 문서와 상태 항목을 준비하고 Reader를 별도 프로세스로 실행했다. 활성 Round `R000`, 활성 Step `R000/S01`이 복구됐다. |
| 프로젝트 안내 적용 | 호출자가 의미 검토 여부를 전달하지 않은 첫 시도는 `semantic_review_required`로 중단됐다. 빈 복제 환경에서 제안 문구를 검토하고 해당 인자를 전달하자 `AGENTS.md`가 생성됐다. |
| 시험용 수락 후 설정 조회 | 일반형, 내부 기준서 경로, R000의 수락 기록을 읽었다. 조회 전후 파일 13개의 경로와 SHA-256이 일치했다. `.git`과 제목 설정 파일은 없었다. |

기반 문서 작성과 수락은 시험자가 공급한 입력이다. 새 대화의 설치 스킬이 자연어 요청을 받고
어떤 첫 질문을 하는지, 답을 재사용하는지, 완료 뒤 조회 요청에 어떻게 응답하는지는 아직
관찰하지 않았다. 01의 재개 지점은 이 대화를 실행해 파일·응답을 함께 대조하는 것이다.

### 재사용할 시험 자료

로컬 도구 재현에 쓴 임시 프로젝트는 `/private/tmp/keystone-r029-init-01.LPS8co/project-oi9tzt6v`이다. 원본의 `00_docs/standards/01_key-project-standard.md` SHA-256은 `7d90a5db8e5ff4dda0da97f6dd1a1d3c6bf50ad79a0cfe8f8938a3528786a05c`, `00_docs/state/current.json` SHA-256은 `bf5ab7c7f14c72dfc2b42fa57ac0a70b0cd4e84c2416b09b67baaf2ee7404b6d`이다. 현재 도구 시험 결과의 비교 기준으로 쓴다. 임시 경로가 사라지면 위 시험 입력으로 재현한다. 실제 첫 대화 관찰은 빈 폴더에서 시작한다.
