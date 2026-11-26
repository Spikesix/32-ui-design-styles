# Installation

Choose the handbook, standalone skill or plugin package according to how you work. No server, API key or account connection is required by these resources.

## Read and run without an agent

Clone the repository or download its source ZIP from GitHub and extract it. Open `skills/ui-design-handbook/assets/examples/index.html` in a browser. The gallery and its linked examples work directly from disk.

The optional CLI needs Python 3.9+ and only its standard library. Run it from the repository root:

```sh
python skills/ui-design-handbook/scripts/handbook.py list
python skills/ui-design-handbook/scripts/handbook.py verify
```

## Standalone Codex skill

Copy the complete `skills/ui-design-handbook/` directory to one of these locations:

- **One target repository:** `<target-repository>/.agents/skills/ui-design-handbook/`
- **Your local user:** `~/.agents/skills/ui-design-handbook/`

Keep `SKILL.md`, `agents/`, `references/`, `assets/` and `scripts/` together. When redistributing the copied skill, include this repository's `LICENSE` with it. Do not copy only `SKILL.md`, because it relies on the accompanying profiles and images.

Then invoke `$ui-design-handbook` in Codex. If the skill does not appear, restart the client. Avoid installing a second same-named copy alongside an installed plugin containing this skill.

These paths follow the [official local skill discovery documentation](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills).

Other Agent Skills-compatible clients may use different installation locations. Use the complete skill directory with that client's documented workflow; this repository does not claim that every client has been tested.

## Plugin ZIP

The repository root is a portable plugin source tree. Build the distribution archive with:

```sh
python scripts/validate.py
python scripts/package.py
```

The output is `dist/ui-design-handbook-1.0.0.zip`. It contains one `ui-design-handbook/` directory with `plugin.json`, the skill and required assets. Its internal identity is preserved for compatibility; its display name is **32 UI Design Styles**.

Use that archive with a host's supported plugin import or developer-upload workflow. Import availability depends on the host and account. This GitHub repository is not itself a public listing in the OpenAI plugin directory. See the [official packaging documentation](https://developers.openai.com/plugins/build/plugins).

GitHub's **Download ZIP** is a source archive and includes repository documentation and development tools. Use `scripts/package.py` when you need the curated plugin archive.

## Requirements

| Use | Requirement |
| --- | --- |
| Read Markdown and browse examples | A browser or Markdown reader |
| CLI and packaging | Python 3.9+, standard library only |
| Full repository validation | Python 3.9+; Node.js also checks embedded JavaScript syntax |
| Automated assistant workflow | An Agent Skills-compatible host; local discovery instructions above target Codex |
