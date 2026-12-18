# Working with the agent

English | [Français](fr/travailler-avec-l-agent.md)

The agent is operated by typing in a window, in ordinary language. You can write in English, French or another language you prefer. This page describes the division of work and shows what an exchange can look like.

## Division of work

| The agent | The linguist |
|---|---|
| Searches the grammar and the corpus, and cites page and line | Judges whether the evidence is relevant and correctly understood |
| Formulates alternatives and their consequences | Chooses, modifies or rejects |
| Translates a decision into FLEx settings | Approves each set of changes before it is carried out |
| Runs tests and reports differences | Evaluates the linguistic significance |
| Keeps the record | Corrects and completes it |

For most minority languages, the agent has no reliable knowledge of its own. Your grammar and texts are the only evidence. Analogies with related or better-known languages may suggest a question, but do not count as support.

## Required at the start

- the grammar description as a file (PDF or Word);
- a test copy of the FLEx project: see [Getting started](getting-started.md), section 6;
- an overview of which texts have been glossed morpheme by morpheme;
- clarity about rights and consent, since the agent sends what it reads to the provider of the AI model: see "Your data and privacy" in [Getting started](getting-started.md).

## The first session

The opening message is:

```text
Read AGENTS.md. I want to set up the FLEx parser for my language. Help me start.
```

The agent first establishes whether the grammar description and the corpus provide a sufficient basis. The outcome is *ready*, *ready for part of the language* or *not ready*, with reasons.

## An exchange during the work

A constructed example:

> **Agent:** The grammar (p. 41) describes *-ki* as a plural suffix on nouns. In the corpus it occurs on nouns, and once on an adjective: *seviki*, Text 2, line 8. I see two analyses: (a) *sevi* is converted to a noun here; (b) *-ki* also attaches to adjectives. With one attestation I cannot decide between them. What is the function of *seviki* in this sentence?
>
> **Linguist:** It is the subject, 'the big ones'. Adjectives can be used as nouns without marking. See also the section on ellipsis, p. 63.
>
> **Agent:** That supports (a). My proposal: *-ki* remains restricted to nouns, and conversion is recorded as a separate point. I will record your decision with the reference to p. 63. Nothing has been changed in FLEx yet.

References, alternatives and the limits of the evidence are stated, and no change precedes the decision.

## Useful requests

| Purpose | Possible wording |
|---|---|
| Verify a source | "Quote the passage, with the page number." |
| See the distribution | "List all attestations in the corpus, with their context." |
| Test an analysis | "Which attested forms would contradict this?" |
| Compare solutions | "Compare both analyses: coverage, exceptions, consequences elsewhere." |
| Postpone a decision | "Record this as an open question for a speaker." |
| Check before a change | "List exactly what will change, and in which project. Do not carry it out yet." |
| Interrupt | `Esc`, followed by "What has been changed so far?" |

## Closing and resuming

The agent does not retain earlier conversations. Continuity lies in the project folder, where the steps, decisions and open questions are recorded.

- To close: "Update the track and the handoff."
- To resume: "Read AGENTS.md and continue where we stopped."

**See also:** [Terminology](terminology.md) and [Getting started](getting-started.md)
