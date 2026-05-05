# Future Work

## Typed Intent IR Schema

Define a stable JSON schema for intent summaries, task types, depth, constraints, assumptions, missing context, success criteria, and workflow steps.

## CLI Demo

Provide a local CLI that accepts raw notes and emits the selected artifact. Keep it dependency-light and make it useful for examples and regression tests.

## Web UI

Build a small interface where users paste fragments, inspect selected depth, and compare possible artifacts.

## Browser Extension

Let users compile highlighted text from email, docs, GitHub issues, or chats into messages, tasks, prompts, or plans.

## VS Code/Codex Integration Helpers

Add helpers for turning selected code comments, TODOs, and bug notes into Codex-ready prompts.

## Local Memory Of User Task Patterns

Remember recurring user preferences, such as preferred tone, project conventions, and common artifact formats. Treat privacy and user control as first-class requirements.

## Eval Harness With Model-Based Grading

Add optional model-graded evaluation for intent classification, depth selection, artifact quality, and overengineering avoidance.

## Artifact-Specific Subskills

Split deep recipes into focused subskills for PRDs, Codex prompts, research plans, decision memos, and agent architectures.

## Workflow DAG Compiler

Convert complex work into explicit DAGs with dependencies, parallelizable steps, gates, and verification.

## Multi-Agent Executor

Use the compiled workflow to assign bounded subtasks to specialist agents with review and integration stages.

## Prompt Comparison Lab

Compare multiple compiled prompts or artifacts against the same user input and score usefulness.

## OpenTelemetry-Style Traces

Represent intent transformations as traces: raw input, inferred intent, selected depth, artifact recipe, assumptions, and final output.

## Export Targets

Export artifacts to PRD docs, Codex tasks, Linear issues, GitHub issues, and checklists.

## Personal Intent OS

Explore a personal layer for turning notes, chats, bookmarks, and half-formed plans into action-ready representations.

## Safety And Privacy

Make privacy boundaries clear. Avoid storing sensitive raw thoughts by default. For agentic workflows, require explicit human approval for external actions.
