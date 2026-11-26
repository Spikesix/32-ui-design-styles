# Publication and privacy

This public repository is built from an explicit selection of project source files. It contains the design resources, plugin manifest, skill, examples, documentation and reproducible maintenance scripts.

The publication excludes the original PDF binary, account-specific plugin receipts, private release identifiers, local build logs, browser profiles, dependency caches, compiled Python bytecode and workstation configuration. The handbook's extracted text and rendered page references are intentionally included; excluding the PDF does not make that handbook content private.

## Review boundaries

Before publication, review the exact Git snapshot and distribution ZIP for:

- Credentials, access tokens, private keys, database URLs and embedded URL credentials.
- Personal names, personal email addresses, local usernames and absolute workstation paths.
- Account-specific plugin IDs, release IDs and connector configuration.
- EXIF, XMP, ICC and other nonessential embedded image metadata.
- Unexpected files, hidden configuration, symlinks and generated build artifacts.
- Git author and committer identity, plus archive filenames and metadata.

The project validators provide repeatable pattern and metadata checks. A separate secret scanner supplements them before publication. Pattern checks are useful evidence, not a guarantee that every possible secret or personal detail can be recognized automatically.

The public repository URL and GitHub account handle are necessarily public. The creator is credited under the public pseudonym **Spikesix**. Source-document hashes are retained solely for source integrity. Page references use neutral numeric filenames. Current publication commits use that pseudonym and GitHub's public noreply address; the initial publication used a neutral project identity. No private name or personal email address is included.

## Runtime data

The included Python helpers and HTML examples do not contain analytics, telemetry, account integrations or network fetches. Demo interactions remain in the current page. Optional source-documentation links open third-party websites only when a reader follows them.

GitHub itself handles repository access and service metadata under its own policies. An optional [CI workflow template](ci/README.md) checks source files in GitHub Actions and does not require project secrets or access to any application backend. The template is not enabled automatically by this repository.
