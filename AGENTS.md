# Working on GrantGPT

Run the Python package tests and build command in the [README](README.md) before handing off a package change. Keep generated ZIPs, credentials and private QA evidence outside version control.

## Review guidelines

- Check changes to the publisher manifest and archive against the guest and connected customer journeys. A release package must point to the production MCP endpoint. Private QA variants target their designated environment.
- Verify that listing copy and writing instructions describe capabilities available to the intended account. The platform owns tool implementations, OAuth and access control. Link the platform PR when a package change depends on it.
- Test the customer’s next decision after a selection. Use authorized GrantExec data to offer relevant choices before asking the customer to look something up. Verify that choosing one resumes the original task with the correct organization and grant without re-entry.
- Keep reviewer scenarios reproducible with synthetic inputs. Distinguish a local package check, a private installation test and a published release in PR evidence.
