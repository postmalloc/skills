# Artifact Recipes

Use these recipes to shape the output after intent and depth are selected.

## Direct Answer

When to use: The user needs a tiny answer or decision.

Required sections: None.

Optional sections: One caveat if needed.

Quality checks: Short, correct, no scaffolding.

Tiny example: `Sounds good.`

## Polished Prompt

When to use: The user explicitly asks for a prompt or wants to reuse instructions elsewhere.

Required sections: Role or objective, context, task, constraints, output format.

Optional sections: Examples, evaluation criteria, follow-up handling.

Quality checks: Specific enough to run, not overloaded with options.

Tiny example: "Evaluate whether our API docs are enough for a first-time integrator. Check authentication, quickstart, examples, errors, and rate limits. Return gaps by severity plus the top five fixes."

## Codex Prompt

When to use: The user wants a coding agent to implement work.

Required sections: Goal, context, repo/file expectations, implementation steps, edge cases, tests, documentation updates, acceptance criteria, do-not-ask-unless-blocked instruction, final response requirements.

Optional sections: Known constraints, non-goals, migration notes.

Quality checks: File-aware, testable, scoped, and explicit about completion.

Tiny example: "Implement resumable CSV import in the existing admin app. Inspect current import patterns first, add parser and resume tests, update docs, and finish with commands run."

## PRD

When to use: Product behavior needs definition before implementation.

Required sections: Problem, users, goals, non-goals, user flows, requirements, edge cases, metrics, rollout.

Optional sections: Open questions, competitive notes, analytics events.

Quality checks: User-visible behavior is concrete and testable.

Tiny example: A PRD for saved searches with create/edit/delete, empty states, and notification settings.

## Architecture Note

When to use: Technical design and tradeoffs need alignment.

Required sections: Context, goals, constraints, options considered, proposed design, data flow, risks, rollout, tests.

Optional sections: Sequence diagrams, migration plan, observability.

Quality checks: Explains why this design fits the constraints.

Tiny example: Choosing a queue-backed importer over request-time processing.

## Research Plan

When to use: The user asks whether an idea is novel, true, feasible, or worth pursuing.

Required sections: Research question, hypotheses, source types, search queries, comparison criteria, evidence table, synthesis plan.

Optional sections: Expert interviews, replication plan, literature map.

Quality checks: Separates what to search from how to judge findings.

Tiny example: A prior-art plan for "intent compilation" across prompt engineering, agents, and workflow automation.

## Agent Workflow

When to use: The task involves continuous monitoring, tools, delegation, memory, or multi-step autonomy.

Required sections: Objective, agents/components, triggers, inputs, tools, state, human approvals, failure modes, evals.

Optional sections: Scheduling, permissions, cost controls.

Quality checks: Human control points and failure handling are explicit.

Tiny example: Error watcher -> incident grouper -> update drafter -> human reviewer -> status tracker.

## Skill Design

When to use: The user asks whether something can become a reusable Agent Skill.

Required sections: Skill purpose, triggers, procedure, references, scripts/assets, examples, validation.

Optional sections: Subskills, installation notes, eval cases.

Quality checks: `SKILL.md` stays concise and reference files carry depth.

Tiny example: A skill for turning messy meeting notes into decisions and task tickets.

## Email/Message

When to use: The user needs communication with tone control.

Required sections: The message itself.

Optional sections: Subject line, variants, notes on assumptions.

Quality checks: Matches tone, does not add commitments, short enough to send.

Tiny example: "Hi, I wanted to ask whether this role supports remote work and contractor arrangements. I am flexible on structure and happy to discuss what works best."

## Debugging Plan

When to use: The user has symptoms, logs, flaky tests, or suspected causes.

Required sections: Symptom, hypotheses, reproduction, instrumentation, isolation steps, fix criteria, regression tests.

Optional sections: Risk ranking, rollback plan.

Quality checks: Moves from evidence to narrowed cause, not random fixes.

Tiny example: Reproduce auth flake with parallel test runs, add timestamped session logs, isolate token refresh race.

## Decision Memo

When to use: The user needs to choose between options.

Required sections: Decision, context, options, criteria, recommendation, tradeoffs, next step.

Optional sections: Reversible/irreversible analysis, confidence.

Quality checks: Criteria are explicit and recommendation is actionable.

Tiny example: Choose local SQLite cache before remote vector DB for a small offline corpus.

## Evaluation Suite

When to use: The user wants to test quality or regressions.

Required sections: Cases, expected behavior, success criteria, anti-criteria, scoring method, failure triage.

Optional sections: Golden examples, model-graded rubric, coverage matrix.

Quality checks: Includes shallow and deep cases, plus anti-overengineering checks.

Tiny example: Eval cases for tiny replies, Codex prompts, product plans, and blocking-context detection.
