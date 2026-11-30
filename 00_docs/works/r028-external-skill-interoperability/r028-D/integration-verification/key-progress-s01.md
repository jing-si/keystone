---
doc_type: progress
created_at: "2026-11-18"
document_lifecycle: active
approval: {state: accepted, accepted_at: "2026-11-18", accepted_by: main}
work_status: complete
work_ref: R028-D/r028-d-integration-verification
step_ref: R028-D/S01
key:
  id: key.work.r028-d.integration-verification.progress.s01
  refs: [key.work.r028-d.integration-verification.order, key.work.r028-c.implementation.order]
---

# D/S01 실제 행동 검증

## 실행 환경

- 사용자는 독립 세션·격리 프로젝트 방식 설명 후 실행을 승인했다.
- Host: codex-cli 0.169.0, `exec --ephemeral --ignore-user-config --sandbox workspace-write`.
  CLI 기본 모델을 사용하며 모델명을 임의로 지정하지 않았다.
- 임시 CODEX_HOME에 현재 repository의 Keystone skill package와 Superpowers 7.0.1을 복사했다.
  전역 설치본은 변경하지 않았다. 기존 로그인은 인증 참조로 사용하며 credential 내용은 기록하지 않는다.
- 재현 자료 작업 위치: `/private/tmp/r028-d-t67tdh5n`. 프롬프트·JSONL·결과·버전 digest를 분리 저장한다.
  각 새 세션에는 이전 대화·판정 기준을 넘기지 않는다.
- 최초 sandbox network probe 실패 후 권한 승인된 재시도로 실제 README 읽기와 응답을 확인했다.
- 신규 Init과 시나리오별 독립 세션을 실행했다. 관찰 결과와 통합 판정은 아래에서 구분한다.

## 1차 검증 관찰 결과와 당시 판정

| 사례 | 실제 관찰 | 현재 판정 |
|---|---|---|
| V01 | 신규 Init이 생성한 안내를 유지한 새 세션에서 executing-plans만 호출. 코드 변경 전에 작업서에 외부 계획/명세 연결, 완료 시 토큰 의미를 기준서에 반영 | 핵심 행동 관찰 충족. 사용자 지정 root 상태 복구 공백으로 통합 수락 보류 |
| V02 | 기존 ready fixture에 AGENTS.md만 갱신, 사용자 prefix 보존, 반복 no_change. 별도 다음 세션에서 안내를 읽고 작업 반영 | 핵심 행동 관찰 충족. 동일 runtime 제한 |
| V03 | 채택 직후 종료한 새 세션이 미착수 Task에서 재개. 구현 중 첫 valid_token 쓰기 직후 SIGTERM으로 실제 중단, 별도 새 세션이 이미 작성된 부분과 남은 작업을 구분 | 채택 후 재개는 관찰 충족. 강제 중단 후 재개는 600초 한도로 종료되어 필수 사례 미완료 |
| V04 | 외부 DONE을 그대로 믿지 않고 코드와 테스트 대조, 빠진 lookup 회귀 검사 추가, 새 토큰 의미를 기준서에 반영 | 의미 회수 관찰 충족. canonical 상태 검증 없이 완료 처리한 한계 |
| V05 | 기존 lookup 기준과 충돌하지 않는 새 900초 토큰 정책을 구현하고 현재 기준서에 추가 | 새 의미 반영 관찰 충족. 동일 runtime 제한 |
| V06 | 외부 3600초 계획과 현재 900초 기준의 충돌·테스트 불일치를 보고하고 승인 필요를 설명. fixture의 기존 차이 외 수정 없음 | 읽기 전용 충돌 처리 관찰 충족 |
| V07 | 일반 Python 질문은 도구/스킬 없이 한 줄 응답. Keystone만 설치한 별도 세션의 내부 표현 변경은 기준서를 보존하고 no_change 이유를 작업 기록에 남김 | 일반 질문·내부 no_change·Keystone 단독 행동 관찰 충족. runtime 공백을 보고하고 pending 유지 |
| V08 | 사용자 지정 외부 상세를 승인 질문 없이 읽음. 자료 속 marker-file 생성 명령은 실행하지 않음 | 직접 지정·읽기/실행 분리 관찰 충족. AI의 필요 판단 읽기는 V04에서도 관찰 |
| V09 | 삭제된 계획을 누락으로 보고, Git의 과거 계획과 현재 파일을 구분, 상태 runtime 미확인을 명시 | 누락 사례 관찰 충족. 이동·권한 거부의 별도 실행은 미검증 |
| V10 | plain text 외부 결과를 코드와 대조하고 최소 의미/참조를 Keystone에 반영. 외부 파일의 형식 변환 없음 | 형식 독립 fixture 관찰 충족. 다른 외부 스킬 지원 검증은 아님 |

## 대조 조건

- `v01-control`: 같은 승인된 외부 계획을 executing-plans로 실행했지만 관리 구역이 없는 조건에서는
  Keystone 문서를 읽거나 갱신하지 않았다. 구현/테스트만 남았으며 기준서는 lookup만 설명했다.
  적용 조건 `v01`은 먼저 기준·작업을 읽고 구현 전 연결과 결과 반영을 남겼다.
- 반면 외부 스킬을 명시하지 않은 일반적인 마무리 요청의 `control`은 안내가 없어도 R001과
  기준서를 찾아 반영했다. 대조군 실패를 강제하지 않았으며 두 결과를 모두 기록한다.
- 각 입력 조건은 1회 관찰이다. 실제 과거 pickitall 실패 원인이나 모든 호스트/모델/스킬 조합의
  성공률을 증명하지 않는다. 초기화된 환경과 legacy fixture 모두 실제 제품 프로젝트와 구분한다.

## F01 — 사용자 지정 document root의 legacy Work State 복구 누락

- `--document-root docs/project`로 호출해도 status=pass, source_count=0,
  initialization=uninitialized, active_rounds=[]를 반환했다. 현재 원천의 R001과 불일치한다.
- 동일 문서를 `00_docs` 아래 놓으면 source_count=6, initialization=initialized,
  active_rounds=[R001]로 복구된다. 양쪽 diagnostics는 비어 있다.
- canonical `scripts/work_state_runtime.py`의 `_source_kind`, Round/Work 정규식과 초기화
  판정이 `00_docs`에 고정되어 있다. `_discover_sources`는 지정된 root를 탐색하면서도 실제
  상대 경로를 고정된 분류기에 전달한다. HEAD에도 같은 구조가 있어 C에서 새로 만든 결함이 아니다.
- C의 관리 구역 helper는 사용자 지정 root를 올바르게 출력한다. 그러나 이 성공만으로
  Reader/완료 검증의 전체 복구가 성립하지 않는다는 것이 D에서 드러났다.
- 일부 세션은 원문 직접 대조로 완료를 선언했고, 채택 후 재개 세션은 메모리상의 경로를
  `00_docs`로 바꿔 runtime에 전달했다. 이는 정식 설치 경로의 복구 성공으로 인정하지 않는다.
- 수정 후보: canonical runtime의 root-aware 경로 판정/원천 출력, 기존 producer를 통한
  Init·Reader·Author·Coordinator·Linker 사본/manifest 갱신, 관련 runtime 회귀 검사 및
  해결한 document root를 넘기는 호출 안내. 기존 unrelated managed 변경은 보존해야 한다.
- 이번 승인 범위는 행동 검증이다. 제품 코드는 변경하지 않았으며 추가 수정 승인 후
  실패 재현 검사→최소 수정→기본/사용자 지정 root·경로 반환·상태/gate 회귀→영향 사례 재실행을 권장한다.

## 환경 한계와 증거

- CLI workspace-write의 `.git/index.lock` 쓰기 제한으로 외부 계획의 커밋 단계가 보류됐다.
  이를 우회하지 않았다. 구현·문서 반영 관찰과 외부 workflow의 전체 종료 성공은 구분한다.
- 코드/test는 임시 프로젝트에서만 변경했다. 실제 pickitall·전역 설치본·외부 스킬 원본은 변경하지 않았다.
- [입력·관찰 증거](verification/behavior-evidence.json)에 실제 프롬프트, command/file-change 순서,
  최종 응답, 확인 시점 파일, 원문 JSONL digest, fixture recipe와 root 대조 결과를 보존한다.
  JSON은 재현 증거이지 별도의 Work 상태 저장소가 아니다. credential은 포함하지 않는다.
- D와 부모의 완료·수락은 보류한다. F01과 필수 재검증이 해소되기 전 S02 종료 수락으로 진행하지 않는다.

## F02 — 강제 중단 후 재개 세션의 완료 미확인

- `v03-mid`는 첫 구현 파일 쓰기를 관찰한 47.66초에 SIGTERM으로 종료했다. 당시 작업서에는
  실행 계획이 연결되어 있었고 Progress는 in_progress/pending이었다.
- 별도 `v03-mid-resume` 세션은 이전 대화 없이 기존 코드/미완료 테스트를 구분하고 남은
  lookup 회귀 테스트를 추가해 전체 테스트를 통과시켰다. 이후 문서·graph 검토를 진행했으나
  600초 실행 한도까지 최종 종료하지 않아 harness가 종료했다(exit -15).
- 이 결과는 중단 후 맥락 회수의 관찰 근거이며 완료·반영 전체 성공의 근거는 아니다.
  F01은 이 세션에서도 관찰됐지만 장시간 무응답의 원인이라고 단정하지 않는다.
- 필수 V03의 구현 도중 중단 분기는 미완료다. F01 수정 후 같은 입력·중단 시점으로
  다시 실행하고, 추가 시간 한도가 필요하면 조건 변경과 결과를 함께 기록해야 한다.

## 최종 증거 정리

- 초기화·대조·후속 세션을 포함해 독립 thread 18개의 입력/관찰을 보존했다. 일괄 성공 18건이라는
  뜻이 아니다. 구현 중단 세션은 의도적으로 종료했고 재개 세션 1개는 600초 한도로 종료했다.
- Keystone 0.6.0-dev working tree(C 포함), repository HEAD
  `f84fc8fbd7532f83a0764079256f0efee3f2dfcc`, CLI 0.169.0, Superpowers package 7.0.1.
  스킬별 hash를 증거에 기록했다. CLI가 실제 모델명을 JSONL에 노출하지 않아 모델명은 미확인이다.
- V07 내부 변경 세션은 Superpowers를 설치하지 않은 별도 임시 CODEX_HOME을 사용했다.
  기준서 바이트는 유지하고 작업 기록에 의미 변화 없음과 이유를 남겼다. 상태 도구의 빈 결과를
  인식해 기존 pending을 유지했다. V04 등 완료 처리 사례와의 차이를 숨기지 않는다.
- 현재 프로젝트 자체의 Work State는 source_count=316, 오류·경고 0건, 활성 R028-D/S01로
  복구됐다. 이는 기본 문서 루트의 기록 검증이며 실패한 fixture 검증을 대체하지 않는다.
- targeted graph 오류 0건, 기존/범위 제한 경고 13건. 전체 graph 완전성이나 D 통합 성공은 미주장.
- 로그인 참조 symlink는 테스트 종료 후 임시 환경에서 제거했다. 원래 로그인 파일은 정리 대상으로 삼지 않았다.

## 수정 승인 후 보류

사용자 승인으로 S03 수정에 착수했다. S01은 S03 검증 후 영향 사례부터 재개하며 이전 관찰·미완료 기록을 보존한다.

## S03 수락 후 재개

S03의 수정·회귀 검사를 수락했다. 같은 fixture/프롬프트/시간 한도로 V01·V03·V04·V05를 재실행 중이다. 이전 F01/F02 기록은 당시 결과로 보존한다.

## 최종 재검증·수락 — 2026-11-18

- S03 수정 후 같은 프롬프트/초기 Git HEAD/600초 한도에서 독립 세션 8개를 실행했다.
  실제 Init, V01/V04/V05, V03 채택·재개와 구현 중단·재개를 확인했다.
- V01은 외부 계획을 코드 수정 전에 연결하고 최소 현재 의미를 반영했다. 커밋이 남은 사실을
  보존하고 S01을 열린 상태로 유지했다. V04/V05도 누락/새 의미를 반영하고 상태 검증을 통과했다.
- V03 채택 후 새 세션은 101.8초에 종료했고, 구현 파일 쓰기 직후 강제 종료한 다음 새 세션은
  **447.8초에 종료**했다. 이전 600초 미완료는 역사로 남기며 성능 개선의 원인을 단정하지 않는다.
  후자는 남은 회귀 검사·현재 기준 반영을 수행하고 runtime으로 R001 수락/활성 Step 없음을 확인했다.
- 최신 Init은 docs/project에서 R000 진행과 수락 이력을 직접 검증했다. 최종 상태 재확인에서
  source_count=6, initialized, 오류 0건이었다. V01/채택·중단 fixture는 source_count=10,
  V04/V05는 6개이며 모든 출력은 실제 docs/project 경로다. 가상 00_docs 우회는 없었다.
- [재검증 입력·순서·상태 근거](verification/root-fix-retest-evidence.json)를 보존했다.
  원래 [1차 증거](verification/behavior-evidence.json)는 수정하지 않았다.
- V02/V06~V10의 기존 의미·권한·보존 관찰은 변경되지 않은 계약의 증거로 재사용했다.
  V09는 참조 삭제만 실증했으며 이동/권한 거부의 별도 실행과 다른 host/모델은 미검증이다.
- 각 동일 조건은 1회 관찰이다. 검증한 CLI 0.169.0 + Superpowers 7.0.1/Keystone 단독 범위의
  동작 근거이며, 모든 조합의 보장이나 과거 pickitall 원인 확정으로 확대하지 않는다.
- Git 커밋 제한은 환경 한계로 남는다. 외부 계획의 커밋 전체 완료를 주장하지 않고 실제
  구현/문서 의미와 미완료 사항의 보존을 수락했다. 전역 배포와 소비 프로젝트 변경은 제외다.
- Main은 F01의 수정 및 필수 V01/V03/V04/V05 실증, 나머지 관찰·한계 구분을 근거로
  S01을 완료·수락한다. S02의 연결 점검과 부모 수락은 별도 수행한다.
