# GrantGPT® plugin release guide

Build and rehearse the ChatGPT package in this repository. GrantExec Platform operates the remote MCP service and manages OAuth, the reviewer account, and routing from the grant toolbar.

## GrantGPT plugin releases

The ChatGPT package combines the [ChatGPT manifests](../../plugins/chatgpt/) with the [shared skill and icon](../../plugins/grantgpt/). Upload the resulting archive to the [GrantExec publisher dashboard](https://platform.openai.com/plugins/manage/plugin_asdk_app_6b0757d74b588191ad2b3ea7ce2fa414). For Claude, follow the [directory submission runbook](claude_submission.md).

| File                               | What it controls                                                                                                     |
| ---------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| `plugin.json`                      | Listing copy, starter prompts, version, release notes, reviewer scenarios, and walkthrough link                      |
| `mcp.json`                         | Production connection to `/grantgpt`, with guest access and dynamic OAuth client registration for connected accounts |
| `skills/grantgpt/SKILL.md` | Instructions for grant discovery, profile setup, and grant-writing workflows                                         |
| `assets/grantexec-icon.png`        | GrantExec icon used in the listing and composer                                                                      |

1. Update the relevant source files in a PR. Increment the manifest version and describe the customer-facing changes in `release_notes`.
2. Run `bin/package-grantgpt` from the repository root. It prints the path to `tmp/grantgpt-<version>.zip`. The build uses Python 3.9+ and packages only the four files above.
3. Test the candidate in ChatGPT against the manifest’s positive and negative scenarios. Check grant discovery as a guest and grant matches with the reviewer account connected. Verify the walkthrough link opens signed out. Keep reviewer credentials in 1Password and enter them only in the publisher’s private reviewer fields.
4. Upload the candidate to the existing GrantGPT listing. Have the GrantExec submission owner review the listing, complete the company attestations, and submit. After approval and publication, verify the public listing, guest preview, and account connection before updating the customer launch button.

**Submitted baseline.** The November 25, 2026 upload was version `1.3.1`, SHA-256 `5084b1086df400c147fdf33952eaeb967739ddb57bed5fd4f5fe17ee94a79cd7`. Rebuilding at [the submitted source revision](https://github.com/GrantExec/grantexec-platform/tree/b93aeb998188b301beef803b82a514f1a4ee8566/plugins/grantgpt) reproduces all four submitted files byte for byte. The ZIP itself has a different checksum because the builder standardizes archive metadata and stores files without compression.

Use the version in the [publisher manifest](../../plugins/chatgpt/plugin.json) when preparing a candidate. Verify the [customer journeys](grantgpt_customer_journeys.md) before uploading it.

### Install and test an iteration privately in ChatGPT

Use the GrantExec QA ChatGPT account and a staging GrantExec identity. Keep the existing publisher version and older QA installations available while reviewing the candidate.

1. Update the listing, reviewer scenarios, or shared skill as needed. Bump the [shared candidate version](../../README.md#build-and-test) in all three manifests. Build the publisher archive and run the package tests:

   ```sh
   bin/package-grantgpt
   python3 -m unittest discover -s test/ci -p test_grantgpt_package.py
   ```

2. In the company ChatGPT account, open the private **GrantGPT® Staging** hosted server. Verify its server URL is `https://staging.grantexec.com/grantgpt`. Its connection uses **OAuth or no authentication**, dynamic client registration and `mcp:read` for base and default scopes. To create a replacement, use **Plugins → Add → Add custom MCP server**. Copy its technical ID from the hosted server listing. The QA builder accepts the `plugin_asdk_app_…` URL segment or its `asdk_app_…` value.

3. Build the browser rehearsal with the registered staging server ID. The existing staging QA server is used in this example:

   ```sh
   bin/package-grantgpt --browser-qa-app plugin_asdk_app_6b078bafd0e881918fae7a17a0a7b37a
   ```

   The command prints `tmp/grantgpt-<version>-browser-qa.zip`. It preserves the release skill, icon, starter prompts and customer copy, names the private listing **GrantGPT® Staging**, and replaces the publisher MCP declaration and review metadata with a hosted app reference. The private manifest explicitly points `extensions.com.openai.apps` at `./.app.json`. The publisher ZIP keeps its production endpoint and reviewer cases. Upload only the publisher ZIP to the submission dashboard.

4. In **Plugins**, choose **Add → Upload plugin archive**, select the browser QA ZIP and click **Add plugin**. Check the version and starter prompts, click **Install plugin**, and confirm the listing offers **Try in chat**. Save this private package's listing URL. For subsequent releases, use **More actions → Upload new version** on the existing private listing and supply the ZIP with an incremented manifest version. ChatGPT rejects a duplicate package name on first import and a same-version replacement on update. The guest and connected QA listings can coexist. Each has its own `Plugin_…` ID. Use that exact ID for test deep links. For the platform side of a launch rehearsal, see [Grant-specific launches](#grant-specific-launches-gep-2326).

   For a genuine guest test in a workspace that already has GrantExec consent, use the separate **GrantGPT® Staging (Guest)** hosted connection and plugin. Choose **Use without an account** on that connection. The guest build has a distinct name and output path so it can be installed alongside the connected build:

   ```sh
   bin/package-grantgpt --guest-qa-app plugin_asdk_app_6b0c7268ad2c8191af419420f65a0d86
   ```

   The staging toolbar uses the connected plugin listing ID and the staging setting `GRANTGPT_CHATGPT_CONNECTION_NAME` for the connection name in its open-ended prompt. Keep that setting aligned with the **GrantGPT® Staging** connector.

   On each private listing, check **Apps 1** shows the intended hosted server and **Skills 1** shows `grantgpt`. The product labels and archive version alone cannot verify this binding. When staging deploys new tools or changes their schemas, open each private hosted server under **Settings → Plugins**, verify its staging URL, and choose **Refresh tools** under **Manage app**. Start a fresh chat and verify the updated route.

5. In fresh chats, exercise these boundaries. Expand ChatGPT's **Used…** activity and inspect the tool and the named connector. A correctly formatted answer, a web result, or another previously installed connector can mask a broken QA mapping.

   | Check            | Evidence for a pass                                                                                                                                                                                                                                                                                                                              |
   | ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
   | Guest discovery  | Install the hosted connection using **Use without an account** in a QA session without existing GrantExec consent. Ask about a rural Colorado library. Verify a staging grant-preview tool call. Ask to start a profile and verify the handoff leads to staging with the supplied answers.                                                       |
   | Connected match  | Authorize the intended staging user. Ask which profiles and matches are available. Record the returned QA profile ID for the next test.                                                                                                                                                                                                          |
   | Platform handoff | From the grant toolbar, open the checklist for the New Jersey Small Cities CDBG grant. Before sending, verify the new version is selected and the grant, authorized profile and requested task survived the handoff. Verify the expected staging connector, seven checklist columns, citations to the notice and the Public Facilities deadline. |
   | Missing draft    | Open a separate draft-review workflow with that same profile and no attachment. Confirm it requests the draft and never invents a review.                                                                                                                                                                                                        |

Run the [shared hosted acceptance cases](grantgpt_customer_journeys.md) for the picker, match comparison, preview, saved deadlines, and checklist.

Record the version, package digest, environment, connection state, tool source, chat URLs and result. Save review screenshots locally under `~/Desktop/<ticket-id>/`. Use synthetic QA data and omit OAuth codes and signup links from shared evidence. If the private listing shows only its skill or ChatGPT uses another connector, inspect the manifest pointer and hosted app mapping, rebuild, import and repeat. Test the published production listing separately once available.

See OpenAI's [packaging reference](https://developers.openai.com/plugins/build/plugins) and [ChatGPT testing guide](https://developers.openai.com/plugins/deploy/connect-chatgpt).

### Signup regression check for 1.3.3

Use a fresh guest session after staging has the updated `preview_profile_readiness` tool. Start with a city-run library headquartered in Dolores, Colorado that serves Utah. Verify signup shows City or Township Government and Colorado without asking again. Repeat with “local government public library serving rural Colorado.” Expect one optional clarification about the operator and headquarters. Skip it and verify the signup link still works, the two selections are open, and other known answers are prefilled.

To repeat the guest test after an OAuth rehearsal, open the private **plugin listing**. Under **Apps**, select **Connect** beside the guest QA connection, then **Use without an account**. If a synthetic account is already connected, disconnect it in the hosted connection’s settings first. A protected tool’s in-chat **Connect** prompt starts OAuth. The authenticated catalog serves existing customers and omits the guest signup tool.

For a return-to-chat test, sign in to staging as the customer who just completed signup. Check the profile on the OAuth consent screen before authorizing. Ask for the saved profile ID and first grant match in ChatGPT, and locate that same grant on the website. The website and MCP may order matches differently.

Also run the [full profile example](grantgpt_customer_journeys.md#what-carries-from-chat-into-signup) as ordinary prose in the installed plugin. Compare what the customer said, `data.profile_fields` returned by `start_onboarding_handoff`, and the selected values on the form reached from that chat's link. The response lists the actual saved form defaults. `captured_fields` lists the original answer keys and can include information that still needs clarification. For a list of cities or counties, check that the form shows a separate selection for each place. Edit one value, save, and reopen the profile.

For the paid toolbar check, open a grant with a paid QA profile whose user has no authorization for the listing. Confirm **Connect GrantGPT® to ChatGPT** opens the intended listing. If ChatGPT already has a different QA account connected, use **Connect another account** in the hosted connection's settings. Check the profiles on the consent screen, authorize the intended account, and return to the expanded grant without reloading the page. Launch a writing task and verify the grant and profile IDs in the prompt and tool activity, then check that the answer applies to the selected applicant.

On November 30, 2026, the public staging MCP carried all 20 editable fields to signup. A tester changed the grant minimum from $50,000 to $25,000, saved, and reopened the profile. All 20 values matched the reviewed form, including private foundations as the sole funding source. A second tester skipped clarification, saw blank applicant type and headquarters, and completed those details on the website. The private 1.3.3 guest plugin then authorized the first profile and returned its ID and The Daniels Fund Grants Program. The grant also appeared among the profile’s 15 website matches. The signup links for these two cases came from direct public MCP calls. See the [QA record](https://grantexec-team.atlassian.net/browse/GEP-2326?focusedCommentId=18090) for the acceptance status of additional ChatGPT and toolbar checks.

### Private 1.3.2 rehearsal

On November 29, 2026 we installed the [connected QA listing](https://chatgpt.com/plugins/Plugin_3f042e6937548191bf37bbd0806497fd) and [guest QA listing](https://chatgpt.com/plugins/Plugin_db368f9479b48191a5d704dd381d345d) in the company QA workspace. Both use the 1.3.2 release skill. Their hosted dependencies point to staging.

- Guest preview returned literacy leads with the guest connector named in activity. After consent, a synthetic public library followed the signup handoff. The editable form opened at 45% complete with its name, mission, audience, funding categories and use of funds prefilled. The guest described a local government library serving rural Colorado. That left its operator and headquarters unclear, and signup required both selections. Completing the missing fields saved the profile. Grant Prospects moved from scoring in progress to 16 matches.
- Returning to ChatGPT and requesting saved matches prompted the guest to reconnect. On the GrantExec consent screen, **Available Profiles** listed Pine Mesa Literacy QA. After authorization, ChatGPT returned the same profile (970), 16 matches and its first listed opportunity, Strengthening Families and Communities Grant Program. This guest QA connection now has customer authorization. For future guest runs, start with a fresh guest session or a separate guest connection and verify its tool activity before signup.
- The connected fixture returned profile 939 and 16 matches. In the New Jersey checklist rehearsal, the named staging connection resolved the Colorado applicant, flagged direct-applicant ineligibility, cited the passed Public Facilities deadline and returned all seven checklist columns. The draft review requested the missing application materials and left scoring unverified.
- An earlier skill-only install produced a plausible checklist via an older integration. Even after binding the correct server, a generic launch could still use another connected QA identity. Inspect the host activity and returned profile together. Publication and public OAuth remain separate release checks.

### Grant-specific launches (GEP-2326)

The platform builds launch links and checks profile access. This repository supplies the listing and the skill that handles the incoming task. Verify the chosen grant, profile, and hosted connection in the installed plugin. For toolbar states and acceptance criteria, see the [platform launch baseline](https://github.com/GrantExec/grantexec-platform/blob/a28eea677260e0d2f13d89dedcfb97e4da969d78/docs/api/grantgpt_customer_journeys.md#start-on-a-grant).

## Submission handoff

Prepare reviewer prompts, public links, data handling details, and expected results using the [submission packet](mcp_submission_packet.md). Keep credentials in the approved password manager and enter them in the provider’s private reviewer fields.

Platform operators own domain verification, environment settings, reviewer account provisioning, and server-side checks. Confirm these with the operator for the environment under review. [Platform store controls](https://github.com/GrantExec/grantexec-platform/blob/main/docs/api/mcp_store_submission.md#store-controls) · [Customer MCP endpoint and authentication](https://github.com/GrantExec/grantexec-platform/blob/main/docs/api/customer_mcp.md)
