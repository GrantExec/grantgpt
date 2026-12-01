# MCP Store Submission Readiness

GrantExec supports remote MCP connector submission for both public connector paths under the configured `BASE_URL`.
Production uses `BASE_URL=https://platform.grantexec.com`.

```text
https://platform.grantexec.com/mcp
https://platform.grantexec.com/grantgpt
```

Both paths route through the same role-aware MCP facade. Unauthenticated requests receive the lead-preview catalog, while authenticated requests route to customer, sales, or platform-agent tools based on the OAuth user.

## GrantGPT plugin releases

The ChatGPT package combines the [ChatGPT manifests](../../plugins/chatgpt/) with the [shared skill and icon](../../plugins/grantgpt/). Upload the resulting archive to the [GrantExec publisher dashboard](https://platform.openai.com/plugins/manage/plugin_asdk_app_6b0757d74b588191ad2b3ea7ce2fa414). For Claude, follow the [directory submission runbook](claude_submission.md).

| File                               | What it controls                                                                                                     |
| ---------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| `plugin.json`                      | Listing copy, starter prompts, version, release notes, reviewer scenarios, and walkthrough link                      |
| `mcp.json`                         | Production connection to `/grantgpt`, with guest access and dynamic OAuth client registration for connected accounts |
| `skills/grantgpt-writing/SKILL.md` | Instructions for grant discovery, profile setup, and grant-writing workflows                                         |
| `assets/grantexec-icon.png`        | GrantExec icon used in the listing and composer                                                                      |

1. Update the relevant source files in a PR. Increment the manifest version and describe the customer-facing changes in `release_notes`.
2. Run `bin/package-grantgpt` from the repository root. It prints the path to `tmp/grantgpt-<version>.zip`. The build uses Python 3.9+ and packages only the four files above.
3. Test the candidate in ChatGPT against the manifest’s positive and negative scenarios. Check grant discovery as a guest and grant matches with the reviewer account connected. Verify the walkthrough link opens signed out. Keep reviewer credentials in 1Password and enter them only in the publisher’s private reviewer fields.
4. Upload the candidate to the existing GrantGPT listing. Have the GrantExec submission owner review the listing, complete the company attestations, and submit. After approval and publication, verify the public listing, guest preview, and account connection before updating the customer launch button.

**Submitted baseline.** The November 25, 2026 upload was version `1.3.1`, SHA-256 `5084b1086df400c147fdf33952eaeb967739ddb57bed5fd4f5fe17ee94a79cd7`. Rebuilding at [the submitted source revision](https://github.com/GrantExec/grantexec-platform/tree/b93aeb998188b301beef803b82a514f1a4ee8566/plugins/grantgpt) reproduces all four submitted files byte for byte. The ZIP itself has a different checksum because the builder standardizes archive metadata and stores files without compression.

The 1.3.2 candidate updates the listing copy and task routing. A platform deployment and a publisher submission are separate releases. See the [customer journeys and product acceptance guide](grantgpt_customer_journeys.md) for the copy owners, test paths and marketing handoff.

### Install and test an iteration privately in ChatGPT

Use the GrantExec QA ChatGPT account and a staging GrantExec identity. Keep the existing publisher version and older QA installations available while reviewing the candidate.

1. Edit the listing and reviewer scenarios in `plugins/chatgpt/plugin.json`, bump its version, and edit the writing skill if the behavior changes. Build the publisher archive and run the package tests:

   ```sh
   bin/package-grantgpt
   python3 -m unittest discover -s test/ci -p test_grantgpt_package.py
   ```

2. In the company ChatGPT account, open the private **GrantGPT Mixed Onboarding QA** hosted server. Verify its server URL is `https://staging.grantexec.com/grantgpt`. Its connection uses **OAuth or no authentication**, dynamic client registration and `mcp:read` for base and default scopes. To create a replacement, use **Plugins → Add → Add custom MCP server**. Copy its technical ID from the hosted server listing. The QA builder accepts the `plugin_asdk_app_…` URL segment or its `asdk_app_…` value.

3. Build the browser rehearsal with the registered staging server ID. The existing staging QA server is used in this example:

   ```sh
   bin/package-grantgpt --browser-qa-app plugin_asdk_app_6b078bafd0e881918fae7a17a0a7b37a
   ```

   The command prints `tmp/grantgpt-<version>-browser-qa.zip`. It preserves the release skill, icon, starter prompts and customer copy, labels the private listing with the version, and replaces the publisher MCP declaration and review metadata with a hosted app reference. The private manifest explicitly points `extensions.com.openai.apps` at `./.app.json`. The publisher ZIP keeps its production endpoint and reviewer cases. Upload only the publisher ZIP to the submission dashboard.

4. In **Plugins**, choose **Add → Upload plugin archive**, select the browser QA ZIP and click **Add plugin**. Check the version and starter prompts, click **Install plugin**, and confirm the listing offers **Try in chat**. Save this private package's listing URL. For subsequent releases, use **More actions → Upload new version** on the existing private listing and supply the ZIP with an incremented manifest version. ChatGPT rejects a duplicate package name on first import and a same-version replacement on update. The guest and connected QA listings can coexist. Each has its own `Plugin_…` ID. Use that exact ID for test deep links. A local Rails test of connected launches also needs the verified local authorization and matching callback described below.

   For a genuine guest test in a workspace that already has GrantExec consent, use a separate private hosted staging connection. Choose **Use without an account** on that connection. The guest build has a distinct name and output path so it can be installed alongside the connected build:

   ```sh
   bin/package-grantgpt --guest-qa-app plugin_asdk_app_6b0c7268ad2c8191af419420f65a0d86
   ```

   On each private listing, check **Apps 1** shows the intended hosted server and **Skills 1** shows `grantgpt-writing`. The product labels and archive version alone cannot verify this binding.

5. In fresh chats, exercise these boundaries. Expand ChatGPT's **Used…** activity and inspect the tool and the named connector. A correctly formatted answer, a web result, or another previously installed connector can mask a broken QA mapping.

   | Check            | Evidence for a pass                                                                                                                                                                                                                                                                                                                              |
   | ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
   | Guest discovery  | Install the hosted connection using **Use without an account** in a QA session without existing GrantExec consent. Ask about a rural Colorado library. Verify a staging grant-preview tool call. Ask to start a profile and verify the handoff leads to staging with the supplied answers.                                                       |
   | Connected match  | Authorize the intended staging user. Ask which profiles and matches are available. Record the returned QA profile ID for the next test.                                                                                                                                                                                                          |
   | Platform handoff | From the grant toolbar, open the checklist for the New Jersey Small Cities CDBG grant. Before sending, verify the new version is selected and the grant, authorized profile and requested task survived the handoff. Verify the expected staging connector, seven checklist columns, citations to the notice and the Public Facilities deadline. |
   | Missing draft    | Open a separate draft-review workflow with that same profile and no attachment. Confirm it requests the draft and never invents a review.                                                                                                                                                                                                        |

Record the version, package digest, environment, connection state, tool source, chat URLs and result. Save review screenshots locally under `~/Desktop/<ticket-id>/`. Use synthetic QA data and omit OAuth codes and signup links from shared evidence. If the private listing shows only its skill or ChatGPT uses another connector, inspect the manifest pointer and hosted app mapping, rebuild, import and repeat. Test the published production listing separately once available.

See OpenAI's [packaging reference](https://developers.openai.com/plugins/build/plugins) and [ChatGPT testing guide](https://developers.openai.com/plugins/deploy/connect-chatgpt).

### Signup regression check for 1.3.3

Use a fresh guest session after staging has the updated `preview_profile_readiness` tool. Start with a city-run library headquartered in Dolores, Colorado that serves Utah. Verify signup shows City or Township Government and Colorado without asking again. Repeat with “local government public library serving rural Colorado.” Expect one optional clarification about the operator and headquarters. Skip it and verify the signup link still works, the two selections are open, and other known answers are prefilled.

To repeat the guest test after an OAuth rehearsal, open the private **plugin listing**. Under **Apps**, select **Connect** beside the guest QA connection, then **Use without an account**. If a synthetic account is already connected, disconnect it in the hosted connection’s settings first. A protected tool’s in-chat **Connect** prompt starts OAuth. The authenticated catalog serves existing customers and omits the guest signup tool.

For a return-to-chat test, sign in to staging as the customer who just completed signup. Check the profile on the OAuth consent screen before authorizing. Ask for the saved profile ID and first grant match in ChatGPT, and locate that same grant on the website. The website and MCP may order matches differently.

Also run the [full profile example](grantgpt_customer_journeys.md#what-carries-from-chat-into-signup) as ordinary prose in the installed plugin. Compare what the customer said, `data.profile_fields` returned by `start_onboarding_handoff`, and the selected values on the form reached from that chat's link. The response lists the actual saved form defaults. `captured_fields` lists the original answer keys and can include information that still needs clarification. For a list of cities or counties, check that the form shows a separate selection for each place. Edit one value, save, and reopen the profile.

For the paid toolbar check, open a grant with a paid QA profile whose user has no authorization for the listing. Confirm **Connect GrantGPT® to ChatGPT** opens the intended listing. If ChatGPT already has a different QA account connected, use **Connect another account** in the hosted connection's settings. Check the profiles on the consent screen, authorize the intended account, and return to the expanded grant without reloading the page. Launch a writing task and verify its grant ID and profile ID in both the new chat and the resulting answer.

On November 30, 2026, the public staging MCP carried all 20 editable fields to signup. A tester changed the grant minimum from $50,000 to $25,000, saved, and reopened the profile. All 20 values matched the reviewed form, including private foundations as the sole funding source. A second tester skipped clarification, saw blank applicant type and headquarters, and completed those details on the website. The private 1.3.3 guest plugin then authorized the first profile and returned its ID and The Daniels Fund Grants Program. The grant also appeared among the profile’s 15 website matches. The signup links for these two cases came from direct public MCP calls. See the [QA record](https://grantexec-team.atlassian.net/browse/GEP-2326?focusedCommentId=18090) for the acceptance status of additional ChatGPT and toolbar checks.

### Private 1.3.2 rehearsal

On November 29, 2026 we installed the [connected QA listing](https://chatgpt.com/plugins/Plugin_3f042e6937548191bf37bbd0806497fd) and [guest QA listing](https://chatgpt.com/plugins/Plugin_db368f9479b48191a5d704dd381d345d) in the company QA workspace. Both use the 1.3.2 release skill. Their hosted dependencies point to staging.

- Guest preview returned literacy leads with the guest connector named in activity. After consent, a synthetic public library followed the signup handoff. The editable form opened at 45% complete with its name, mission, audience, funding categories and use of funds prefilled. The guest described a local government library serving rural Colorado. That left its operator and headquarters unclear, and signup required both selections. Completing the missing fields saved the profile. Grant Prospects moved from scoring in progress to 16 matches.
- Returning to ChatGPT and requesting saved matches prompted the guest to reconnect. On the GrantExec consent screen, **Available Profiles** listed Pine Mesa Literacy QA. After authorization, ChatGPT returned the same profile (970), 16 matches and its first listed opportunity, Strengthening Families and Communities Grant Program. This guest QA connection now has customer authorization. For future guest runs, start with a fresh guest session or a separate guest connection and verify its tool activity before signup.
- The connected fixture returned profile 939 and 16 matches. In the New Jersey checklist rehearsal, the named staging connection resolved the Colorado applicant, flagged direct-applicant ineligibility, cited the passed Public Facilities deadline and returned all seven checklist columns. The draft review requested the missing application materials and left scoring unverified.
- An earlier skill-only install produced a plausible checklist via an older integration. Even after binding the correct server, a generic launch could still use another connected QA identity. Inspect the host activity and returned profile together. Publication and public OAuth remain separate release checks.

### Grant-specific launches (GEP-2326)

Paid customers see **Connect GrantGPT® to ChatGPT** until their GrantExec user authorizes the configured ChatGPT client. Customers who installed GrantGPT as guests also see this button. Selecting it opens ChatGPT in a new tab. Returning refreshes the expanded grant row and exposes the writing menu when authorization exists. GrantExec matches the OAuth application's exact registered callback, the user's refreshable, unrevoked authorization, the local `/grantgpt` resource and the read scope. This records a GrantExec authorization. ChatGPT selects its own active account and workspace.

The toolbar’s **GrantGPT®** button opens one menu headed **Continue in ChatGPT**. **Write with GrantGPT®** starts a general chat for the selected grant. A divider separates it from nine workflows grouped under **Assess the opportunity**, **Prepare an application**, and **Work with a draft**. On desktop, each group opens a submenu. On mobile, it expands in place. Each shortcut opens the ChatGPT plugin listing in a new tab with `?install&prompt=<URL-encoded task>`. With the release QA plugin installed, ChatGPT opened an unsent draft with the plugin selected and the custom prompt filled in. The task names the hosted GrantExec connection and includes the grant title, external ID, and profile ID. When multiple QA connectors were available, generic prompts sometimes selected a different profile through an older connector. Naming the hosted connection in the tested launch resolved this in the rehearsal; confirm the actual tool activity in each target workspace. The platform checks profile membership and plan access before redirecting. ChatGPT owns workspace selection, plugin installation, and account connection.

The Grant Writing button, newly generated PDF links, and the grant analysis template all use the configured listing without a workflow prompt. Previously downloaded PDFs retain their original URLs.

Local development defaults to the private staging QA listing and its verified callback. Local OAuth records drive the local toolbar. Authorizing against staging updates staging only.

For rollout, set `GRANTGPT_PLUGIN_ID` to the ID from the **published ChatGPT listing URL** and `GRANTGPT_OAUTH_REDIRECT_URI` to the exact registered OAuth callback verified by authorizing a test customer with that listing. Confirm it differs from unrelated ChatGPT connectors. If the hosted connection has a different display name than GrantGPT, set `GRANTGPT_CONNECTION_NAME` to its verified name so the workflow prompt identifies the intended tool source. With only the listing ID configured, the button reads **Open GrantGPT®** and opens the listing. Environments without a listing ID keep the custom GPT link. Verify the published link with an installed account and a first-time account, including whether the prompt survives sign-in and installation. Treat this web URL behavior as an observed integration and repeat the check when ChatGPT changes.

## Store Controls

Before submitting to an MCP app store, verify these controls in the target environment:

- Tool descriptors include a human `title` and explicit `annotations`.
- Read tools set `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, and `openWorldHint: true`.
- Write or action tools set `readOnlyHint: false`, `destructiveHint: false`, `idempotentHint: false`, and `openWorldHint: true` unless a future destructive tool intentionally changes the destructive annotation.
- MCP requests with an unexpected `Origin` header are rejected. Configure production browser/client origins with `MCP_ALLOWED_ORIGINS`; do not rely on `MCP_SKIP_ORIGIN_CHECK` outside local development or test.
- Tool inputs must come from explicit tool arguments. Descriptors should not instruct tools to read hidden Claude conversation context or transcripts.
- Pass-through integrations must call only Euna-owned or GrantExec-owned hosts. `MCP_ALLOWED_OUTBOUND_HOSTS` allows additional comma-separated owned hosts, and the host from `BASE_URL` is included automatically.
- `/.well-known/openai-apps-challenge` returns the exact value configured in `OPENAI_APPS_CHALLENGE` as plain text, and returns `404 Not Found` when `OPENAI_APPS_CHALLENGE` is unset or blank.
- The challenge path is exempt from Rack::Attack's browser-user-agent heuristics. Store domain-verification fetchers are automated HTTP clients, and a blocked fetch fails verification with a `403` that does not indicate the real cause. Verify with a non-browser client, for example `curl -sS https://platform.grantexec.com/.well-known/openai-apps-challenge`, and not only from a browser.

## Environment

Production/staging store-review environments should set:

```text
BASE_URL=https://platform.grantexec.com
MCP_ALLOWED_ORIGINS=https://claude.ai,https://chatgpt.com,https://chat.openai.com
MCP_ALLOWED_OUTBOUND_HOSTS=grantexec.com
OPENAI_APPS_CHALLENGE=openai-domain-verification=<provided-token>
```

Add Euna Grants API hosts to `MCP_ALLOWED_OUTBOUND_HOSTS` only when they are owned by Euna and are required for review. The allowlist accepts exact hosts and subdomains of configured hosts.

Prepare the public submission notes from the durable packet in [`mcp_submission_packet.md`](mcp_submission_packet.md).

## Reviewer HITL Checklist

The reviewer account and demo data are intentionally handled as a manual launch-readiness task:

- Create `reviewer@grantexec.com`.
- Disable MFA for that user during review.
- Confirm and unlock the account.
- Add the user to a demo profile with data that returns real tool responses.
- Seed representative saved grants, prospects, profile optimization data, and any Euna Grants installation expected to work during review.
- Install and authorize the connector from each store-review client using `/mcp` or `/grantgpt`.
- Run `tools/list`, one lead preview, one authenticated customer read, and any sales/platform-agent flow included in the submission notes.

## Verification

Related automated coverage:

```bash
bin/test test/mcp/mcp_store_readiness_test.rb \
  test/controllers/openai_apps_challenge_controller_test.rb \
  test/mcp/grantexec_mcp_app_test.rb \
  test/mcp/admin_mcp_app_test.rb \
  test/mcp/sales_mcp_app_test.rb \
  test/mcp/customer_mcp_app_test.rb
```

Manual verification is still required for the live reviewer account, installed client OAuth consent, and client-specific store review screens.
