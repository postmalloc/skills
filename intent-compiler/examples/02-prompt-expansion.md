# 02 Prompt Expansion

## Raw Input

"turn this into a prompt: evaluate whether our API docs are enough for new integrators"

## Inferred Direction

The user wants a reusable evaluation prompt with clear criteria and output format.

## Chosen Depth

Depth 2: prompt generation.

## Output Artifact

Evaluate whether our public API documentation is sufficient for a developer integrating with the API for the first time.

Evaluate:

- Whether the docs explain authentication clearly.
- Whether the quickstart reaches a working request.
- Whether core concepts are introduced in the right order.
- Whether error handling and rate limits are documented.
- Whether examples are complete and copy-pasteable.
- Whether reference pages connect back to common workflows.

Return:

- A short verdict.
- A table of strengths, gaps, and severity.
- The top five fixes in priority order.
- One revised quickstart outline.

Use evidence from the docs. Do not invent features that are not documented.

## Why This Depth Was Chosen

The user explicitly asked for a prompt, and the task needs evaluation criteria.

## What Would Be Overengineered

A full documentation strategy or analytics instrumentation plan.
