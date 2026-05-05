# Depth Ladder

Use the lowest depth that creates a useful artifact. Escalate only when ambiguity, scope, or execution complexity justifies it. Avoid giant prompt syndrome: a huge generalized prompt is often worse than a small concrete answer.

## Depth 0: Direct Answer

Definition: Answer the request directly with minimal structure.

When to use: The user asks for a fact, tiny phrase, one-line answer, or immediate decision.

When not to use: The input implies planning, implementation, tradeoffs, or reusable structure.

Input example: "ack with sounds good"

Output example: "Sounds good."

Failure modes: Overexplaining, adding frameworks, or exposing classification.

## Depth 1: Rewrite/Polish

Definition: Improve wording while preserving the user's intent.

When to use: The user wants tone, clarity, brevity, or a message draft.

When not to use: The text is actually a product idea, technical task, or research question.

Input example: "make this less vague: we'll try to get the dashboard stuff done soon"

Output example: "We are aiming to finish the dashboard updates this week. I will share a firmer timeline once the data-loading issue is resolved."

Failure modes: Adding new commitments, changing tone too much, or making a tiny reply ornate.

## Depth 2: Prompt Generation

Definition: Turn a request into a better prompt for another model or agent.

When to use: The user explicitly asks for a prompt, or the best next step is a reusable instruction.

When not to use: The user needs the work done now, a decision, or an implementation plan.

Input example: "turn this into a prompt: evaluate whether our API docs are enough for new integrators"

Output example: A prompt with documentation-evaluation criteria, evidence requirements, and output format.

Failure modes: Writing a vague metaprompt, adding too many knobs, or making a prompt when a direct answer would work.

## Depth 3: Structured Plan

Definition: Organize the task into goals, steps, assumptions, risks, and checks.

When to use: The user is exploring a product idea, debugging approach, research path, or decision.

When not to use: The work requires exact file-level implementation instructions or a system architecture.

Input example: "tests flaky around auth maybe race condition"

Output example: A debugging plan with hypotheses, instrumentation, reproduction steps, and pass/fail criteria.

Failure modes: Producing generic project-management filler or skipping verification criteria.

## Depth 4: Workflow/Spec

Definition: Produce an execution-ready specification, PRD, Codex prompt, or workflow.

When to use: The output needs enough detail for implementation by a person or coding agent.

When not to use: The user only needs a brainstorm or early framing.

Input example: "make this Codex ready: add resumable CSV import to the existing admin app"

Output example: A Codex-ready prompt with goals, repo expectations, files, implementation steps, tests, and acceptance criteria.

Failure modes: Omitting edge cases, writing only user stories, or making unverifiable acceptance criteria.

## Depth 5: Agent Or System Architecture

Definition: Decompose a system into components, responsibilities, data flow, interfaces, agents, and evaluation loops.

When to use: The request involves multiple actors, automation loops, tools, memory, scheduling, or delegation.

When not to use: A workflow or checklist is enough.

Input example: "i want an agent that watches production errors and drafts incident updates"

Output example: An agent design with signal watcher, incident grouper, impact estimator, update drafter, review queue, timeline tracker, and safety gates.

Failure modes: Inventing unnecessary agents, hiding human approval points, or skipping failure handling.

## Depth 6: Execute, Evaluate, Revise, Package

Definition: Do the work, validate it, revise it, and package the result.

When to use: The user expects implementation or a complete deliverable in the current workspace.

When not to use: The user only asked for a plan, idea, or prompt.

Input example: "create the skill repo from this plan"

Output example: Files, tests, validation output, package artifact, and completion summary.

Failure modes: Stopping after advice, treating tests as proof without checking requirements, or packaging incomplete work.
