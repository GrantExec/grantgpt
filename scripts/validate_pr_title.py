"""Validate GrantExec pull request titles.

GrantExec squash-merges pull requests, so the PR title becomes the mainline
commit subject. This validator keeps the Conventional Commit scope meaningful
as a code area while allowing release automation to discover Jira keys from a
trailing title suffix.
"""

from __future__ import annotations

import argparse
import re
import sys

ALLOWED_TYPES = (
    "build",
    "chore",
    "ci",
    "docs",
    "feat",
    "fix",
    "perf",
    "refactor",
    "revert",
    "style",
    "test",
)
TITLE_PATTERN = re.compile(
    rf"^({'|'.join(ALLOWED_TYPES)})"
    r"\((?P<scope>[a-z0-9][a-z0-9._/-]*)\)"
    r"(?P<breaking>!)?: (?P<subject>.+)$"
)
RAW_SCOPE_PATTERN = re.compile(rf"^({'|'.join(ALLOWED_TYPES)})\((?P<scope>[^)]+)\)")
ISSUE_KEY = r"[A-Z][A-Z0-9]+-\d+"
# Only known project keys are unambiguous in free text (e.g. SHA-256 is a digest).
# The explicit suffix below also accepts tickets from other Jira projects.
PROJECT_TICKET = re.compile(r"\b(?:GEP|FAC|ROBO|COM)-[0-9]+\b", re.IGNORECASE)
ISSUE_SUFFIX_PATTERN = re.compile(rf" \((?P<keys>{ISSUE_KEY}(?:, {ISSUE_KEY})*)\)$")


def validate_title(title: str) -> list[str]:
    """Return validation errors for a GrantExec pull request title."""

    errors: list[str] = []
    stripped_title = title.strip()
    if title != stripped_title:
        errors.append("PR title must not start or end with whitespace.")
        title = stripped_title

    match = TITLE_PATTERN.match(title)
    if match is None:
        raw_scope_match = RAW_SCOPE_PATTERN.match(title)
        raw_scope = raw_scope_match.group("scope") if raw_scope_match else ""
        if PROJECT_TICKET.fullmatch(raw_scope):
            errors.append(
                "Jira keys belong in the trailing title suffix, not the Conventional Commit scope."
            )
        errors.append("Use '<type>(<code-area>): <summary>' with a lowercase code-area scope.")
        return errors

    if not PROJECT_TICKET.search(title):
        return errors

    suffix_match = ISSUE_SUFFIX_PATTERN.search(title)
    if suffix_match is None:
        errors.append(
            "Place Jira keys as a final suffix using uppercase project keys, for example "
            "'fix(admin): summary (GEP-1234, GEP-5678)'."
        )
        return errors

    title_without_suffix = title[: suffix_match.start()]
    if PROJECT_TICKET.search(title_without_suffix):
        errors.append("Jira keys must only appear in the final parenthetical suffix.")

    return errors


def main(argv: list[str] | None = None) -> int:
    """Validate a pull request title supplied on the command line."""

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("title", help="Pull request title to validate")
    args = parser.parse_args(argv)

    errors = validate_title(args.title)
    if not errors:
        print("PR title matches GrantExec Conventional Commit policy.")
        return 0

    for error in errors:
        print(f"error: {error}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
