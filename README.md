# GrantGPT®

GrantGPT brings GrantExec grant data and applicant profiles into a customer's AI assistant. This repository owns the assistant instructions, provider manifests, listing copy, reviewer scenarios, and release packages. The packager builds ChatGPT and Claude release packages and private QA variants, including a Microsoft 365 Copilot Cowork staging pilot.

## Build and test

From the repository root, use Python 3.9 or newer. The packager and tests use the standard library.

```sh
python3 -m unittest discover -s test/ci -p 'test_*.py'
bin/package-grantgpt
bin/package-grantgpt --claude
bin/package-grantgpt --claude-staging
bin/package-grantgpt --copilot-staging
```

The builder prints each ZIP path under `tmp/`. CI runs these commands on pull requests and pushes to main. To test against staging, build the connected or guest QA archive with its registered hosted app ID and install it in the private QA listing. [Build options and private installation](docs/api/mcp_store_submission.md#install-and-test-an-iteration-privately-in-chatgpt)

## Where to make a change

| Change | Owner and entry point |
| --- | --- |
| ChatGPT listing, starters, version, reviewer cases | [Plugin manifest](plugins/chatgpt/plugin.json) |
| Claude listing, connector, and license | [Installable plugin](plugins/grantgpt/) |
| Copilot Cowork staging manifest, icons, and tool descriptions | [Copilot staging sources](plugins/copilot-staging/) |
| Assistant behavior and grant-writing instructions | [GrantGPT writing skill](plugins/grantgpt/skills/grantgpt-writing/SKILL.md) |
| Production MCP connection bundled with ChatGPT | [MCP manifest](plugins/chatgpt/mcp.json) |
| Archive contents and QA variants | [Packager](bin/package-grantgpt) and [package tests](test/ci/test_grantgpt_package.py) |
| MCP tools, OAuth, signup, grant toolbar and launch prompts | [GrantExec Platform](https://github.com/GrantExec/grantexec-platform) |

For an update that spans both repositories, link the two PRs and check the installed plugin against the intended platform build on staging. A publisher upload and a Rails deployment are separate release steps.

## Release and review

- [Release guide](docs/api/mcp_store_submission.md) — build, rehearse, and submit a candidate. Includes the historical 1.3.1 submission reference.
- [Customer journeys](docs/api/grantgpt_customer_journeys.md) — verify guest discovery, signup, and connected writing.
- [Claude directory submission](docs/api/claude_submission.md) — prepare the production plugin and connector listings.
- [Claude staging rehearsal](docs/api/claude_staging.md) — build and test the private Claude ZIP.
- [Copilot Cowork staging pilot](docs/api/copilot_staging.md) — install the private package and verify guest preview, consent, matches and writing.
- [Submission packet](docs/api/mcp_submission_packet.md) — prepare reviewer access, prompts, and evidence.

## Pull requests

Use the platform title format, for example `fix(packaging): preserve the QA endpoint (GEP-2326)`. Use a code area for the scope and put applicable Jira keys at the end, for example `(GEP-2326, FAC-14)`. The validator checks placement for GEP, FAC, ROBO and COM tickets. Technical identifiers such as `UTF-8` and `SHA-256` can appear in the summary. Main accepts squash merges with the PR title as the commit subject. The merge rules require a fresh approval, resolved review threads, and passing title and package checks.

Codex reviews are managed in [shared repository settings](https://chatgpt.com/settings/code-review/repositories/github-1478799212). Use `@codex review` for another pass. Claude reviews PRs on open, updates and ready-for-review, and responds to `@claude` mentions once its workflow is on main. Both Claude workflows use the repository Actions secret `CLAUDE_CODE_OAUTH_TOKEN`. Reviewers use [AGENTS.md](AGENTS.md) for package-specific guidance.

Dependabot checks GitHub Actions weekly. Patch updates may queue for squash merge once the usual approvals and checks pass.

CodeQL scans Python and GitHub Actions on PRs, on main and weekly. Dependency Review checks new dependencies for high or critical vulnerabilities. GitHub also scans for provider secrets and protects pushes.
