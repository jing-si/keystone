For project guidance, manage only the Keystone block in the project root's `CLAUDE.md`.
Use `python3 -I -B "${CLAUDE_SKILL_DIR}/scripts/project_guidance.py" --project-root ROOT --document-root DOCS`
with the resolved paths for preview and the same entrypoint for an authorized apply.
Verify that `summary.target` is the project's `CLAUDE.md` before applying. Follow the bundled
contract's review, baseline and preservation rules. Leave `AGENTS.md` untouched even when an
earlier Init wrote it. Preserve existing `@AGENTS.md` references and check for duplicate or
conflicting guidance. Never add an import automatically. Report new-session loading separately
from the file update.

On initialize, repair, and direct bare Init in a ready project, follow the shared title-choice question using **Claude's installed helper**. Reuse the project's existing foundation. Run `python3 -I -B "${CLAUDE_SKILL_DIR}/scripts/claude_title_setup.py" status --project ROOT --document-root DOCS` with the actual project and resolved document root. If the result is `ask`, ask once and wait:

“이 프로젝트에서 Round를 선택하면 현재 도구의 세션 제목을 `R031:스킬이식` 형식으로 표시할까요? (yes/no)”

With an explicit yes (including a direct enable request), run the same command with `yes` in place of `status`. It merges the Keystone hook into this project's `.claude/settings.local.json` and clears any earlier decline. With no, use `no` to remember the answer in `.claude/keystone-title.declined`. For `enabled` or `declined` on ordinary Init, continue without asking. A settings conflict requires review. Keep inspect, explicit settings lookup and Reader read-only. This host uses only its Claude helper; skip the shared contract's Codex TOML, Codex title queue, and Codex approval setup. Use Claude permissions for scoped Git operations.

The installer's explicit `--title-project PROJECT` option uses the same enable path. Normal package installation never makes a project title choice.
