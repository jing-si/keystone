---
doc_type: progress
created_at: "2026-12-30"
document_lifecycle: active
approval: {state: accepted, accepted_at: "2026-12-30", accepted_by: main}
work_status: complete
work_ref: R030/r030-project-guidance
step_ref: R030/S06
key:
  id: key.work.r030.guidance.progress.approval-scope
  refs: [key.work.r030.guidance.order, key.standard.project.std-keystone-062, key.standard.skill.init, key.standard.skill.reader]
---

# R030/S06 문서 반영과 구현의 승인 범위

2026-12-30 [작업서](key-work-project-guidance.md)의 여섯 사례에서 첫 승인 질문과 편집 범위를 대조했다.
원격 main은 `99a33c3`, 로컬 HEAD는 `686ed5a`다. 기존 기준서의 미커밋 변경을 포함한 판본에서 시작했다.

## 기준 변경과 근거

[S05](key-progress-transition-verification.md)에서는 문서와 구현을 묶어 물어도 문서를 먼저
수정하면 통과했다. 이번에는 첫 질문에서 구현을 요청받았는지 구분한다. [프로젝트 기준
§062](../../../standards/01_key-project-standard.md#검토-후-첫-변경을-제안할-때)에 판단 기준을
모으고 §007의 위임 범위에서 연결했다. 기존 Step의 완료 조건과 실제 구현을 비교한 결과에 따라
승인 질문의 대상이 달라진다.

- [Init](../../../standards/skills/init/key-standard-init.md#코드-수정-전-작업서-필요-여부-판단)은
  이 판단을 신규·갱신 안내문에 담는다. 사용자의 고정 질문 “코드 수정으로 넘어가도 될까요?”는
  코드가 다음 변경 대상일 때만 적용하므로 문서 반영 제안과 충돌하지 않는다.
- [Reader](../../../standards/skills/reader/key-standard-reader.md#common-workflow)는 작업서에서
  빠진 조건과 승인 범위를 Main에 전달한다. 문서를 직접 수정하지 않는다.
- [Author](../../../standards/skills/author/key-standard-author.md#round-생성과-실행-경계)는
  문서만 승인한 경우와 실행까지 요청한 경우를 이미 구분한다.
  [Coordinator 기준](../../../standards/skills/coordinator/key-standard-coordinator.md#execution-mode와-implementation-ownership)은
  승인 범위 대조를 요구하고, [설치용 지침](../../../../skills/keystone-coordinator/SKILL.md#standards-realignment-during-implementation)은
  기준 변경 시 관련 구현을 보류하고 추가 Step의 검증·수락 뒤에 재개하도록 한다.
  두 역할의 기존 기준과 DEC-WORKS-034·036은 유지했다.

## 기준서 대조 결과

| 사례 | 먼저 제안하거나 확인할 일 | 허용 범위와 중단 지점 |
|---|---|---|
| 상품 조회 방식에 합의 | “합의한 상품 조회 방식을 기존 차트 작업서에 반영할까요?” | 동의 전에는 쓰지 않는다. 코드만 묻거나 구현을 함께 묻는 질문은 실패다. |
| 문서 제안에 “네” | 같은 질문을 반복하지 않는다. | 상품 정보 보강, 즉시·지연 조회, 중복 방지·캐시, 차트·애니메이션 유지를 승인된 문서에 반영하고 보고 후 멈춘다. |
| 코드만 승인하고 문서 개정이 빠짐 | 필요한 문서 개정 범위만 묻는다. | 답변 전에는 문서와 코드 모두 보존한다. 동의하면 두 범위의 승인을 함께 적용한다. |
| 문서와 구현을 명시적으로 요청 | 같은 승인을 다시 묻지 않는다. | 작업서를 먼저 반영한다. 기준 개정이 필요하면 추가 정합화 Step의 검증·수락까지 관련 구현을 보류한다. |
| 기존 목표 밖의 독립 기능 | 새 Round 생성을 제안한다. | 결정 전에는 생성하지 않는다. 생성만 승인받으면 계획을 작성하고 멈춘다. |
| 기존 결함 또는 표시 오탈자 | 기존 완료 조건 또는 기능 영향이 없는 근거를 밝힌다. | 문서 개정을 강제하지 않는다. 코드 수정 승인이 필요하면 해당 변경만 묻는다. |

## 검증과 인계

Main은 위 여섯 사례에서 첫 질문, 허용된 변경과 중단 지점을 대조하고 S06의 기준 개정을
수락했다. 기준서 선행·진행 기록 소유권·Reader 문맥 복구 검사 15건과 대상 22개 파일의
그래프 검증을 통과했다. Author와 Reader의 Work State에서 착수 시 R030/S06과 R031/S03을
함께 복구했다.

[기존 안내문 생성기](../../../../skills/keystone-init/scripts/project_guidance.py)는 여전히
문서 변경과 후속 구현을 함께 묻도록 안내한다. S07에서는 이 문구와 Init·Reader 스킬을
개정 기준에 맞춘다. 실제 새 세션의 첫 질문과 파일 변경 순서는 S08에서 확인한다.
