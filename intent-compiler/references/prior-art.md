# Prior Art

Intent Compiler is not claiming to invent prompting, agents, planning, or reflection. Its contribution is packaging "intent compilation" as a lightweight, reusable skill with explicit depth control, artifact recipes, anti-overengineering rules, examples, and evals.

## Prompt Engineering And Prompt Programming

Prompt engineering established that model behavior can be shaped through instructions, examples, constraints, and output formats. Intent Compiler uses those practices, but treats prompt generation as one output among many.

## Metaprompting

Metaprompting uses prompts to create, critique, or transform other prompts. Intent Compiler overlaps with this, but its routing layer may decide that the right artifact is not a prompt at all.

## Chain-of-Thought

[Chain-of-Thought prompting](https://arxiv.org/abs/2201.11903) showed that intermediate reasoning can improve complex reasoning performance. Intent Compiler does not require exposing chain-of-thought; it uses lightweight visible structure only when it helps.

## Plan-and-Solve

[Plan-and-Solve prompting](https://arxiv.org/abs/2305.04091) separates planning from execution. Intent Compiler borrows the idea that planning is sometimes the right intermediate representation, while also emphasizing when planning is unnecessary.

## ReAct

[ReAct](https://arxiv.org/abs/2210.03629) combines reasoning and acting through tool use. Intent Compiler is not a tool-use loop, but Codex-ready outputs can specify actions, tests, and completion checks.

## Tree Of Thoughts

[Tree of Thoughts](https://arxiv.org/abs/2305.10601) explores multiple reasoning paths. Intent Compiler is usually simpler: choose a useful depth and artifact without expanding every branch.

## Reflexion

[Reflexion](https://arxiv.org/abs/2303.11366) uses feedback and self-reflection to improve agent performance. Intent Compiler includes a light final check for shallow, overbuilt, or unclear outputs.

## Generative Agents

[Generative Agents](https://arxiv.org/abs/2304.03442) explored agents with memory, reflection, and planning. Intent Compiler may produce agent designs, but it is itself only a procedural skill.

## Early Prompt Research

[Prefix-tuning](https://arxiv.org/abs/2102.07350) and related work showed that small conditioning changes can steer models. Intent Compiler is a human-readable procedural version of steering, not a training method.

## DSPy

[DSPy](https://dspy.ai/) frames LM programs as optimizable modules. Intent Compiler is not an optimizer or programming framework; it is a skill for selecting and generating the next artifact.

## AutoGPT And Early Autonomous Agent Systems

[AutoGPT](https://github.com/significant-gravitas/autogpt) popularized autonomous multi-step agents. Intent Compiler is more modest: it can design agent workflows, but it defaults to lightweight human-usable artifacts.

## Agent Skills

[Agent Skills](https://agentskills.io/) and the [Agent Skills specification](https://agentskills.io/specification) package procedural knowledge in files. Intent Compiler uses that pattern to make ambiguous intent routing reusable.

## Positioning

What this project does not claim:

- It does not invent prompting.
- It does not invent planning.
- It does not invent agents.
- It does not invent reflection.

What it contributes:

- A named procedure for converting raw thought into the best next representation.
- Explicit abstraction-depth control.
- Recipes for common artifact types.
- Anti-overengineering rules.
- Examples and evals that test shallow and deep behavior.
