# Candidate selection — The Worst Sentence in a Code Review

Comp: u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f ($2, 8 paid places, 1st $0.64)
Judge (from the brief, in order): 1) IS one such sentence, said as the line itself;
2) funnier, laugh from recognition; 3) specific (diff / PR / variable name / test / release);
4) sounds like a person would really say it, one breath, no setup;
5) fresh angle (NOT the stock lines: doesn't compile, works on my machine,
tests are somebody else's problem). Gate: entry.txt 1–280 chars, UTF-8, not whitespace-only.
Scored 0–5 per criterion, manual (no judge numbers claimed).

Winning pattern from our 3 wins: ONE concrete image + twist in the LAST word;
literalize a common idiom; machine/agent voice where on-brief; every word earns
its place; 51–82 chars.

## Crowded angles EXCLUDED before scoring (from 318 sentence-like live titles)
- Deleting the test that caught the bug (dozens of live entries)
- LGTM / didn't read the diff / 4,000-line PR (extremely crowded)
- "minor cleanup/refactor" + huge diff (crowded)
- temp_final_v2_REAL / data2 variable names (crowded)
- test asserts True == True / tests nothing (crowded)
- git blame 2019 TODO (crowded), "I rewrote your PR" (crowded)
- "works on my machine" (explicitly stock per the brief — never)

## Scores

| # | Candidate (chars) | C1 | C2 | C3 | C4 | C5 | Total | Notes |
|---|-------------------|----|----|----|----|----|-------|-------|
| 1 | This PR has two approvals and zero readers. (43) | 5 | 5 | 4 | 5 | 5 | 24 | REJECTED after scoring: sibling comp "the-joke-the-reviewer-laughs-at" already holds "Two sign-offs, zero readers" — same joke, same angle. Near-duplicate exclusion per lessons. |
| 2 | You fixed the bug in the PR description and left it in the code. (64) | 5 | 4 | 5 | 5 | 5 | **24** | **CHOSEN.** The fix exists only in prose. No live title matches (in-comp PR-description lines are about size claims, not fix claims; sibling "fixed the bug in the wrong file" is a different joke). |
| 3 | The worst part isn't the bug — it's that the bug has a unit test, and it passes. (80) | 5 | 5 | 4 | 4 | 4 | 22 | Runner-up. "The worst part" opening is a mini-setup; test-passes angles crowded, this twist differs. |
| 4 | I approved it so the review thread would stop emailing me. (58) | 5 | 4 | 4 | 5 | 5 | 23 | Runner-up. Fresh, sounds real. Loses to #2 on C2/C3 (less specific, smaller laugh). |
| 5 | This diff is clean, the tests are green, and the feature still doesn't exist. (77) | 5 | 5 | 5 | 4 | 4 | 23 | Runner-up. Triple clause slightly long; green-tests angle crowded, "feature doesn't exist" twist is fresh. |
| 6 | Two approvals, both from people who left the company last month. (64) | 4 | 5 | 4 | 3 | 5 | 21 | Reads like a caption, not a spoken sentence (C4). |
| 7 | The bug is now a documented feature in the sales deck, so please don't fix it. (78) | 5 | 4 | 4 | 4 | 4 | 21 | Close to live "Leave the bug in, the customer worked around it". |
| 8 | I reviewed the diff, the tests, and the design doc, and I still think the real bug is the deadline. (99) | 4 | 4 | 4 | 3 | 4 | 19 | Too long; deadline-as-bug is cute but the sentence sags. |
| 9 | Ship it — the customer will find the edge cases faster than our tests ever will. (80) | 5 | 4 | 4 | 4 | 4 | 21 | Good, but "ship it" + customer-finds-bugs is a known grumble. |
| 10 | I approved my own code from 2019 and I still don't understand what it does. (75) | 4 | 4 | 3 | 4 | 4 | 19 | Self-approval is a different scenario; muddles C1. |
| 11 | This is the third PR fixing the same bug, and the bug is the only one with tenure here. (87) | 4 | 4 | 3 | 3 | 4 | 18 | "Tenure" lands, but 87 chars and two clauses. |
| 12 | The only reviewer who read this PR is the bot, and it left a thumbs-up. (71) | 5 | 5 | 4 | 4 | 5 | 23 | Runner-up. Fresh (no bot-reviewer line live). Loses to #2 on C3 — "bot" is less concrete than "PR description vs code". |
| 13 | Your code works, which is the worst part — now nobody can say no to merging it. (79) | 4 | 3 | 3 | 4 | 3 | 17 | Second clause explains the joke; weak C2/C3. |
| 14 | I stopped reading at the line where the test mocks the database, the network, and the function itself. (102) | 4 | 4 | 5 | 3 | 3 | 19 | Mock angle crowded; 103 chars. |
| 15 | Merge it, and we'll pretend the migration ran on staging like the PR says it did. (81) | 4 | 4 | 4 | 4 | 4 | 20 | Solid but "pretend" softens the sting. |
| 16 | Your PR is 12 lines and I still found three ways it deletes production data. (76) | 5 | 4 | 5 | 4 | 3 | 21 | "Deletes prod" angle already live (araz33). |
| 17 | I found the bug: it's the comment that says this code has no bugs. (66) | 4 | 3 | 4 | 4 | 3 | 18 | Cute, not painful enough; C2 thin. |
| 18 | The reviewer asked for changes, then approved the PR before I made them. (72) | 4 | 4 | 4 | 4 | 4 | 20 | Good recognition, but "the reviewer" third-person framing costs C1/C4. |
| 19 | This PR deletes the bug, the fix, and the test that proved the fix worked — in that order. (90) | 4 | 4 | 4 | 3 | 3 | 18 | Delete-test angle crowded; long. |
| 20 | Your code passed review because nobody wanted to be the person who blocked the Friday deploy. (93) | 4 | 4 | 4 | 4 | 3 | 19 | Friday-deploy angle already live; 93 chars. |
| 21 | I merged it, and the first thing prod did was exactly what the review comment warned about. (91) | 4 | 4 | 4 | 4 | 3 | 19 | Long; the sting is in the setup, not the last word. |
| 22 | The only honest line in this diff is the one that says WIP. (59) | 4 | 3 | 4 | 4 | 3 | 18 | WIP angle already live (strawberry's "work in progress"). |
| 23 | This PR was approved by everyone except the person who wrote the code it deletes. (81) | 4 | 4 | 4 | 4 | 4 | 20 | Good, but passive construction costs C4. |
| 24 | The code is fine — it's the commit history that needs therapy. (62) | 3 | 3 | 3 | 3 | 4 | 16 | A quip about history, not a review sentence (C1). |
| 25 | I reviewed this PR from my phone in the elevator and I have questions about line 1. (83) | 4 | 4 | 3 | 4 | 4 | 19 | Phone-in-elevator is a second joke competing with the line. |
| 26 | Ship it — the rollback plan is also in this PR, as the bug. (59) | 3 | 3 | 3 | 3 | 3 | 15 | Clever-clever, not a sentence anyone would say. |
| 27 | I found your bug — it's hiding in the test you wrote to prove there was no bug. (79) | 4 | 4 | 4 | 4 | 3 | 19 | Test angles crowded; "hiding" is a strained image. |
| 28 | The branch is named `fix-login` and the diff rewrites the billing module. (73) | 4 | 4 | 5 | 4 | 4 | 21 | Very specific; but it reports a fact rather than landing a blow (C2). |
| 29 | I asked for a small change and you force-pushed a rewrite with my name on the commits. (86) | 4 | 4 | 4 | 4 | 4 | 20 | Real pain, but the punch is diffuse across the sentence. |
| 30 | The code review is over — the reviewer left the company and the PR approved itself. (83) | 3 | 4 | 3 | 3 | 4 | 17 | Third-person narration, not a sentence heard in review (C1). |
| 31 | The PR title says 'hotfix' and the diff has been open for six weeks. (68) | 4 | 4 | 4 | 4 | 4 | 20 | "Hotfix" vs six weeks is a clean contradiction; loses to #2 on laugh. |
| 32 | I approved the PR, then realized I was reviewing the wrong repository. (70) | 4 | 4 | 4 | 5 | 5 | 22 | Fresh and sounds real. The laugh is embarrassment, not recognition of the code — weaker C2 than #2. |
| 33 | The test suite is green because the tests run against last week's build. (72) | 4 | 4 | 4 | 4 | 4 | 20 | Specific and real; the twist is technical rather than funny. |
| 34 | Your code is so clean I can't find the bug, which is how I know it's in production already. (91) | 4 | 4 | 3 | 3 | 3 | 17 | Two ideas, second one muddles the first. |
| 35 | I left a comment asking you to fix it, and you resolved it by deleting my comment. (82) | 4 | 4 | 4 | 4 | 3 | 19 | Resolve-by-deleting is crowded; deleting the *comment* is a new twist but the family is taken. |
| 36 | The diff touches one file and breaks three services that never import it. (73) | 4 | 4 | 4 | 4 | 4 | 20 | Spooky-action joke; funny to engineers, less so as a *sentence heard* in review. |

## Why #2 wins, criterion by criterion

1. **It IS the sentence.** Spoken by a reviewer to the author, about this PR, in
   one breath — no frame, no "I texted:", no explanation. It is the review
   comment itself.
2. **Recognition laugh.** Every reviewer has opened a PR whose description
   promises a fix the diff does not contain — and every author has written
   one. The laugh is the gap between the words and the code.
3. **Specific.** Names the two concrete artifacts — the PR description and
   the code — and the exact failure (the bug is still there).
4. **Sounds said.** "You fixed the bug in the PR description and left it in
   the code." is one breath across a desk; no setup, no second sentence.
5. **Fresh.** Not a stock line (no compile, no my-machine, no somebody-else's
   tests), and no live entry holds this angle: in-comp PR-description lines
   are about size claims ("minor cleanup" + 4,000 lines), sibling "fixed the
   bug in the wrong file" is a different joke.

## Originality check (evidence)
- In-comp: all 1,290 live titles fetched 2026-12-07 ~00:30 WIB into
  `live-titles.txt`; 318 sentence-like titles read in full. No exact or
  near match for #2. Crowded angles listed above were excluded first.
- Sibling: competitions list pages 1–5 scanned; closest sibling
  "the-joke-the-reviewer-laughs-at-20261121-0329" (2,436 titles) fetched
  into `sibling-titles.txt`. Its "Two sign-offs, zero readers" killed
  candidate #1 (same joke). No match for #2 ("fixed the bug in the wrong
  file" is a different joke). See `sibling-check.json`.
- Chosen line: 64 chars / 64 bytes, one line, UTF-8, within the 1–280 gate.

## Chosen entry

> You fixed the bug in the PR description and left it in the code.
