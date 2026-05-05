# Philosophy

Intent Compiler starts from a practical observation: raw thought is source material. A user rarely begins with a clean task specification. They begin with fragments, pressure, hesitation, shorthand, and unstated context.

The useful agent response is not always "a better prompt." Prompts are intermediate representations, not the final goal. The best next representation may be a direct answer, a message, a checklist, a PRD, a debugging plan, a Codex task, a workflow, or an agent graph.

## Best Next Representation

The core principle is to choose the best next representation for the user's current state. The agent should ask:

- What is the user really trying to move forward?
- What artifact would reduce ambiguity or effort most?
- What level of abstraction is enough?
- Where would more structure become drag?

The central design problem is not recursion. It is stopping at the right abstraction level. A system that always escalates to a framework has failed the user just as much as a system that only polishes words.

## Cognitive Routing Layer

Intent Compiler is a cognitive routing layer. It routes ambiguous input through:

1. Intent extraction.
2. Task classification.
3. Depth selection.
4. Artifact selection.
5. Generation.
6. Light evaluation.

The goal is to make the agent feel less like a chatbot and more like a thought-to-action compiler. It should preserve the user's momentum while making the next step clearer, sharper, and easier to execute.

## Practical Stance

This is not a claim that prompts, plans, or agents are new. The point is packaging a small repeatable operating procedure for a common human-machine interaction problem: people often know the direction before they know the format.

The skill should stay lightweight. It should help the model choose the right output, not bury every request in meta-reasoning.
