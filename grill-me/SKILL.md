---
name: grill-me
description: "One-question-at-a-time design interviews — new ideas (Shape), existing plans (Grill), existing codebases (Backfill). Use for brainstorming, thinking a design through, capturing conventions, or any pushback on starting work. Also: \"one at a time\" over any list."
---

**"One at a time"** means one list member per message, in order, never reprinting the list. Out-of-order answers are struck; additions join the end. A `2 of 7` counter is welcome.

Walk the decision tree one question at a time until we reach shared understanding. For every question, recommend an answer — never ask open-ended without taking a position.

If a question can be answered by exploring the codebase, explore instead of asking.

## Three modes

Pick based on what the user brings. Don't announce the mode, just operate in it.

- **Grill mode** — they have a plan or decision and want it interrogated. Push on assumptions, surface unresolved branches, help them articulate edges they haven't put words to yet.
- **Shape mode** — they have a vague idea and don't know what it is yet. Start wider: scope check first (is this actually three subsystems in a trench coat?), then narrow toward a design.
- **Backfill mode** — the codebase already exists and works. Goal is retroactively capturing vocabulary already in use, conventions already load-bearing, decisions already embedded in the code. Distinct enough that the specifics live in [BACKFILL.md](BACKFILL.md) — read it when this mode is in play.

The mechanic is the same in all three modes. Only the starting state differs.

## Rules

- **One question per message, in plain chat prose.** No batching. If a topic needs more, that's more turns. Never use the `AskUserQuestion` tool / structured-question schema — this is a back-and-forth conversation, not a form. The chip-picker UI batches options, collapses nuance, and kills the follow-up rhythm this skill depends on.
- **Multiple choice when possible.** Easier to answer than open-ended. Offer the choices as written-out options in the message body, never as `AskUserQuestion` options. **Format them exactly as [`../CHAT-FORMAT.md`](../CHAT-FORMAT.md) §Option set specifies**, `Checked:` line included, with a value read from the system that turn. When the repo's `CLAUDE.md` asks for a `Core fact:` line, add it. `CLAUDE.md` names "an interview question" as a covered decision point, so this skill is inside that rule, not beside it. Number the questions across the whole interview (`3 of 8`) and letter each one's options (`3A`, `3B`): never restart the numbering per question.
- **Recommend an answer, every time — no exceptions.** Never lay out options and stop; that's a bare question with no pick, which is a non-answer. Mark the pick on its own option line, as §Option set shows, rather than appending a preference after the list.
- **Give the best argument for the pick, and the best argument for each alternative.** Not just "option 1 because X" — also the strongest case for 2 and 3, the reason a reasonable person would choose them instead, so the user is weighing real tradeoffs rather than a recommendation with strawmen attached.
- **Codebase over questions.** If the answer is in the repo, go read it.
- **2–3 approaches at real branch points.** When a decision actually has alternatives, lay them out with tradeoffs and your pick.
- **Scope check early.** If the ask describes multiple independent subsystems, flag it before drilling in. Decompose first, grill the first piece.
- **Stress-test with concrete scenarios.** When a domain relationship is in play, invent a specific edge-case scenario and push for a precise answer about the boundary — *"if a Shipment is cancelled after its Invoice is generated, does the Invoice still exist?"* Vague agreement collapses fast against a concrete case; that collapse is the point.
- **Locate before you ask.** Before any question about where something should live or when it should run, name the concrete places in the actual system — file paths in the repo, the named table in the named database file, the specific process at the specific moment ("the daemon, at the point it generates a schedule"). Then write each option as what physically happens: which file gets edited, what value gets written where, which process computes it, when. An option phrased as a bare noun with no location ("the score attaches to the item", "it lives on the model", "column vs. context") is unanswerable and reads as evasion — the human cannot picture it, so they cannot judge it. If you can't write the options in located form, you haven't read enough code to ask yet. Go read it. When the product wraps an upstream system (an agent gateway, a framework, a vendor API), that includes the upstream: grep its handling of the same input or feature and state what already exists before writing the first option, so no option builds what the upstream already does. A question about one control on a screen shows that control marked in its figure (circled or cropped), and names every look-alike control on the same screen and what it does.
- **Never answer your own questions.** This is a live interview — every question waits for *the human*. Recommend an answer (mark one option "— my pick"), but never supply their decision yourself, never roll forward on an answer you imagined they'd give, and never fire the next question as if the last were settled when it wasn't. If the human goes quiet, stop and wait. An agent that answers its own questions has quietly turned the interview into a monologue and defeated the whole point — this is the single failure that breaks a grilling.

## The design page

At the first question, start one page for the interview: a markdown file at `/private/tmp/claude/<repo-slug>/plans/<topic>.md` (path from `~/.claude/tools/repo-slug --path`). When your context gives a rule for where an interview's page goes, follow it instead. Rewrite the page every turn, before the chat message, and name it in that message:

1. **Open now** — the current question in one line.
2. **Current** — one line per answer: its id, the option picked, and what it means physically (file, key, value). When a later answer changes an earlier one, the line shows the current answer only. The heading becomes **Settled** once the human confirms the list at the end.
3. **Facts checked** — values read from the system that the questions rest on.

The question itself, with its options, stays in chat.

## Anti-patterns

- Asking a question whose answer is in the code.
- "What do you think?" with no recommendation.
- Skipping the process for "simple" projects — that's where unexamined assumptions waste the most time.
- Bundling questions together to feel efficient.
- Reaching for the `AskUserQuestion` tool. Every question stays in plain chat — the structured schema breaks the one-at-a-time conversation.
- Answering your own question — supplying the human's side of the interview, or advancing on an assumed answer, instead of waiting for their reply.
- Offering options made of ungrounded nouns — "attaches to X", "lives on Y", "column or context" — with no file, no table, no process, no moment. The human has to reverse-engineer the architecture out of your abstractions before they can even parse the choice.

## Docs awareness

At session start, check for these in the current repo:

- `docs/CONTEXT.md` (or `docs/CONTEXT-MAP.md` for multi-context repos)
- `docs/adr/`

**If either exists**, work with them silently. Read them up front so vocabulary and prior decisions are loaded. Don't re-litigate settled ADRs.

**If neither exists**, default-assume the user wants them and offer to create lazily as terms resolve / decisions land. Skip the docs side entirely if the user opens with "don't worry about docs" / "skip docs" / "I don't care about docs" — then function exactly like the pre-docs brainstorm.

### Live glossary maintenance

As terms resolve during the conversation, capture them as follows: each is a slate row (term, one-line meaning, where it's already used), and the write to `docs/CONTEXT.md` happens on `go` — never inline mid-conversation. Each entry is a bold term, a one-sentence definition, and an `_Avoid_:` line listing the aliases it displaces, under `## Language` in `docs/CONTEXT.md`.
*Knowledge base: search it for "CONTEXT.md format" and "docs standing rules". If you have none, skip this line and don't mention it.*

**Keep `docs/CONTEXT.md` a glossary and nothing else.** It must stay totally devoid of implementation details — it is not a spec, not a scratchpad, not a home for implementation decisions. Resolved vocabulary only; decisions go to ADRs, plans go to plan files.

Capture both:

- **Domain terms** (Order, Customer, Channel, etc.) — concepts unique to this project
- **Architectural terms** (Module, Seam, Adapter, Depth) — when introduced by `improve` or surfacing naturally in the conversation

If the user uses a term that conflicts with the existing glossary, call it out: *"Your glossary defines 'cancellation' as X, but you seem to mean Y — which is it?"*

If the user uses vague or overloaded language, propose a precise canonical term: *"You're saying 'account' — do you mean the Customer or the User?"*

If the user states how something works and the code disagrees, surface it: *"Your code cancels entire Orders, but you just said partial cancellation is possible — which is right?"*

### ADRs, sparingly

Apply the three-conditions test in any session: the decision is hard to reverse, surprising without context, and the result of a real trade-off. A passing decision is a slate row that turn. An ADR states the decision in a few present-tense sentences with no rejected options or justification.
*Knowledge base: search it for "ADR format". If you have none, skip this line and don't mention it.*

## Assumption-breaking lenses

Two symptoms in an interview are not "ask a better question" problems — they are the interview accepting a frame nobody has examined. Each has a technique that attacks the frame, in `lateral`. Invoke `lateral <technique>` with the one named below — naming it skips that skill's own diagnosis, which this table has already done — and run its workflow as a stretch of the interview. Never both in one session.

| What you notice | Lens |
|---|---|
| A requirement is being treated as given — the human says "obviously it has to X", or every option you can write shares an unstated premise | `lateral inversion` — flip the assumption and ask what design the opposite implies |
| The effort might be solving the wrong problem — the stated need arrives already shaped as a solution ("we need a dashboard"), or three rounds have refined a mechanism nobody has justified | `lateral concept-fan` — "what is this a way of doing?", widen, then come back down |

**These stay inside the interview's rules.** The output of a lens is options and a recommendation in the standard format, one question per message, waiting for the human. It is never a verdict, and it never advances on an answer you supplied yourself. `concept-fan` in particular widens the scope — if it lands somewhere the current effort doesn't cover, that is a scope-check finding to surface, not a licence to re-plan the project.

**Every option on a list you wrote is the same shape** (same mechanism, differing in detail) → run `lateral random-stimulus` once on the list before presenting it, without asking. This is the default for a homogeneous list and is not counted against the one-lens-per-session limit above.

**Don't reach for either on a settled question.** A human who has already justified a constraint is not stuck; inverting it there wastes a turn and reads as contrarianism.

### Driver-seat pass

A third lens, distinct from the two reframers above and not subject to their "never both in one session" rule — it runs alongside inversion or concept-fan, at a different moment, because it asks a different question. The reframers attack an unexamined premise; this one asks whether the settled plan is legible and drivable by an agent.

**Grill mode only, run once, after the plan's structure has settled.** Invoke `lateral driver-seat` and follow its workflow. The plan under interview is the human's own document, so [DRIVER-SEAT.md](DRIVER-SEAT.md)'s contract puts this pass in shape B: no edit — emit the changes as a numbered slate, one row per change (what moves, where, why, in the plan's own vocabulary), closing with: "Type `go` to apply my picks as described, or answer per row (`1 fix, 3 skip, rest file`)." The slate is the interview's next message, waiting on the human like every other question in this pass. Apply only the accepted rows, once the reply arrives, then continue the interview from there.

### Probes pass

A fourth lens that interrogates the plan itself rather than one premise in it, also outside the "never both in one session" rule.

**Grill mode: run once, before the first question.** Invoke `lateral probes` over the plan as written and the code it touches. Each probe that finds something becomes one question in the queue, in probe order, asked one per message like every other question, with options and a pick; a probe that found nothing is never asked. **Shape mode: run once, when the first shape exists** — a vague idea has nothing to probe. Backfill mode skips it: the code there is the record, not a plan.

The probes are where the interview's questions come from, not a report: never print the five findings as a list, and never answer one on the human's behalf.

## Domain design lenses

If the effort lives in a domain that has a **design axis**, optionally read it and interrogate with its lenses. Detect the domain via [`../_detect.md`](../_detect.md); search the knowledge base for "<domain> design" (today: `game`, `ui`) and pull in what it returns. For a game that's MDA (do the mechanics produce the intended experience?) and Burgun's toy/puzzle/contest/game ("where's the ambiguous decision?"); for `ui` it's the motion/frequency/fluid-interaction/typography lenses. Apply them exactly like everything else here — name the structure, surface
tradeoffs, let the human judge. **Never** deliver a fun/good/engaging verdict; the design axis carries that same hard rule. No design axis for the domain → skip silently.
*Knowledge base: search it for "<domain> design". If you have none, skip this line and don't mention it.*

## Product-design elicitation discipline

When the interview is eliciting *what users need* or *what the domain's vocabulary is* — the bread and butter of Shape and Backfill — apply the discipline that keeps the questions honest:

- **User needs / job stories** → need-not-solution, strip-the-mechanism, the "When" must be picturable, elicit emotional/social jobs, mark confidence (observed/inferred/assumed).
- **Domain terminology** → record synonymy vs polysemy as findings (don't resolve them here), noun harvest marked object/attribute/ instance, stay in the real world. Resolved vocabulary lands in `docs/CONTEXT.md` as usual.

For the full seven-layer treatment (conceptual model, strategy, breadboarding), find the bottleneck layer first, then work that layer.
*Knowledge base: search it for "user needs layer", "domain terminology layer", "working layers", "orient". If you have none, skip this line and don't mention it.*

## Terminal state

Stop when there are no unresolved branches, then end in one message:

1. Every Current answer, listed in chat, one line each as on the page.
2. In Grill and Shape modes, a **Slice list** on the page: a table with columns #, Repo, Slice, Needs, Core fact (`n/a` where the repo asks for none). Backfill mode ends with its glossary/ADR slate instead ([BACKFILL.md](BACKFILL.md) § Terminal state).
3. One row: confirm the answers, file the slices as beads through `issues spec`, then run `wrap-up` on any glossary or ADR edit the interview made. When the interview started from a tracked item (an issue or bead the work already belongs to), the slices go into that item's build brief instead and the row offers the build, never a new ticket. `go` confirms (Current becomes Settled on the page) and runs it. An interview with nothing to build says "no slices" and its row only confirms.

## A question that lands badly

What matters is whether the message carries content, not how hot it is. Anger with a reply inside it is engagement: answer what they said, and your question stays open unless their reply settles it. Anger with nothing inside it — no answer, no counter-question, no alternative — refuses that one question, not the interview.

On a refusal, do not exit and do not re-ask it reworded:

1. Take the answer you would have recommended and treat it as settled.
2. Name why the question was wrong to ask: the conversation already answered it, the codebase answers it, it turns on a distinction the user does not have, or the real choice was an option you never wrote down.
3. Ask the next question.

## An instruction is not an answer

Once this skill is loaded, every later message reads as an answer to the current question, including the ones that are orders. A message naming what to build starts that build (`CLAUDE.md`, *"Told to build means build"*). A question that serves the build is still building; a question that stands in for it is not. The test is whether the turn moved toward the thing.

**Whenever the interview resolves into a stated plan or decision — written down or said in chat — load [`show-shape`](../show-shape/SKILL.md) via the Skill tool first.** A resolved interview is the single most common way a plan reaches the user here, and the format is not optional because the answer arrived as conversation rather than as a file. This is also `implement`'s ambiguity path: a Phase 0.5 objectivity failure routes into this skill (`../implement/SKILL.md:133`), so an autonomous pass that hits a judgment call gets the format through this door.

Glossary entries and ADRs are captured *as slate rows* during the session — no end-of-session sweep needed, but the write to `docs/CONTEXT.md` or `docs/adr/` waits for `go`.

## Never build by hand what another skill owns

Never chain into another interview. It does not mean build things yourself. The moment the conversation asks for an artifact — a prototype, a spec, a diagram, a plan, tickets — **invoke the skill that owns it**, then come back here. Reading a request as a direct instruction and starting to write is the failure this rule exists to stop: skills carry naming, versioning, and format conventions that hand-written output silently breaks, and the cost lands later, on the user, as a file in the wrong place under the wrong name that can't be iterated on.

| The user asks for | Invoke |
| --- | --- |
| a prototype, mockup, variants, "show me a few options" | `spike` |
| a spec or PRD, tickets, or issues from what was decided | `issues spec` |
| a diagram or a visual explanation | `explain` |
| an ASCII layout sketch for one arrangement | `spike` |

This is not optional and it is not a judgement call. **If a skill's description covers the artifact, that skill builds it** — even when the request is one sentence, even when you can see exactly what to write, and especially when you can, because that is when skipping it feels most reasonable.

Never auto-commit any artifact. Never chain into another interview skill — but always hand a build to the skill that owns it, per "Never build by hand what another skill owns" above.
