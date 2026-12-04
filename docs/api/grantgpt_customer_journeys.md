# GrantGPT® customer journeys

Use these checks with an installed candidate and synthetic QA data. Inspect the actual tool activity to confirm which hosted connection and profile supplied the response. [Private installation guide](mcp_store_submission.md#install-and-test-an-iteration-privately-in-chatgpt)

For named launches, use the [workflow acceptance cases and host checks](../../README.md#workflow-acceptance-cases).

| Journey | What to verify in the assistant |
| --- | --- |
| Discover funding as a guest | Ask for opportunities for a rural library. Confirm the guest connector returns a limited grant preview. |
| Create a profile | Provide organization details in ordinary language, request a signup link, and review the prefilled profile on staging. After saving, authorize the same customer and verify a returned match also appears in GrantExec. |
| Start writing from a grant | Select **Write with GrantGPT®** in the platform. Verify the editable prompt carries the selected grant and profile. After sending, check the context tool call. With no added writing request, expect “What would you like to work on?” Repeat from a second accessible profile to check applicant selection. |
| Get a submission checklist | Launch the checklist for New Jersey Small Cities CDBG. Verify seven checklist columns, references to the official notice, and the Public Facilities deadline. |
| Review a missing draft | Launch draft review without an attachment. Expect a request for the draft before scoring. |

Edit listing copy in the [plugin manifest](../../plugins/chatgpt/plugin.json) and assistant behavior in the [writing skill](../../plugins/grantgpt/skills/grantgpt-writing/SKILL.md). The platform owns the workflow menu, launch prompts, profile fields, signup persistence, and marketing handoff. [GEP-2326 platform acceptance baseline](https://github.com/GrantExec/grantexec-platform/blob/a28eea677260e0d2f13d89dedcfb97e4da969d78/docs/api/grantgpt_customer_journeys.md) · [Product QA record](https://grantexec-team.atlassian.net/browse/GEP-2326?focusedCommentId=18090)

### What carries from chat into signup

Run the [platform’s full synthetic profile example](https://github.com/GrantExec/grantexec-platform/blob/a28eea677260e0d2f13d89dedcfb97e4da969d78/docs/api/grantgpt_customer_journeys.md#what-carries-from-chat-into-signup) through a guest chat. Compare the customer’s answers with the handoff tool’s returned `data.profile_fields` and the form reached by the generated link. Edit one value and reopen the saved profile. Repeat with an ambiguous applicant type or headquarters and skip the clarification. The customer should be able to complete those fields at signup.
