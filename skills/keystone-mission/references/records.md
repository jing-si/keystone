<!-- keystone: id=key.skill.mission.records kind=output_artifact artifact_kind=skill_source produced_from=key.work.r035-b.w01.order governed_by=key.standard.skill.mission -->

# Mission records

## Writing the brief

Use Markdown in the project's language. Headings inside an entry start at level three.
Adapt these prompts to the task. Keep facts, decisions, assumptions and questions distinct.
Do not copy a previous submission's evidence into a changed goal without checking its scope.

```markdown
### 의도와 목표
신규 회원이 가입 즉시 첫 구매에 쓸 수 있는 환영권 한 장을 받는다.

### 범위와 제외
가입, 중복 전달, 재로그인, 첫 주문 미리보기까지 확인한다. 과거 회수·보상은 별도 판단이다.

### 완료 조건과 반례
- 가입 시점부터 1,000원권이 유효하다. 지급 원장과 사용 시작 시각을 대조한다.
  20초 뒤 사용 가능해졌다면 첫 주문이 성공해도 실패다.
- 중복 전달·재로그인 후 누적 한 장, 기존 회원 로그인 추가 0장이다. 잔여량만으로 판단하지 않는다.
- 지정 실행 g1의 가입 30초 후 첫 12,000원 미리보기에서 본인 환영권으로 11,000원이 된다.
  발급 ID와 실제 계산권·소유자, 응답과 미소진을 대조한다. g0에서의 성공은 별도 근거다.

### 근거와 인계
개발자가 확인한 범위와 기준 조항을 적는다. 아직 연결된 Round가 없다.
실행 위임은 미확인이다. 다음 담당은 첫 주문 계산을 관찰할 수 있는지 확인한다.
```

For a vague request like “회원가입을 제대로 만들어 주세요”, ask what users should be able to do
after signup. A working login, valid permissions and a first-order benefit imply different goals.
Never introduce the example coupon unless the actual request supports it.

A progress note can be as short as the following. Keep the source locator and relevant version.

> 가입은 R001-A/W01에서 확인했다. W02는 범위 밖이다. 주문은 g0만 확인했다.
> g1의 첫 계산 기록이 없어 검수는 보류한다. 기존 기록을 주문 담당에게 요청한다.

## Operations

Run `python3 -IB scripts/mission.py --docs DOCS` followed by one operation. The resolved docs
directory must exist. Use the skill's absolute script path when working outside the package.
Supply an event's Markdown on standard input, not in a shell command interpolated from the user.
Use the digest from a fresh show as `D` for each mutation of an existing mission.

| Operation | Meaning |
|---|---|
| `list` or `list --query TEXT` | Read titles, IDs, paths, state and index health. |
| `show M001` or `show M001 --history` | Read the current goal and subsequent entries or the full record. Check only this ID's index entry. |
| `create --slug first-order --title "첫 주문 혜택"` | Save the brief from stdin as a draft. The helper allocates the ID. |
| `revise M001 --expected D --reason "검수 대상 변경"` | Supply the complete revised brief. Preserve old evidence as history. Recheck affected links and decisions. |
| `links M001 --expected D --ref R001-A/W01 --ref R002/S03` | Replace references with the complete new set. Use `--clear` alone to detach all. |
| `note M001 --expected D` | Record evidence, coverage, assignment limits, questions, changes or next action from stdin. |
| `confirm M001 --expected D --decision "…"` | Record the developer's actual confirmation of this draft. |
| `review M001 --expected D` | Submit the confirmed goal with the evidence summary from stdin for human review. |
| `return M001 --expected D` | Record feedback or invalid evidence from stdin. Return to the confirmed goal for rework. |
| `accept M001 --expected D --decision "…"` | Record explicit final acceptance of the submitted result by the developer. |
| `reindex` | Rebuild only the derived navigation file when authorized. |

For links, list retained IDs as well as additions. Record why each condition is or is not covered
in the brief or a note. Preserve the source spelling, including a legacy child such as `R010-a`
and Work references such as `R001/w02` (managed) or `R001/W02`. New child Round proposals
use uppercase suffixes. Refer to a Step by its Round and Step, e.g. `R001/S03` for W02-S03.
The helper checks syntax only. It has no Project, Round or permission lookup.
Never treat `--decision` as an authentication mechanism. Use the actual decision or a traceable
reference to it. No automatic confirmation, submission or acceptance on a successful check.

The newest entry is first in `missions/m001-first-order/key-mission.md`. Earlier revisions and
their decisions stay below it. Update links or add notes while draft or confirmed. A submission
is frozen until returned, accepted or revised. An accepted goal can only be revised to a fresh
draft. Revisions start without carried links. Relink only those that still apply.

A stale digest means reread and reconcile the current record. On a busy writer, wait for that
writer or verify recovery with the owner. Never delete another writer's lock. An index update
failure can follow a successful record write. Check the returned path and read the record before
repairing the index. Do not repeat a committed creation. Stop on conflicting IDs or malformed
records and preserve the sources.
