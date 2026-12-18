# FLEx Parser Setup

English | [Français](README.fr.md)

A step-by-step process for setting up the automatic parser in SIL FieldWorks Language Explorer (FLEx), together with an AI agent.

You know the language and make every linguistic decision. The agent knows the technical side of the parser: it reads your grammar and texts, explains each step, prepares the changes, tests them on a copy of your project and keeps a record.

> [!NOTE]
> These help texts were generated with AI and may contain errors. You are free to use this material as it is. This project is not actively maintained; updates, if any, will be sporadic.

## Is this for you?

You need all of these before you start:

- a FLEx project for your language, on Windows;
- **a grammar description** that the agent can read, published or not;
- **a corpus with analysis**: texts glossed morpheme by morpheme, preferably already in FLEx;
- a (paid) AI subscription. So far, the process has been tested only with Claude Code.

Without a grammar description or an analysed corpus, this process is not the right starting point. The agent checks both first and tells you what is missing: see the [entry check](docs/entry-check.md).

You do not need to know how to program, and you do not need experience with AI agents.

## Documentation

| Page | Content |
|---|---|
| [What the parser does](docs/what-the-parser-does.md) | How it works, how to read the results, limits |
| [A worked example](docs/worked-example.md) | From description to tested grammar |
| [The thirteen steps](docs/setup-steps.md) | Content of each step and decisions for the linguist |
| [Working with the agent](docs/working-with-the-agent.md) | Division of work, example of an exchange |
| [Terminology](docs/terminology.md) | From linguistic concepts to FLEx and HermitCrab |

## What you get

1. **A fixed order.** Thirteen steps, from letters and sounds to whole texts, each with a check that shows when it is finished.
2. **One question at a time,** with the evidence from your own sources and a recommendation.
3. **A parser grammar that is tested** on words from your texts, including words that were kept apart for testing.
4. **A record of every decision:** what was decided, why, by whom, and how it was checked.
5. **Help with ambiguous words.** A parser looks at one word at a time. The [context layer](docs/context-layer.md) also looks at the neighbouring words and proposes the most likely analysis.

Your FLEx project stays safe: work happens on a test copy, and nothing is written without your approval. See [Safety](docs/safety.md).

## Start

1. Install the tools once: [Getting started](docs/getting-started.md), from zero.
2. Open this folder in Claude Code and type:

   ```text
   Read AGENTS.md. I want to set up the FLEx parser for my language. Help me start.
   ```

3. Answer in the language you prefer. The agent begins with the entry check.

Your own files go into the folder `my-project/`. Git ignores that folder, so your language data is never uploaded with this repository.

## What we know and do not know

This process comes from work on **one** language. It is meant for any language, but that has not been shown yet.

- Tested: the first steps on a test copy with a small set of words, and the context layer on 16 analysed texts.
- Not tested: languages with, for example, many prefixes, vowel harmony or reduplication; and a colleague doing the whole process alone.

Every claim on this page has a line in the [verification matrix](docs/verification-matrix.md), with what was and was not checked.

## How it relates to other tools

- **[FLExTools MCP](https://pypi.org/project/flextools-mcp/)** connects the agent to FLEx. This process needs it and follows its parsing workflow. What is added here: coaching for a linguist, an entry check, templates for decisions and evidence, and the context layer.
- **[FieldWorks parser conformance suite](https://github.com/sillsdev/fieldworks-parser-conformance)** tests whether parser engines give the same answers. It does not help you describe a language.

## Contents

| Folder | What it is |
|---|---|
| [docs/](docs/) | Explanation in English and French, installation, entry check, safety, context layer, links, verification |
| [templates/](templates/) | Empty forms that the agent copies to `my-project/` |
| [.agents/skills/](.agents/skills/) | The instructions for the agent: a linguist and a HermitCrab guide |
| [tools/context_layer/](tools/context_layer/) | The context layer |
| [example/](example/) | An invented language to try the context layer |

## Use and maintenance

This project is not actively maintained. It is provided as is, under the [MIT licence](LICENSE). The help texts were generated with AI and may contain errors, so check anything important against your own sources and the FLEx documentation.

Improvements may be made from time to time, but reports and proposals may go unanswered: see [CONTRIBUTING](CONTRIBUTING.md). Any changes are listed in the [CHANGELOG](CHANGELOG.md).

## Licence

[MIT](LICENSE). This covers the instructions and software here, not your language data, and not the grammars and texts you use as sources.
