# Working on GrantGPT

Run the Python package tests and build command in the [README](README.md) before handing off a package change. Keep generated ZIPs, credentials and private QA evidence outside version control.

## Review guidelines

- Check changes to the publisher manifest and archive against the guest and connected customer journeys. A release package must point to the production MCP endpoint. Private QA variants target their designated environment.
- Verify that listing copy and writing instructions describe capabilities available to the intended account. The platform owns tool implementations, OAuth and access control. Link the platform PR when a package change depends on it.
- Keep reviewer scenarios reproducible with synthetic inputs. Distinguish a local package check, a private installation test and a published release in PR evidence.
