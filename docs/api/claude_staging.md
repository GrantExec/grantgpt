# GrantGPT in Claude staging

Build the private ZIP from the repository root with `bin/package-grantgpt --claude-staging`. It prints the upload path. The archive contains the shared GrantGPT skill, the staging manifest, and one HTTP connector pointed at `https://staging.grantexec.com/grantgpt`.

To validate the packaged files locally, extract the ZIP into an empty directory and run `claude plugin validate --strict <directory>`. Run `python3 test/ci/test_grantgpt_package.py` for packaging regression coverage.

## Rehearse in Claude

1. In the intended QA workspace, upload the ZIP as a personal plugin. Open its Connectors tab and add the staging connector. Start a fresh chat with the GrantExec account disconnected.
2. Ask “Show me two library grant previews.” Inspect the activity for `preview_grant_matches` on the staging connector. Verify that the results are limited previews.
3. Ask “Show me my saved GrantExec profiles and matches.” Check which scopes the consent screen offers before authorizing. Customer reads need `mcp:read`. Record any requested write scope for platform review.
4. With the intended synthetic staging account connected, verify the returned profile and first match against the same account in staging. Record the scope, tool source, and outcome. Keep OAuth codes, tokens, and signup links out of the evidence.

Run the [shared hosted acceptance cases](grantgpt_customer_journeys.md) in fresh chats with the installed candidate.

Use the [Claude plugin testing guide](https://claude.com/docs/plugins/build) for the host installation steps.
