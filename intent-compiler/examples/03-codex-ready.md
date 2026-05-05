# 03 Codex Ready

## Raw Input

"make this codex ready: add resumable CSV import to the existing admin app"

## Inferred Direction

The user wants an implementation-ready coding-agent prompt for a bounded feature.

## Chosen Depth

Depth 4: workflow/spec.

## Output Artifact

Goal: Add resumable CSV import to the existing admin app.

Context: Inspect the existing repository before designing. Reuse its framework, data-access patterns, background-task approach, and test tooling. Do not introduce external services unless already present.

Implementation steps:

1. Identify the existing admin import flow, data model, validation style, and test commands.
2. Add an import run record with status, source filename, total rows, processed rows, failed rows, error summary, and timestamps.
3. Parse CSV rows in chunks so progress can be persisted.
4. Make retries resume from the last committed row or idempotency key.
5. Add UI status for queued, running, completed, failed, and canceled imports.
6. Add cancellation if the app already has a task-control pattern.
7. Update docs with the import workflow and verification commands.

Edge cases:

- Empty CSV.
- Header mismatch.
- Duplicate rows.
- Invalid row that should not stop the entire import.
- Large file.
- Retry after process crash.

Tests:

- Unit tests for parser validation and chunking.
- Integration test for resumable progress.
- Idempotency test for retrying the same file.
- UI or route test for import status.
- Regression test for a failed row followed by a successful row.

Acceptance criteria:

- A fixture CSV can be imported.
- Progress survives a simulated interruption.
- Retrying does not duplicate already-imported rows.
- Row-level failures are visible.
- Tests pass using the repo's normal command.

Do not ask unless blocked by inaccessible files, contradictory requirements, or missing credentials. Final response should summarize changed files, commands run, and any remaining risks.

## Why This Depth Was Chosen

"Codex ready" implies a file-aware handoff with implementation detail, tests, and acceptance criteria.

## What Would Be Overengineered

A new import platform, queue system, or schema migration strategy before inspecting the repo.
