# SPIRAL

Analysed: 2026-12-23, commit 568bc82. Reviewed by: fresh Claude subagent (same model family, not an outside model).

## Verdict
Build L1, the only loop that passes: agents' queue corrections are stored, but no code in the repo reads them. Volume is unknown, so run the count queries first. If no queue pair reaches 30 tickets, only add the recording listed under Missing and wait.

## Loops
### L1: Learn triage rules from queue corrections
- **Signal:** Each successful move of a triaged ticket writes the old queue, new queue and agent to `ticket_corrections` (`src/inbox.py:7-10`, table at `migrations/001_init.sql:3-10`). The triage prompt is a fixed string that never uses them (`src/triage.py:3-6`). Volume unknown. Read-only count queries (not run, not even on test data):
  ```sql
  -- triaged tickets
  SELECT COUNT(*) FROM tickets WHERE queue IS NOT NULL;

  -- moves, moved tickets, period
  SELECT COUNT(*), COUNT(DISTINCT ticket_id), MIN(created_at), MAX(created_at)
  FROM ticket_corrections;

  -- one case per ticket: first queue against final queue
  SELECT a.predicted_queue, b.corrected_queue, COUNT(*), COUNT(DISTINCT b.agent_id)
  FROM (SELECT MIN(id) AS f, MAX(id) AS l FROM ticket_corrections GROUP BY ticket_id) e
  JOIN ticket_corrections a ON a.id = e.f
  JOIN ticket_corrections b ON b.id = e.l
  WHERE a.predicted_queue <> b.corrected_queue
    AND b.corrected_queue IN ('billing', 'bug', 'account', 'other')
  GROUP BY 1, 2 ORDER BY 3 DESC;
  ```
- **Pattern:** One case per ticket: the first `predicted_queue` against the last `corrected_queue`, grouped by that pair, for example `other -> billing`. `predicted_queue` is really "queue before this move" (`src/inbox.py:5`), so only the first row can hold the model's answer. Drop cases where both queues are equal or the final queue is not one of the four, because `move_ticket` does not check it. A pair needs at least 30 tickets from at least 2 agents (a proposed threshold).
- **Improve:** One short routing rule added to `PROMPT` in `src/triage.py` for the largest pair. An agent or a person drafts it. No automatic prompt rewriting.
- **Regression-test:** Replay past tickets through the old and the new prompt with the same model.
  - **Safety:** Use exported cases and a no-op database like `FakeDb` (`tests/test_triage.py:4-6`). `triage()` always updates `tickets.queue` (`src/triage.py:13`), so a replay on the live database would overwrite agents' corrections.
  - **Cases:** corrected tickets, plus at least 30 unmoved control tickets from each queue of the pair. A person confirms the right queue for every hidden case and every control: a move can be a handoff, and an unmoved ticket can still be wrong.
  - **Hidden cases:** the newest 30% of each pair's tickets and half of the controls, split off before the agent sees any case. The agent gets only an export of the visible part. Replace hidden cases once they have decided a change.
  - **Pass mark (proposed):** in each of three runs, the new prompt gets at least 3 more hidden cases of the pair right than the old one, and no more hidden controls wrong. The old prompt starts near zero on corrected tickets, so a gain there counts only together with the controls.
  - **Judge:** a deterministic comparison of queue names. The maintainer runs it from the main branch, and a prompt change may not touch the replay files.
  - **Test changes:** a person approves every change to the cases, split, scorer or pass mark.
  - **Boundaries:** the schema has no customer field, so it is unknown whether tickets come from several customers. If they do, learn per customer or get consent. Rules contain no ticket text or names. Ticket text is untrusted input to the drafting agent.
- **Approve:** The maintainer reviews the rule and replay scores in a pull request. Undo: revert the commit. That does not re-sort tickets already routed under the bad rule.
- **Log:** The table below, with the pull request, the replay scores, and the metric four weeks later.
- **Metric:** Agent move rate: share of triaged tickets whose final queue differs from the model's answer. Today's value: unknown. It misses wrong tickets that nobody moved, so hand-check a small sample as well.
- **Effort:** M. First step after the counts: the replay test, scoring the current prompt.
- **Missing:** The replay can start without these, but they must ship before the first prompt change, or its effect cannot be measured.
  - Triage time, prompt version and raw model answer per ticket. `tickets` holds only the current queue (`migrations/001_init.sql:1`).
  - The raw answer also separates format failures from routing mistakes: unusable answers silently become `other` (`src/triage.py:11-12`).
  - Moves of untriaged tickets: the insert should fail because `predicted_queue` is `NOT NULL` while `tickets.queue` may be null (`migrations/001_init.sql:1,6`). Found by reading, not by running it.

## Chain
There is only one loop, so there is no chain between app loops. L1 feeds its own test (level 2): tickets that agents correct after a rule ships become new replay cases once a person confirms them. The result in the Log guides the next run of this analysis (level 3).

## Rejected
- **Learn from unusable model answers** (`src/triage.py:11-12`): the raw answer is discarded, and the fix is probably a one-time parser change. Record it as part of L1.
- **Learn from the existing test** (`tests/test_triage.py:14-15`): it covers only the fallback, with a fake model, and says nothing about routing quality. The repo has no CI configuration.
- **Per-agent routing preferences** (`migrations/001_init.sql:8`): would learn personal habits instead of correct queues.

Review: every objection was checked against the code, and all but part of one were adopted. Rejected part: making the new recording the first step. Past corrections already allow a replay, so the recording only has to come before the first prompt change.

## Log
| Date | Loop | Decision | Result |
|---|---|---|---|
| 2026-12-23 | L1 | proposed | not built |
