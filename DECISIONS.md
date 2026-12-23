# Decisions

## AYA-FOUNDATION-01 · proposed 2026-12-22
Use read-only Actions to detect missing records. Reviewers assess meaning and freshness against the revision. This preserves human acceptance and avoids treating agent consensus as proof. Revert the workflow change if it interferes with the existing checks.

## Protected main and edge integration · approved 2026-12-23 UTC

Use `edge` for integration and development; run the existing CI jobs and clean-merge gates on its pushes. Promote reviewed changes to `main` via a pull request with current-head/current-base successful checks. The owner approved protected main, including no direct pushes, force-push or deletion; verify the actual repository rules and CI after setup. A CI verdict establishes readiness only, not merge authorization. Routine sanitized documentation may be merged autonomously after independent review and current-head CI; code, configuration, permissions, deployments and other changes require task-specific acceptance. Capy comments remain advisory. Do not grant blanket automation or expand to unrelated repositories.
