# GrantGPT directory submission

## Publisher account

Use the company-managed Claude Max account **techdev@grantexec.com**. Open the [directory portal](https://claude.ai/directory/manage) in a browser and check the account menu before working on either listing. The production manifest identifies GrantExec as the author. The Claude account that submits holds the listing.

At package preparation, this account could open both submission forms, had zero submissions, and showed **grantexec.com** as proven in [Help and appeals](https://claude.ai/directory/manage/help). Keep the Cloudflare TXT record in place. The publisher status was **Community**. A verified-company badge takes a separate review.

## Candidate and source

The installable folder is [plugins/grantgpt](../../plugins/grantgpt/). It holds the Claude manifest, fixed remote connector, customer README, shared skill, icon, and bundle license. From the repository root run:

```sh
python3 test/ci/test_grantgpt_package.py -v
claude plugin validate --strict plugins/grantgpt
bin/package-grantgpt --claude
```

The ZIP is for installation testing. For the directory submission use repository `GrantExec/grantgpt`, plugin path `plugins/grantgpt`, and the published tag for the candidate revision (`v<version>`). Confirm that the tag points to the tested commit. The earlier Claude submission guide specified `v1.0.1`. Current ChatGPT and Claude candidates share a version, and each host has its own publication step.

The [GrantExec LLC plugin license](../../plugins/grantgpt/LICENSE) permits customers to install and use the Claude bundle for their own or an authorized organization's grant work. The repository's root license applies separately.

## Directory entries

| Field | Value |
| --- | --- |
| Plugin name and author | GrantGPT by GrantExec |
| Connector server | `https://platform.grantexec.com/grantgpt` (one fixed URL) |
| Sign-in | OAuth when the server asks. Guests can preview grants. Account-scoped tools require user consent. |
| Product and support | [Grant writing](https://grantexec.com/grant-writing) · [GrantExec support](https://grantexec.com/contact) |
| Documentation | [GrantGPT customer README](https://github.com/GrantExec/grantgpt/tree/main/plugins/grantgpt#readme) |
| Privacy and terms | [Euna privacy policy](https://eunasolutions.com/privacy-policy/) · [GrantExec terms](https://grantexec.com/terms-and-conditions) |
| Connector icon | [GrantExec icon](../../plugins/grantgpt/.claude-plugin/icon.png) |

1. Confirm that the GitHub identity linked to this Claude account can push to the chosen release repository. For a private submission source, check the Claude GitHub App's repository access and review the portal's source-upload terms.
2. Test the customer journey in Claude using the exact production connector and a designated QA account. Confirm a guest preview, the scopes shown at sign-in, and the first saved match against the same profile in GrantExec. An existing connection to the legacy customer endpoint cannot establish this. Run the connector's remaining tool checks under the appropriate authorized identities.
3. Review the portal's data-handling answers against operational practice. Tool arguments may include applicant text, searches and profile IDs. A consented signup handoff persists data. Confirm actual retention for stored handoffs, telemetry, and account records before attesting. A handoff link's expiry alone does not establish when the stored record is deleted.
4. In the intended publisher account, submit or reuse the connector for the exact URL, then the plugin bundle. Check the listing preview for GrantGPT and GrantExec, complete company attestations with the authorized owner, and record the release commit. After approval, verify the public listing and its guest and connected journeys.

[Anthropic directory ownership](https://claude.com/docs/directory/publish) · [Plugin submission](https://claude.com/docs/plugins/submit) · [Connector submission](https://claude.com/docs/connectors/building/submission)
