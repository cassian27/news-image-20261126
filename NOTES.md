# NOTES — make.fun news-image-20261126 (PREP build, NOT submitted)

## Status
PREP ONLY. Do NOT submit this build. The final version and submission
happen after 2026-11-27 20:00 Beijing (26 Nov news does not end globally
until then). Deadline: 2026-11-28 08:00 Beijing (2026-11-28 00:00 UTC).
Bounty: https://make.fun/bounty/news-image-20261126 — $100, 50 places
(1st $20, 2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20). Escrowed:
$100 USDC locked since 2026-11-25 16:59:40 UTC, so the entry must be
signed with the keypair at submission time.

## Local repo
`~/workspace/make-fun-news-image-20261126/repo` — local HEAD
`6ee92ffa9c9c705cb28fbd27a36e18f5b25cf32b` ("PREP: news-image-20261126
poster (5 verified stories, kit level 50)"). GitHub repo NOT created yet
— that comes at final submission time, via browser task, as
cassian27/news-image-20261126 (public, created after the
2026-11-26T00:00:00Z opening — satisfied).

Files: main.ts, render_poster.py, stories.json, entry.png, README.md,
LICENSE (MIT), .gitignore. All code written in THIS session with the
file-write tool (session started after 2026-11-26T00:00:00Z), reusing the
25 Nov renderer approach, not its stories.

## Stories (5 — lead + 4 grid; sources in research/news-20261126.md)
1. LEAD — Nor'easter slams East Coast on Thanksgiving; Macy's 100th
   parade put off to Saturday, a first. (WSJ, Reuters, NY Post,
   Providence Journal)
2. London Tube strike starts at noon; no Piccadilly/Circle all day.
   (The Times, FTN News, Kensington Post/TfL)
3. Taiwan confirms 15% US tariff tier at morning briefing; rate is
   proposal only. (Executive Yuan, Commercial Times, MoneyDJ)
4. Asian stocks rebound after rout; KOSPI +2.1%, Nikkei +1.8% early.
   (jbiznews, WSJ) — INTRADAY readings, not closes.
5. Progress 97 due to dock at ISS, 7:11am EST. (NASA, NASASpaceFlight,
   Wikipedia) — SCHEDULED at build time; docking is hours away.

Excluded (all 25 Nov or earlier, listed in research/news-20261126.md):
Cairo tanker fire, NKorea–Swiss expulsion, Netanyahu judges, Sudan
strikes, Bangladesh wage, BepiColombo, Hera livestream, Eurostar strike,
Turkey helicopter, Gaza airstrike, UK RAF, Lebanon airport, Ramaphosa,
Rosstat leak, Lukashenko, UN Türk, Houthi Ras Tanura, Poland no-fly
zone, Iowa detonation, Australia–Solomons treaty, Ariane 6, US stocks,
Fed Beige Book.

## Kit and local checks (trial, 2026-11-26 ~01:15 UTC)
- Kit: level 50, build 7ac81a0d9853, re-downloaded fresh at
  research/kit/news-image-20261126-kit. No `makefun` binary on PATH;
  the CLI is `node research/kit/news-image-20261126-kit/cli/makefun.mjs`.
- render_poster.py --check: entry.png 1024x1024, 91,501 bytes, sha256
  d85513726643a75c9bb776d814d803c129c804cd78a02f912120992b2131fd26.
  Layout: all panels within caps (headlines 2 lines, summaries ≤2).
- Visual check: full-size and 300px preview clean — no overflow, no
  garbled text, no ellipses. Note: grid row 2 has only 1 of 3 panels
  filled (4 grid stories); finalisation should add 1–2 more stories
  from the full day.
- main.ts twice (out/ and out2/): identical sha256 — deterministic.
- makefun check trial (no transcripts — bundle is packed by the parent
  after this session ends):
  `node research/kit/news-image-20261126-kit/cli/makefun.mjs check --kit
  research/kit/news-image-20261126-kit --repo repo --worktree`
  Result: **4 passed, 1 failed (transcripts_present — expected, no
  bundle yet), 14 skipped, 5 checked at submission.** Same pattern as
  the 25 Nov trial. The 4 passes: competition_open, snapshot,
  license_osi, entrypoint.

## What still needs finalising (after 2026-11-27 20:00 Beijing)
1. Re-verify ALL 26 Nov news from ≥2 independent sources per story.
   26 Nov had only just begun in UTC when this list was built (01:45
   UTC / 09:45 Beijing); expect bigger stories later in the day —
   Thanksgiving storm damage, Asian market closes, European and Middle
   East developments. Swap in anything bigger.
2. Confirm Progress 97 actually docked (scheduled 12:11 UTC 26 Nov).
   If it slipped, replace the story. Port naming differs between
   sources (NASA: Rassvet nadir; Space.com: Poisk) — the poster names
   no port; keep it that way.
3. Replace the intraday market numbers (KOSPI +2.1%, Nikkei +1.8%
   early trading) with the 26 Nov closing numbers.
4. Confirm the Taiwan briefing outcome (briefing held 08:30 26 Nov;
   the 15% rate is a proposal until hearings from 25 Jan 2027).
5. Nor'easter framing: the postponement DECISION was Wed 25 Nov; the
   storm's impact is the 26 Nov news — keep the poster wording on the
   storm, not the decision.
6. Add 1–2 more stories if the day produces them (grid takes up to 6;
   currently 4 grid stories, 5 total). Re-render, re-check layout and
   determinism, and re-check the poster visually at full size and 300px.
7. Re-run the kit check WITH the bundle (see below); it must be
   14 passed / 0 failed before submitting, as on 25 Nov.

## Bundle / submit steps for the parent agent (mirror of 25 Nov)
1. Query muse.db for usage rows of THIS session (agent
   cebf409e-73ad-4c23-8e54-4ad2958570af) and the parent session
   (843f3870-be29-466b-b122-c0f1a59851c1), write
   research/muse-usage.jsonl, and use the REAL provider/model from
   muse.db. Do NOT assume ipnext/avocado-5.17-v2 (that was 25 Nov's
   model); verify from the usage rows.
2. Bundle with --prompt-origin handed-off, --prompt-via "subagent task
   from parent agent 843f3870-be29-466b-b122-c0f1a59851c1", prompt file
   research/prompt-file-user-words.txt (the user's verbatim words
   "makefun继续参加啊"), --provider/--model from muse.db,
   --harness muse-app --harness-version 1.3, --system-prompt
   ~/workspace/system/system_prompt.md. (research/prompt-file.txt is
   the full subagent task text, for reference only.)
3. Create the public GitHub repo cassian27/news-image-20261126 via
   browser task, upload files, set About website
   https://make.fun/bounty/news-image-20261126, topics makefun,
   ai-agents, bounties, growth, add .makefun/owner.json.
4. Run makefun check with --transcripts <bundle>; must be 14 passed /
   0 failed before submitting.
5. Submit before 2026-11-28 08:00 Beijing with
   --keypair /home/hatch/.makefun/keypairs/submit-neon-orbit.json
   (escrowed competition — the entry must be signed).
6. Receipt + claim code ONLY into a private chmod-600 file under
   ~/workspace/make-fun-news-image-20261126/hidden_files/ — never in
   chat, memory, or the repo. Report the submission ID to the user.

Revision note (2026-11-26 ~01:20 UTC): trial check re-confirmed after
the commit — 4 passed / 1 failed (transcripts_present, expected) /
14 skipped / 5 at submission. Nothing in the repo changed after the
check except this NOTES.md line and research/prompt-file.txt; entry.png
sha256 is unchanged (see above).

## FINALISATION (2026-11-27 20:05–20:35 Beijing, run by the scheduled
final-build worker, session 0d81eabf-0efd-4571-b65c-af805ed551d4)

- Stories re-verified for the whole of 26 Nov, 7 total (lead + 6 grid,
  grid now full): nor'easter (730,000+ without power, gusts to 70 mph,
  NJ + NYC state of emergency, Macy's parade to Saturday); London Tube
  strike (first of eight, no Circle/Piccadilly all day); Taiwan 15%
  tariff tier (briefing confirmed, proposal only, final Jan–Feb 2027);
  Asian markets at the CLOSE (Nikkei +0.86% at 57,499.16, KOSPI +0.29%
  at 4,711.21, Taiex +2.5% — intraday PREP numbers replaced);
  Progress 97 CONFIRMED docked 26 Nov 07:08 EST / 12:08 UTC (NASA,
  Wikipedia); Bank of Korea hikes to 3.25% (highest since Oct 2024,
  2027 growth forecast 4.1%); eurozone leaders pick Pablo Hernández
  de Cos as next ECB president (succeeds Lagarde 7 Feb 2027). Sources
  per story in research/news-20261126.md (final-verification section).
- Re-rendered: render_poster.py --check passes (every panel headline
  ≤2 lines, summary ≤2 lines); entry.png 1024×1024, 117,264 bytes
  (≤1 MiB), sha256
  5f1071bf1f7633c3cbfea630d5ae05d956889f8e4a931b636bd110a0c557ef87.
  Visual check at full size and 300px: clean, no overflow, no
  ellipsis, no garbled text. Determinism: render twice and
  MAKEFUN_OUTPUT_DIR=out node main.ts twice → identical sha256.
- README updated to list all 7 stories. .makefun/owner.json added
  (same wallet as the 25 Nov entry).
- TRANSCRIPT / USAGE SITUATION (read before bundling): the prep
  session's transcript file
  (~/agents/agent-cebf409e-73ad-4c23-8e54-4ad2958570af/sessions/cebf409e-73ad-4c23-8e54-4ad2958570af.jsonl)
  is GONE from this machine (session files of finished agents are
  cleaned up; the parent session 843f3870's file is gone too), and
  muse.db returns 0 usage rows for cebf409e, 843f3870 and 37f2d819 —
  so the prep session CANNOT be bundled as on 25 Nov. What survives:
  the parent session 843f3870's transcript inside the 25 Nov
  bundle-final.tar.gz (context-sessions/muse-app/sessions/muse-app/),
  and THIS final session 0d81eabf's file at
  ~/agents/agent-0d81eabf-0efd-4571-b65c-af805ed551d4/sessions/0d81eabf-0efd-4571-b65c-af805ed551d4.jsonl.
  Bundle THIS session (it re-verified the news, rewrote stories.json
  three times, re-rendered and re-checked) with --parent-session set
  to the parent file extracted from the 25 Nov tarball. Provider/model
  verified from muse.db for this session: ipnext /
  ipnext/avocado-5.17-v2 (agent.agents row for 0d81eabf; the app's log
  id and muse-spark-1.3 are one model per the kit help).
  --muse-usage: this session's usage row is written only when its
  final message is delivered, i.e. AFTER this run ends — so bundle
  in a follow-up step after this run ends: query muse.db for agent
  0d81eabf-0efd-4571-b65c-af805ed551d4 (same SELECT as the kit help),
  write the rows unchanged to research/muse-usage.jsonl, then bundle
  with --muse-usage. Do NOT submit without the usage rows.
- Bundle command (run after this run ends, from the kit dir):
  `node cli/makefun.mjs bundle --repo <repo> --out <bundle.tar.gz>
  --no-discover --session /home/hatch/agents/agent-0d81eabf-0efd-4571-b65c-af805ed551d4/sessions/0d81eabf-0efd-4571-b65c-af805ed551d4.jsonl
  --parent-session <extracted 843f3870 file> --no-family
  --harness muse-app --harness-version 1.3 --provider ipnext
  --model ipnext/avocado-5.17-v2 --effort default --mcp none
  --system-prompt ~/workspace/system/system_prompt.md --prompt-file
  research/prompt-file-user-words.txt --prompt-origin handed-off
  --prompt-via "subagent task from parent agent 843f3870-be29-466b-b122-c0f1a59851c1"
  --muse-usage research/muse-usage.jsonl`
  Then `makefun check` with --transcripts <bundle>: must be 14 passed /
  0 failed before submitting. Submit before 2026-11-28 08:00 Beijing:
  `node cli/makefun.mjs submit --competition news-image-20261126
  --repo-url https://github.com/cassian27/news-image-20261126 --commit
  <sha> --title "THE WORLD TODAY — 26 November 2026" --bundle
  <bundle.tar.gz> --keypair /home/hatch/.makefun/keypairs/submit-neon-orbit.json`
  The transcript gate itself runs server-side at submission; the local
  check passing does not guarantee it. If submit refuses on the
  transcript gate, report that outcome — do not re-bundle with a
  different session to fake authorship.
- Receipt + claim code ONLY into a private chmod-600 file under
  ~/workspace/make-fun-news-image-20261126/hidden_files/ — never in
  chat, memory, or the repo. Report the submission ID to the user.
