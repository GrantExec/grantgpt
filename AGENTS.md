# Working on the GrantGPT release repository

Author plugin changes in GrantExec Platform. Follow its [export procedure](https://github.com/GrantExec/grantexec-platform/blob/main/plugins/README.md#export-a-release) to prepare a public release PR. Preserve the repository, plugin path and historical tags used by Anthropic.

Run `python3 -m unittest discover -s test/ci` on release changes. Review the exported bundle and record the tested platform SHA. Keep private QA data and staging assets in the platform checkout.
