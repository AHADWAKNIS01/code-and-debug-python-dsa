Here are the repos, with the Antigravity-specific install where I found one.

**Ponytail** (anti-bloat)
- Repo: `github.com/DietrichGebert/ponytail`
- It's an open-source plugin for AI coding assistants that cuts code bloat and over-engineering.
- On tools without a plugin system it works as an instruction file, so the same rules are injected before each turn.
- I didn't find Antigravity listed explicitly, so follow the repo's README for the instruction-file route.

**Graphify** (project map)
- Repo: `github.com/Graphify-Labs/graphify`
- Install with `uv tool install graphifyy` (double y), then run `graphify install`.
- For Antigravity specifically, run `graphify antigravity install`.
- Then type `/graphify .` in the chat. Code is parsed locally with tree-sitter, so nothing leaves your machine.
- Many forks of this repo exist. Use the one above and the `graphifyy` package, since other graphify* packages on PyPI aren't affiliated.

**GSD** (planning and phases)
- Repo: `github.com/open-gsd/gsd-core`
- Don't use the original `gsd-build/get-shit-done`. The original was archived on 26/06/2026, and active development moved to open-gsd/gsd-core. The fork's discussion post says a $GSD token tied to the project was publicly linked to a rug-pull and that the original maintainer is unreachable. Old tutorials still point to the archived repo.
- Install with `npx @opengsd/gsd-core@latest`. It asks for your runtime and whether the install is global or local.
- Antigravity is supported: GSD Core lists Antigravity CLI among the agents it drives. The earlier GSD docs showed `npx get-shit-done-cc --antigravity --global`, but that is the old package name, so pick Antigravity in the new installer instead.

**Ralph Wiggum** (autonomous loop)
- Main repo: `github.com/snarktank/ralph`
- It's an autonomous agent loop that runs repeatedly until all PRD items are complete. It builds on Geoffrey Huntley's original Ralph pattern, written up at `ghuntley.com/ralph`.
- Alternative: `github.com/fstandhartinger/ralph-wiggum`, a spec-driven version where you point your AI agent at the repo and it sets up the files.
- There is also an official Claude Code plugin, but that's for Claude Code, not Antigravity. For Antigravity, use the script-based repos above.
- Always set a max-iterations limit when you run it, because the loop keeps going on its own.

**CodeRabbit** (code review)
- It's installed as an extension and is not a repo you clone. Docs: `docs.coderabbit.ai/ide`
- It works with VS Code and any editor that supports VS Code extensions. Antigravity is VS Code-based, so search for "CodeRabbit" in its extensions panel.
- The free tier gives basic reviews with limited daily usage.

If you install several, start with GSD, Graphify, and CodeRabbit. Ralph is the riskiest because it runs unattended.