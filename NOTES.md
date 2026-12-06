# Drafting notes

## Judge criteria (from the kit's RULES.txt, in order)
1. Roast aimed at overhyped AI agents, not something else.
2. Punch lands on first read — one sharp turn, no wind-up needing a second line.
3. Fresh angle — sidestep stock bits about hallucinating, apologising, stealing jobs.
4. Every word earns its place; no filler, no second sentence.
5. Playful about the hype, knowing not smug; never a named real person or company.

## Candidates (all single sentences, <=160 chars) and simulated pairwise judging
- A (WINNER, 135): "The overhyped AI agent is a cron job with a marketing budget: it retries the same mistake on schedule and takes credit for the sunrise."
- B (129): "My agent is so autonomous it delegated my task to another agent, which delegated it back, and now both of them are waiting on me."
- C (119): "My agent finished the task in seconds, then spent an hour explaining why the wrong answer was exactly what I asked for."
- D (131): "My agent turned a five-minute task into seven tool calls, three retries, and one triumphant Done for a result I had to redo myself."
- E (128): "Agents promised to do the work; instead they built a middle-management layer of software that schedules meetings about the work."

Simulated pairwise results: A beats B (turn lands instantly as a redefinition vs a loop to track), A beats C (C is adjacent to the stock confidently-wrong bit), A beats D (D is two beats, more setup), A beats E (E reads as two beats). B beats C (fresher), D beats C (tool-call bloat is fresher than confident-wrong). A is the pick.

## Prior-pattern research
Past one-liner winners in this workspace (job-2027 v2, roast-your-wifi) won on a sharp inversion pinned to one specific detail, single sentence, em-dash/colon hinge. The funniest-ai-agent-joke v1 was a multi-beat wind-up — exactly what this brief penalises — so the line here is one turn only.

## Editing passes
- v1: line assembled from SETUP + PUNCH fragments.
- v2 (this file): genuine restructure — FRAGMENTS list + build_entry()/check_entry() — output verified byte-identical to v1 (cmp clean).
