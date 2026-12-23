# Spiral

Spiral reads the repository you are in, finds the feedback it already collects (corrections, dismissals, failed runs, rejected changes) and ranks the self-improvement loops worth building. Every loop comes with a regression test, a separate judge and a human approval. If no loop is worth building, it says so.

Install in Claude Code: `/plugin install spiral --marketplace krautdawg/spiral-self-improvement-loops`

Run `/spiral:spiral` in Claude Code, or ask Codex to "run spiral on this repo". It needs no account or setup, writes one file, `SPIRAL.md`, and doesn't touch your code unless you pick a loop to build.

Install for other hosts and an example report: https://github.com/krautdawg/spiral-self-improvement-loops
