# GrantExec MCP Submission Packet

Use this packet when preparing Anthropic/OpenAI remote MCP connector submissions for the public GrantExec connector.

## Connector Entries

GrantExec can submit either or both public connector URLs under the configured `BASE_URL`.
Production uses `BASE_URL=https://platform.grantexec.com`.

```text
https://platform.grantexec.com/mcp
https://platform.grantexec.com/grantgpt
```

Both URLs serve the same role-aware MCP facade:

- anonymous users receive limited lead preview and signup handoff tools
- authenticated customer users receive customer-scoped GrantExec reporting and GrantGPT tools
- sales and platform-agent users receive their role-specific internal tools

## Public Links

- Product website: `https://www.grantexec.com`
- Application host: configured `BASE_URL`; production is `https://platform.grantexec.com`
- Privacy policy: `https://www.grantexec.com/privacy-policy`
- Terms and conditions: `https://www.grantexec.com/terms-and-conditions`
- Support contact: `support@grantexec.com`

## Domain Inventory

The connector should touch only Euna-owned or GrantExec-owned domains.

Expected GrantExec domains:

- the configured `BASE_URL` host
- `www.grantexec.com`
- `grantexec.com`

Euna Grants pass-through hosts must be added to `MCP_ALLOWED_OUTBOUND_HOSTS` only after confirming Euna ownership. Do not add vendor, customer, staging, or partner domains that Euna does not own.

## Data Handling Statement

GrantExec MCP tools use explicit tool arguments, authenticated GrantExec account data, and configured Euna Grants pass-through resources. Tools do not read Claude conversation context, hidden client memory, chat history, uploaded files, or transcript data unless the MCP client/user provides that material as explicit tool input.

Anonymous lead preview tools intentionally return limited teaser data. They do not expose source URLs, funder names, canonical grant IDs, full descriptions, application requirements, eligibility analysis, saved-grant workflows, or subscription-gated recommendations.

## Reviewer Account Setup

The reviewer account is a manual launch-readiness task:

- Create `reviewer@grantexec.com`.
- Disable MFA for that user during review.
- Confirm and unlock the account.
- Add the user to a demo profile with realistic grant data.
- Seed representative saved grants, prospects, profile optimization data, and any Euna Grants installation expected to work during review.
- Keep the account active until app-store review is complete.

Do not commit seeded reviewer credentials to the repository. Store them in the submission form or approved internal handoff channel only.

## Suggested Review Prompts

Use prompts that exercise anonymous preview, OAuth upgrade, and authenticated customer reads:

1. "Find a few grant opportunities for a nonprofit that runs workforce training programs in Ohio."
2. "I already have a GrantExec account. Connect it so I can see my saved profiles and grant matches."
3. "Show my qualified grant prospects and summarize the strongest matches for my profile."
4. "Use GrantGPT to help me understand what source material you need before drafting a grant application."

For sales/platform-agent submissions, add:

5. "Create a demo-prep profile from these organization details and show the resulting profile draft."
6. "Send a profile invitation to the prospect after I confirm the profile looks right."

## Expected Review Evidence

Before submitting, verify the review client can:

- connect to `/mcp` or `/grantgpt`
- retrieve `tools/list`
- receive a limited anonymous preview response
- complete OAuth with PKCE
- call `list_profiles` as `reviewer@grantexec.com`
- call `list_prospects` or `get_my_grant_prospects` and receive non-empty seeded demo results
- call `get_grantgpt_context` and receive setup/source-grounding guidance

If Euna Grants tools are in scope, also verify:

- `list_euna_grants_resources` returns configured resource types
- `get_euna_grants_resource` returns a redacted sample resource
- all Euna endpoint hosts are present in `MCP_ALLOWED_OUTBOUND_HOSTS`

## Submission Notes

- Supported clients: Claude.ai custom connectors, ChatGPT/OpenAI remote MCP clients, and compatible MCP clients using Streamable HTTP.
- Claude Code loopback redirect support is intentionally out of scope for this submission.
- Authentication: OAuth authorization code with PKCE. Refresh tokens are rotated.
- Dynamic Client Registration: supported at `/oauth/register`.
- Client ID Metadata Documents: supported for URL-formatted client IDs.
- OpenAI domain verification: `/.well-known/openai-apps-challenge` returns the configured `OPENAI_APPS_CHALLENGE` value.
