# 08 Skill Design

## Raw Input

"could we make a skill for turning meeting notes into tickets?"

## Inferred Direction

The user wants a concrete skill design, not a generic yes/no.

## Chosen Depth

Depth 4: workflow/spec.

## Output Artifact

Yes. This works as a skill because the repeated behavior is procedural: extract decisions, tasks, owners, deadlines, and ambiguity from messy notes.

Skill purpose:

Convert meeting notes into clean issue drafts with titles, descriptions, owners, acceptance criteria, dependencies, and open questions.

Triggers:

- "turn these notes into tickets"
- "extract action items"
- "make Linear issues from this"
- raw meeting notes with decisions and follow-ups

Core procedure:

1. Identify decisions, tasks, blockers, and unresolved questions.
2. Group related work into ticket-sized units.
3. Draft each ticket with title, context, acceptance criteria, and owner if known.
4. Preserve uncertainty instead of inventing missing owners or dates.
5. Flag duplicate or too-large tickets.

Bundled references:

- Ticket schema.
- Good and bad examples.
- Ambiguity-handling rules.
- Team-specific labels if available.

Validation:

- Eval cases with messy notes, clean notes, missing owners, and oversized tasks.
- Checks that the skill does not invent commitments.
- Tests for output shape if scripts are included.

## Why This Depth Was Chosen

Skill design needs enough structure to implement and evaluate, but not full code yet.

## What Would Be Overengineered

A full project-management integration before validating ticket extraction quality.
