<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/banner-compact-dark.png">
  <source media="(max-width: 600px)" srcset="assets/banner-compact-light.png">
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png">
  <img alt="Spiral: make your repo learn from its mistakes. A spiral line passes through six steps: Signal, Pattern, Improve, Regression-test, Approve, Log." src="assets/banner-light.png">
</picture>

# Spiral: find the self-improvement loops worth building in your repo

**Spiral is a free, open-source agent skill for Claude Code, Codex and other coding agents. It is for teams whose app or AI workflow already collects corrections, outcomes or errors.** It analyzes your repository, finds the feedback your app already collects (user corrections, dismissals, failed runs, rejected changes) and ranks up to five self-improvement loops worth building. Each loop comes with a regression test, a separate judge and a human approval. If no loop is worth building, Spiral says so.

The analysis writes one file, `SPIRAL.md`. It doesn't touch your code unless you pick a loop to build.

```sh
npx skills add krautdawg/spiral-self-improvement-loops
```

Then type `/spiral` in your repo, or ask Codex to "run spiral on this repo". [Other ways to install](#install)

## What you get

This is shortened from a real run on a small demo project that sorts support mails with a language model:

> **Verdict:** Build L1, the only loop that passes: agents' queue corrections are stored, but no code in the repo reads them. Volume is unknown, so run the count queries first.
>
> **L1: Learn triage rules from queue corrections**
> - **Signal:** Each move of a ticket writes the old and new queue to `ticket_corrections` (`src/inbox.py:7-10`). The triage prompt never uses them (`src/triage.py:3-6`).
> - **Improve:** One short routing rule for the largest pair of confused queues.
> - **Regression-test:** Replay past tickets through the old and the new prompt. The newest 30% stay hidden from the agent that writes the rule.
> - **Approve:** The maintainer reviews the rule and the scores in a pull request.

On a static bakery page, the answer was:

> **No loop worth building yet.** It stores no evidence that any result was good or bad, so there is nothing to learn from.

Full reports: [loop found](examples/loop-found.md) · [no loop](examples/no-loop.md)

## How it works

A loop only counts when it completes all six steps:

| Step | Question |
|---|---|
| **S**ignal | What evidence says a result was good or bad, and where is it stored? |
| **P**attern | How are repeated cases grouped into one problem? |
| **I**mprove | What exactly changes: a rule, prompt, setting, parser, skill or code? |
| **R**egression-test | Which past cases must the change pass before it ships? |
| **A**pprove | Who says yes, and how is the change undone? |
| **L**og | Where are the decision and the later result recorded? |

- **It cites its evidence.** Every signal has a file and line. What it can't prove, it labels as a guess.
- **It checks the volume.** An empty table teaches nothing. Spiral gives you a read-only count query to run, and never looks for credentials.
- **The agent can't grade itself.** Whoever proposes a change never controls the test. Some past cases stay hidden.
- **It gets a second opinion.** A different agent attacks the ranking before you see it. It can come from another vendor's model, but Spiral asks before your code goes there. Otherwise it uses a fresh subagent.
- **It remembers.** The next run reads `SPIRAL.md`, checks which loops shipped and whether they worked, and ranks with that knowledge.

### Loops that feed loops

Level 1 improves the app. Level 2 improves the tests: every bad change that got through becomes a new test case. Level 3 improves the analysis itself through `SPIRAL.md`. Spiral only draws a chain when one loop's output really is another loop's input, because chains also pass errors along.

## Install

| Agent | Command | Run it with |
|---|---|---|
| Any agent that supports Agent Skills | `npx skills add krautdawg/spiral-self-improvement-loops` | `/spiral`, or ask for it by name |
| Claude Code, as a plugin | `/plugin install spiral --marketplace krautdawg/spiral-self-improvement-loops` | `/spiral:spiral` |
| Codex, as a plugin | `codex plugin marketplace add krautdawg/spiral-self-improvement-loops`<br>`codex plugin add spiral@spiral` | "Run spiral on this repo" |

On Claude Code before 2.1.275, use `/plugin marketplace add krautdawg/spiral-self-improvement-loops`, then `/plugin install spiral@spiral`.

You can also just ask: "Which part of this app could learn from its mistakes?"

## When to use something else

| You want to | Use |
|---|---|
| Find out which hooks, skills or MCP servers would help you in a repo | Anthropic's [claude-automation-recommender](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/claude-code-setup) |
| Check an eval pipeline you already have | [evals-skills](https://github.com/hamelsmu/evals-skills) |
| Have your coding agent remember your corrections | [claude-reflect](https://github.com/BayramAnnakov/claude-reflect) |
| Decide **where** in your product a learning loop belongs, or whether it does at all | Spiral |

## Tests

The skill has [two eval cases](plugins/spiral/evals): one repo with an unused signal, and one with nothing to learn from. On 23 December 2026 we ran each case three times with the skill and three times without it, in Claude Code 2.1.357, on version 0.1.2:

| | With Spiral | Without |
|---|---|---|
| Unused signal, average score | 100% | 60% |
| Nothing to learn from, average score | 100% | 50% |

We wrote both cases ourselves, so read this as a check that the skill does what it says, not as a benchmark. Run it yourself:

```sh
cd plugins/spiral && claude plugin eval . --scaffold --allow-tools Write Edit Bash Agent
```

## Limits

- It analyzes. It doesn't build a loop until you pick one, and it never merges.
- It reads code, not your production data, so it can't know a loop's real volume until you run its count query.
- A large repo takes time and tokens: about 10 minutes on a monorepo with several apps in our test.

Found a wrong ranking or a missed signal? [Open an issue](https://github.com/krautdawg/spiral-self-improvement-loops/issues) and tell us how you found Spiral.

## About

Made by [KI Katapult](https://ki-katapult.de) in Werder (Havel), Germany. MIT licence. Not affiliated with Anthropic, OpenAI or Every's writing tool of the same name.

[Impressum](https://ki-katapult.de/impressum) · [Privacy](https://ki-katapult.de/datenschutz)
