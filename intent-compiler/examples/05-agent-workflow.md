# 05 Agent Workflow

## Raw Input

"i want an agent that watches production errors and drafts incident updates"

## Inferred Direction

The user wants an operational agent workflow with monitoring, synthesis, and approval gates.

## Chosen Depth

Depth 5: agent or system architecture.

## Output Artifact

Objective: Monitor production error signals, group related incidents, draft status updates, and wait for human approval before sending anything externally.

Components:

- Signal watcher: reads alerts, error logs, uptime checks, and deploy events.
- Grouper: clusters related errors by service, endpoint, release, and fingerprint.
- Impact estimator: summarizes affected users, duration, severity, and known mitigations.
- Update drafter: writes internal and external incident updates from approved facts.
- Review queue: shows evidence, confidence, and unresolved questions.
- Timeline tracker: records detected time, acknowledged time, mitigations, and resolution.

Human gates:

- Approve incident severity.
- Approve customer-visible updates.
- Approve final resolution summary.

Failure modes:

- Alert noise.
- Misgrouped incidents.
- Hallucinated impact.
- Leaking sensitive internal details.
- Sending updates before the team confirms facts.

Evaluation:

- Precision of incident grouping.
- Factuality of drafted updates.
- Time saved during response.
- False escalation rate.
- Percentage of drafts requiring major correction.

## Why This Depth Was Chosen

The task involves monitoring, state, drafting, approval, and safety constraints.

## What Would Be Overengineered

An autonomous incident commander that pages teams or posts customer updates without explicit approval.
