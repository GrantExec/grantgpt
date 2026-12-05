# GrantGPT®

GrantGPT brings GrantExec grant data and applicant profiles into a customer's AI assistant. This repository owns the assistant instructions, provider manifests, listing copy, reviewer scenarios, and release packages. The packager builds ChatGPT and Claude release packages and their private QA variants.

## Named grant workflows

From a grant in GrantExec, **Write with GrantGPT® → Check eligibility** opens an editable request in the chosen assistant. For each named workflow the platform supplies an authored prompt that preserves the original workflow’s deliverable, grant title, external grant ID, and selected profile ID. When available, the launch includes labeled links to the grant document and source page for the grant seeker. The shared skill calls `get_grant_application_context` for that grant and profile, including when the user has several profiles. It resolves an access issue before using applicant facts. Open-ended writing has its own launch prompt. [Authored prompts](https://github.com/GrantExec/grantexec-platform/blob/main/config/locales/grant_gpt_workflow_prompts.en.yml) · [Shared writing skill](plugins/grantgpt/skills/grantgpt/SKILL.md)

The task determines what the assistant needs to read. For work on an application, it uses the draft, notes, CV, private template, or reviewer comments the customer attaches, pastes, or identifies in this conversation. A customer can reply with just the requested file. For funder requirements, it can open the linked notice or follow an official landing page to the application instructions. If those sources are insufficient and search is available, it searches with public opportunity details, opens the official result, and verifies the opportunity and any published cycle. Applicant details and GrantExec identifiers stay out of search queries. The platform supplies source links. Reading the linked content depends on the host.

When the evidence suffices, the assistant delivers the original requested format and finishes. It cites printed PDF pages or HTML section headings. If a part is blocked, it completes the supported work and asks for the smallest item that could change a requested finding. For example, when the NJ guidelines rule out the selected organization as a direct applicant, finish the eligibility table. Ask for partner, track-specific, or future-cycle documents only if the customer’s question depends on them.

### Workflow acceptance cases

Use the following inputs with the corresponding authored prompt. The last column gives the observable result for each case.

| Workflow | Materials available | Expected result |
| --- | --- | --- |
| A.1 Assess eligibility | SNF grant page, no attachment | Read the standing eligibility guidelines. Deliver the four-column criteria table with section citations. A completed table followed by a NOFO upload request fails. [SNF Grant Application](https://www.snf.org/en/apply-now/) |
| A.2 Create application workplan | Linked instructions list tasks and a deadline, with no estimates | Produce the five-column workplan. Leave unsupported hours, due dates and responsible parties blank in the table. Cite the published deadline separately. |
| A.3 Understand funder goals | Stale link and two official funding cycles with different priorities | Verify the applicable cycle and cite its stated priorities. Ask which cycle applies if the record cannot distinguish them. |
| A.4 Evaluate criteria | Public page gives eligibility rules and points to a portal-only scoring rubric | Identify the rubric as the missing input for scoring and ask for it or the relevant section. Use public rules alone for a separate eligibility request when sufficient. |
| A.5 Build application template | Official application form has ordered sections and a limit on one response | Build the outline in form order with prompts and the stated limit. Mark other limits unspecified. |
| A.6 Draft from existing content | Customer supplies a readable template and prior text covering two sections | Populate supported sections. Mark gaps and distinguish italicized hypothetical examples from applicant facts. |
| A.7 Create style sheet | Readable applicant draft contains two spellings of a program name | Quote the variants and give the four-column style sheet. The draft suffices without a funder search. |
| A.8 Create submission checklist | Direct notice link, link opening available, search disabled | Read the notice, send cited requirements and prerequisites to `create_submission_checklist`, and present its seven-column table. |
| A.9 Format résumé template | Official personnel form specifies headings and a two-page limit | Produce the blank template with the headings and limit. A staff CV is unnecessary. |
| A.10 Draft résumé from content | Readable bio and funder format, project role missing | Draft the supported content and ask for the role if needed to tailor the staff contribution. |
| A.11 Pre-submission review | Application draft and published evaluation criteria, no separate rubric | Review each section against the published criteria with evidence and actionable revisions. |
| A.12 Compliance check | Official requirements, no applicant draft or package | Identify what must be checked and request the package for compliance judgments. Mark unreviewed evidence as unverified. |
| A.13 Post-submission review | Submitted application and applicable criteria, no reviewer comments | Complete the retrospective. Attribute the assessment to GrantGPT and identify reviewer feedback only when supplied. |

### Private host verification

Run the acceptance cases with synthetic applicant materials in private ChatGPT and Claude QA. Record the installed candidate and staging connection, and record **opening a known link** and **searching the web** as separate host capabilities. Include a run with external links unreadable and no relevant attachment. The assistant should explain what it needs and ask for the file or excerpt. Reuse these cases for Microsoft 365 Copilot when its integration is ready. [ChatGPT rehearsal](docs/api/mcp_store_submission.md#install-and-test-an-iteration-privately-in-chatgpt) · [Claude rehearsal](docs/api/claude_staging.md)

Launch at least one case from the second of two accessible profiles. Inspect the tool activity for the exact grant, selected profile, and source actually opened. For a draft review, leave a previous same-grant file available and launch a fresh chat. Verify that it asks which draft to use. In separate runs, send only a new file or explicitly name a readable older one. Check for details unique to the selected draft. For drafting without a private template, verify it can use the application structure in the official instructions. Record any host limitation on trace visibility and keep private transcripts outside version control.

For a grant with an official landing page and no attached notice, verify that the assistant opens the page and cites the sections it used. If those sections answer the question, the response should finish without asking for an upload. [GrantExec workflow tool documentation](https://github.com/GrantExec/grantexec-platform/blob/main/docs/api/customer_mcp.md#grantgpt-workflow-tools)

## Build and test

Use the same candidate version in the [ChatGPT manifest](plugins/chatgpt/plugin.json), [Claude release manifest](plugins/grantgpt/.claude-plugin/plugin.json), and [Claude staging manifest](plugins/claude-staging/.claude-plugin/plugin.json). Both ChatGPT QA builds inherit the ChatGPT version. The package tests check version agreement. Record installation and publication separately for each host. After both QA candidates pass and the release PR merges, rebuild the ChatGPT publisher ZIP from the merged revision and point the Claude directory submission at the matching release tag on that revision. Verify each listing’s version after publication.

From the repository root, use Python 3.9 or newer. The packager and tests use the standard library.

```sh
python3 -m unittest discover -s test/ci -p 'test_*.py'
bin/package-grantgpt
bin/package-grantgpt --claude
bin/package-grantgpt --claude-staging
```

The builder prints each ZIP path under `tmp/`. CI runs these commands on pull requests and pushes to main. To test against staging, build the connected or guest QA archive with its registered hosted app ID and install it in the private QA listing. [Build options and private installation](docs/api/mcp_store_submission.md#install-and-test-an-iteration-privately-in-chatgpt)

## Where to make a change

| Change | Owner and entry point |
| --- | --- |
| ChatGPT listing, starters, version, reviewer cases | [Plugin manifest](plugins/chatgpt/plugin.json) |
| Claude listing, connector, and license | [Installable plugin](plugins/grantgpt/) |
| Assistant behavior and grant-writing instructions | [GrantGPT writing skill](plugins/grantgpt/skills/grantgpt/SKILL.md) |
| Production MCP connection bundled with ChatGPT | [MCP manifest](plugins/chatgpt/mcp.json) |
| Archive contents and QA variants | [Packager](bin/package-grantgpt) and [package tests](test/ci/test_grantgpt_package.py) |
| MCP tools, OAuth, signup, grant toolbar and launch prompts | [GrantExec Platform](https://github.com/GrantExec/grantexec-platform) |

For an update that spans both repositories, link the two PRs and check the installed plugin against the intended platform build on staging. A publisher upload and a Rails deployment are separate release steps.

## Release and review

- [Release guide](docs/api/mcp_store_submission.md) — build, rehearse, and submit a candidate. Includes the historical 1.3.1 submission reference.
- [Customer journeys](docs/api/grantgpt_customer_journeys.md) — verify guest discovery, signup, and connected writing.
- [Claude directory submission](docs/api/claude_submission.md) — prepare the production plugin and connector listings.
- [Claude staging rehearsal](docs/api/claude_staging.md) — build and test the private Claude ZIP.
- [Submission packet](docs/api/mcp_submission_packet.md) — prepare reviewer access, prompts, and evidence.

## Pull requests

Use the platform title format, for example `fix(packaging): preserve the QA endpoint (GEP-2326)`. Use a code area for the scope and put applicable Jira keys at the end, for example `(GEP-2326, FAC-14)`. The validator checks placement for GEP, FAC, ROBO and COM tickets. Technical identifiers such as `UTF-8` and `SHA-256` can appear in the summary. Main accepts squash merges with the PR title as the commit subject. The merge rules require a fresh approval, resolved review threads, and passing title and package checks.

Codex reviews are managed in [shared repository settings](https://chatgpt.com/settings/code-review/repositories/github-1478799212). Use `@codex review` for another pass. Claude reviews PRs on open, updates and ready-for-review, and responds to `@claude` mentions once its workflow is on main. Both Claude workflows use the repository Actions secret `CLAUDE_CODE_OAUTH_TOKEN`. Reviewers use [AGENTS.md](AGENTS.md) for package-specific guidance.

Dependabot checks GitHub Actions weekly. Patch updates may queue for squash merge once the usual approvals and checks pass.

CodeQL scans Python and GitHub Actions on PRs, on main and weekly. Dependency Review checks new dependencies for high or critical vulnerabilities. GitHub also scans for provider secrets and protects pushes.
