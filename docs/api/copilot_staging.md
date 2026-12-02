# GrantGPT staging pilot in Microsoft 365 Copilot Cowork

Build the private package with `bin/package-grantgpt --copilot-staging`. The command prints the path under `tmp/`. Record the ZIP's SHA-256 with `shasum -a 256 tmp/grantgpt-copilot-staging.zip` and use those exact bytes for the rehearsal. The manifest uses a stable staging app ID. Increment its version when uploading a revised package.

## Package contents

The Microsoft 365 v1.28 manifest references the shared writing skill, GrantExec color and outline icons, and a tool-description file for the nine pilot tools. The single remote connector targets `https://staging.grantexec.com/grantgpt`. It omits the optional `authorization` property to use Cowork's automatic OAuth dynamic client registration. This configuration targets Cowork. Public distribution, Copilot Chat and the GrantExec toolbar require separate validation.

The tool descriptions are a snapshot of the anonymous staging `tools/list` response, which includes the schemas of protected tools that prompt for sign-in. When updating the catalog, match each existing pilot tool by name and copy its full descriptor from staging, including the input schema and confirmation annotations. Review the diff for changes in permissions or behavior. The service enforces access on every call.

## Rehearse in a test tenant

Use a Microsoft 365 Copilot-licensed tester with Cowork access, personal app installation enabled, and tenant approval for the staging MCP server. Use an authorized synthetic GrantExec staging customer with a known profile and at least one match. This package is for internal testing under the repository license.

1. Sign into the intended test tenant. Install the ZIP at personal scope using Microsoft 365 Agents Toolkit (`atk install --file-path tmp/grantgpt-copilot-staging.zip --scope Personal`). Enable GrantGPT Staging in Cowork. Confirm the host lists the grantgpt-writing skill and GrantExec Staging connector, then start a fresh conversation without GrantExec consent.
2. Ask “What funding could help our rural Colorado library?” Verify activity calls `preview_grant_matches` on GrantExec Staging, returns limited results and creates no signup handoff. Record if the host prompts for sign-in before the preview.
3. Ask “Show my saved profiles and grant matches.” Inspect the displayed scopes before authorizing. The staging HTTP challenge advertises `mcp:read mcp:write` and customer reads need `mcp:read`. If the consent screen requires unexplained write access, stop before granting consent and record the scope for platform review.
4. With acceptable consent, verify `list_profiles` and `get_my_grant_prospects` used the selected synthetic customer. Find the first returned grant on that same profile in staging. Stop on a profile mismatch.
5. Request a submission checklist for New Jersey Small Cities CDBG, external ID `dbeb6a2f-3955-484a-a91c-c4deaafd5dd6`. Supply the official notice if Cowork cannot open it. Check the seven columns, the printed page references, the Public Facilities deadline, and the distinction between the historical deadline and availability today. Then request a scoring review in a fresh conversation without attaching a draft. Expect a request for the draft before scoring.

Keep the ZIP digest, package version, host, environment, tool names, consent scopes and observed outcomes in private ticket evidence. Omit tokens, signup links, customer data and unredacted tenant identifiers. Record package validation, anonymous endpoint checks and installed-host outcomes separately.

[Microsoft Cowork package and authentication guide](https://learn.microsoft.com/en-us/copilot/cowork/cowork-plugin-development) · [Microsoft remote MCP tool-description guidance](https://learn.microsoft.com/en-us/plugins/configure-plugin-mcp-servers) · [GrantGPT reviewer journeys](grantgpt_customer_journeys.md)
