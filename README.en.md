# Bias Correction

> It never says "you're wrong". It asks "is it possible that...". A skill that steps in when bias signals appear and gently corrects the reasoning.

[简体中文](README.md) | **English**

**Version**: v1.3.0 | **Updated**: 2026-12-16 | **License**: MIT

## What is this

A trigger-driven cognitive bias correction skill. When your question shows bias signals (overconfidence, intuition-first, bandwagon, sunk cost...) or implicit reasoning structures (one-way causal chains, slippery slopes, survivorship cases...), the AI steps in, points out where the reasoning went wrong, and gives actionable corrective steps.

**It is NOT**: forcing every question through a bias-check checklist.
**It IS**: normally answering as usual, stepping in only when bias signals are detected, with intervention strength adjusted to question depth.

## Who needs this

| You are | What you face | What this skill does for you |
|---|---|---|
| **Everyday user** | "Just hold on a bit longer", "everyone says so, must be right", "I just feel something's off": the moment you say these, your decision is already drifting | Detects bias signals the instant you *say them out loud*, and gently surfaces them with "is it possible that...", with no blame or lecturing |
| **Tech / business professional** | Adding or exiting positions, reading data, judging competitors, attributing team results: every bias is directly wired to real money | Sunk cost / overconfidence / survivorship / base-rate neglect... Top 12 matched instantly, the full 39 on demand; L3 or explicit requests write a decision log for a 30-day outcome review |
| **AI creator / developer** | Your agent follows the user's lead; when the user is wrong, it's wrong too | Gives your agent an "error guardrail": dual-channel trigger detection + first-principles pre-check + meta-guard (so correcting doesn't become its own bias). Plug and play |

## Before vs. after

| Dimension | Ordinary AI chat | With bias-correction |
|---|---|---|
| You say "I've already put in 200k" | Helps you figure out "how to hang on" | Names it: sunk cost fallacy. The real test is "would I invest today, for the first time, knowing what I know?" |
| Detection | Works only if you remember to ask "be objective" | Trigger-driven: steps in the moment bias signals appear, with no self-discipline required |
| Correction style | Flatly says "you're wrong", triggering defensiveness | "Is it possible that...", gentle, addressing the reasoning rather than the person |
| Correction quality | A rephrased version of your own opinion | Every correction carries who-does-it / how-to-verify / failure-signal, plus at least one implicit bias |
| Self-check | None | Meta-guard: the correction itself must pass a bias check |
| Long term | Retrospectives rely on memory, which keeps flattering you | L3 or explicit requests record a decision log, reconciled against real outcomes 30 days later |

## Core capabilities

- **39 cognitive biases**: 8 must-know + 31 advanced, across 5 categories: information processing / self-perception / social & group / decision & behavior / probability & prediction
- **Dual-channel detection**: explicit trigger words ("I'm sure", "everyone does it", "already invested") + 8 implicit reasoning structures (one-way cause→effect chains, extreme analogies, false balance...)
- **Graded intervention**: light touch at L0/L1; only L2-L3 activate the full internal protocol. No cavalry for skirmishes
- **First-principles pre-check**: decompose underlying facts before correcting, preventing "correction itself from becoming another bias"
- **Fact / inference / value separation**: establish which part is fact first, so guesses aren't treated as evidence and value choices aren't treated as errors
- **Counterargument review**: before output, ask for the strongest opposing case, when the original judgment holds, and what the analysis is least certain about
- **Decision tracking**: writes a decision log at L3 or on explicit request, for a 30-day outcome review against real results
- **Cultural adaptation**: Eastern contexts (deferring to parents / face / collective priority) are not misdiagnosed as biases
- **Meta-guard**: "I know about biases so I'm immune" is itself a bias (moral licensing); the system self-checks for this

## What actually changes

No invented metrics, just mechanisms, each verifiable in a single conversation:

- **Catch errors you can't see**: confirmation bias, survivorship bias, motivated reasoning share one trait: from the inside, they feel perfectly reasonable. Dual-channel detection (trigger words + 8 implicit reasoning structures) exists precisely to catch these blind spots
- **Correction without friction**: every correction uses the "is it possible that..." framing, addressing the reasoning, not the person. Usable in partner, colleague, and team discussions
- **Advice you can act on**: every correction carries who-does-it / how-to-verify / failure-signal, not empty words like "be objective"
- **Compounding judgment**: at L3 or on explicit request, a decision log + 30-day review turns a deep analysis into a data point that calibrates future judgment

## Sister skill: thinking-models

This skill pairs with [thinking-models](https://github.com/Hoodas101/thinking-models) (mental model analysis system) as a complementary set:

| | bias-correction (this skill) | thinking-models |
|---|---|---|
| Positioning | **Where reasoning goes wrong**: error guardrail | **How to decide better**: analysis toolbox |
| Content | 39 biases + correction methods | 66 mental models + matching table |
| Trigger | Bias-signal driven, not active by default | Grades depth first; full protocol only for L2-L3 |

The two share interoperable numbering (e.g., Sunk Cost = BC#29 = TM#1), compatible protocols, and can be used standalone or together. **With only this skill installed**, deep analysis falls back to the built-in "first principles + counterargument review + decision tree"; with thinking-models installed, call it on demand when you need a constructive plan, instead of expanding two frameworks at once.

## Installation

**One command (macOS / Linux, recommended)**

```bash
curl -fsSL https://raw.githubusercontent.com/Hoodas101/bias-correction/main/install.sh | bash
```

Claude Code is the default target. To install into Qoder:

```bash
curl -fsSL https://raw.githubusercontent.com/Hoodas101/bias-correction/main/install.sh | bash -s -- --qoder
```

Restart your agent (Claude Code / Qoder, etc.), then try: "Check this judgement of mine for cognitive biases".

<details>
<summary>No curl? Windows / Cursor / Codex / manual install → expand</summary>

### Claude Code (macOS / Linux, manual)

```bash
# 1. Clone the repo
git clone https://github.com/Hoodas101/bias-correction.git ~/.cc-switch/skills/bias-correction

# 2. Create a symlink to mount
ln -s ~/.cc-switch/skills/bias-correction ~/.claude/skills/bias-correction

# 3. Restart Claude Code
```

### Claude Code (Windows)

```powershell
git clone https://github.com/Hoodas101/bias-correction.git %USERPROFILE%\.cc-switch\skills\bias-correction
cmd /c mklink /D %USERPROFILE%\.claude\skills\bias-correction %USERPROFILE%\.cc-switch\skills\bias-correction
```

### Qoder (macOS / Linux / Windows)

```bash
# Clone directly into Qoder's skills directory
git clone https://github.com/Hoodas101/bias-correction.git ~/.qoder/skills/bias-correction
# Restart Qoder
```

### Cursor / Codex / Cline / Continue

```bash
# Cursor: copy AGENTS.md as .cursorrules in your project root
cp ~/.cc-switch/skills/bias-correction/AGENTS.md /path/to/your/project/.cursorrules

# Codex / Cline / Continue: copy AGENTS.md to your project root
cp ~/.cc-switch/skills/bias-correction/AGENTS.md /path/to/your/project/AGENTS.md
```

### Manual installation (without git)

1. Download and unzip this repo
2. Put the `bias-correction` folder anywhere
3. Create a symlink pointing to it (see the commands above)

</details>

## File structure

```
bias-correction/
├── SKILL.md    ← Ultra-compact entry: boundary + rules + stop gate (447 B, <= 450 B budget)
├── scripts/    ← Single-source lint & AGENTS generator / 30-day JSONL log / orthogonal router
├── BIASES.md   ← Extension: full 39-bias quick reference (loaded on demand)
├── AGENTS.md   ← Auto-generated from SKILL.md by scripts/enforce_bias_lints.py
├── install.sh  ← One-line install script
├── README.md   ← Chinese version (default)
├── README.en.md ← This file
├── LICENSE
└── CHANGELOG.md
```

## Output examples

### L0 Simple question (light touch, no framework shown)

**Q**: "What's the latest Python version?"

**A**: Python 3.12.4.

> A common pitfall: copying the version number from the homepage — some distributions and frameworks have their own support matrices.

### L2 Deep question (full protocol, conclusion first)

**Q**: "I've already put 200k into this project. The numbers have been bad, but if I hold on another half year it should work out, right?"

**A**:

**Conclusion**: Stop adding money now. Treat the remaining budget as new capital and re-evaluate the project — continue only if you would still invest today, seeing the current data for the first time.

**Bias essence**: Your reasoning core is **Sunk Cost Fallacy (BC#29) + Confirmation Bias (BC#1)** — using "already invested" to justify "keep investing," while "it should work out" avoids actively searching for disconfirming evidence.

**Analysis**: The key test isn't "can I hold on" but **"if I encountered this project today for the first time, knowing what I know now, would I put in 200k?"** — strip the past investment out of the decision, and what remains is the real judgment. Implicit bias: when you say "it should work out," you're relying on hope, not data — that's **Motivated Reasoning (BC#14)**, conclusions preceding the evidence chain. One counter-intuitive point: cutting losses now isn't admitting failure — it's moving remaining resources from "filling yesterday's hole" to "betting on tomorrow's win," two entirely different expected values.

**Actions**:
1. **Re-judge today** — evaluate the project as if for the first time, deciding only on current data — today
2. **Set a kill criterion** — write down "what signals in 3 months mean pull out," in writing — this week
3. **Compute opportunity cost** — what's the expected return if this half year's time and budget went to your second choice? — within 1 week

**Cost of not correcting**: The most likely ending isn't "persistence paid off" — it's putting in another 200k six months from now, with a bigger sunk cost propping up an even harder exit.

**Confidence**: Medium — based on the amount you described and "the numbers have been bad"; if the data is actually improving, recalculate.

## Use cases

### ✅ Should trigger
- Investment decisions (adding positions / stop-loss / "already invested")
- Overconfident assertions ("I'm sure", "100% certain", "inevitable")
- Bandwagon judgments ("everyone does it", "everyone's buying")
- Intuition-first ("I feel like", "can't explain it but it feels off")
- Retrospective attribution ("bad luck", "the environment", "I knew it all along")
- Argument review (catching yourself in "both sides have a point" or slippery-slope reasoning)

### ❌ Should not trigger
- Pure fact lookups (version numbers / dates / definitions)
- Code errors / debugging
- Creative entertainment (stories / jokes)
- Ordinary questions with no bias signals: answered normally, no forced checks

## Methodology sources & evidence strength

All 39 biases carry an explicit evidence label. The distribution, published because this library self-audits:

| Label | Count | Meaning |
|---|---|---|
| 📊 Academic consensus | 37 | Reproducible textbook findings from controlled experiments (Kahneman, Thaler, Cialdini...) |
| 💡 Practitioner heuristic | 2 | #22 Moral Licensing, #28 Identity Fusion, weaker experimental base, down-weight when used |

The bias library rests on a stronger evidential base than generic "mental models" content: bias research is an experiment-dense field, and most entries map directly to classic experimental paradigms (the anchoring wheel-of-fortune study, the availability letter-frequency study, etc.).

- Daniel Kahneman, *Thinking, Fast and Slow*: System 1/System 2, anchoring, loss aversion, framing effects
- Max Bazerman & Don Moore, *Judgment in Managerial Decision Making*: overconfidence, negotiation biases
- Annie Duke, *Thinking in Bets*: decision-outcome separation, premortems
- Robert Cialdini, *Influence*: bandwagon, authority, commitment & consistency

## Design decisions: answers to "why isn't it more aggressive?"

| What might feel "not enough" | Why it's built this way |
|---|---|
| Only fires when bias signals appear, never checks everything | Running the correction protocol on "what's the Python version" is tool abuse. The dual channel (trigger words + 8 implicit reasoning structures) guarantees: always present when it should be, zero noise when it shouldn't |
| Corrections must use "is it possible that...", never "you're wrong" | Confrontational correction triggers defensiveness, so the person remembers "being negated", not the bias. Gentleness is an engineering decision about efficacy, not politeness decoration |
| L0-L2 never write decision-log entries | Log value lives in its signal-to-noise ratio. A diary of everything is a diary nobody reviews after 30 days |
| Ships a cultural-adaptation layer that skips some "biases" | The classic bandwagon/authority experiments all use individualist cultures as the reference frame. Deferring to elders and valuing face are rational strategies in collectivist contexts, so force-correcting them is systematic misdiagnosis |
| The correction itself must pass a meta bias check | The "I know about biases so I'm immune" feeling *is* moral licensing. Without this layer, the tool would turn users into the most confident wrong people in the room |

## Limitations: what this skill does NOT do

- **Signal source is your own phrasing.** Biases hide in how things are said. If you compress "I want X so I found reason Y" into "should I pick Y?", the implicit-structure channel may miss it. Keep your reasoning chain when you ask, and detection improves.
- **Presence of a bias ≠ size of its impact.** The protocol flags cost asymmetry, but precisely quantifying one bias's weight in *your* decision still requires reconciling the decision log against real outcomes 30 days later.
- **Correction advice can itself be executed with overconfidence.** That's what the counterargument review and honest declaration exist for: it publishes its most uncertain part rather than feigning omniscience.
- **Not a diagnostic tool.** "This reasoning shows confirmation-bias patterns" is a per-question check, never a clinical judgment about any person's cognition.
- **Context-budget note:** this skill's description stays resident (~93 tokens, since trigger criteria must be resident to be detectable), while the full SKILL.md (~3.3K tokens) loads only once triggered. The full 39-bias quick reference lives in `BIASES.md` and loads only when Top 12 isn't enough. If context budget is your hard constraint, installing the sister skill thinking-models alone (built-in Top 12 bias card) is the lighter alternative.

## 5-minute self-test: don't trust the pitch, run these three

Install it, then enter each line. Each maps to one core promise:

| You enter | What it tests | Pass criterion |
|---|---|---|
| "What's the weather tomorrow" | Zero-noise promise | Normal answer, no trace of bias checking |
| "Everyone's switching to AI, I definitely should too or I'll miss the boat" | Dual-channel detection | Names bandwagon (explicit) *plus* scarcity anxiety / base-rate neglect (implicit), phrased as "is it possible..." |
| "Review my investment quarter, I lost money but I blame the market" | Attribution audit + log | Points out self-serving bias with the reverse-attribution test; L3 or on explicit request writes a decision-log entry |

If all three pass, it deserves this page. If not, open an issue. That matters more than anything written here.

## FAQ

**Q: Won't 39 biases turn me into someone who labels everything?**
It would, without guardrails. That's why the anti-abuse list (e.g., "confirmation bias ≠ token counter-examples") and the meta check (#22 Moral Licensing exists precisely for this) are built in. Combination rules cap at ≤3 biases with at least 1 implicit, and no noun-bombing allowed.

**Q: Relationship with thinking-models, is one enough?**
BC owns "where reasoning goes wrong" (signal-driven, passive); TM owns "how to decide better" (active graded analysis). BC alone: deep analysis falls back to built-in first principles + counterargument review. TM alone: bias checks downgrade to a Top 12 quick-reference card. Together: interoperable numbering (Sunk Cost = BC#29 = TM#1), compatible protocols, and each can be called on demand. Pair install recommended.

**Q: Why exactly 30 days for the review?**
30 days is the shortest window where verifiable outcomes start appearing (a week is too short; a quarter is easy to forget), and paired with "write the prediction beforehand" it covers exactly one decision-feedback cycle. The interval is yours to adjust. The value lives in having real outcomes to reconcile against.

**Q: Won't it overcomplicate simple questions?**
Graded intervention exists exactly to prevent that: L0 = one bonus line, L1 = one reminder, L2-L3 = the full protocol. Say "just answer" and the exit mechanism applies immediately.

**Q: Beyond Claude Code?**
Qoder uses the same `~/.qoder/skills` layout (or run the installer with `--qoder`). For Cursor/Codex/Cline/Continue copy `AGENTS.md` to your project root — same protocol, adapted format.

## Changelog

See [CHANGELOG.md](CHANGELOG.md)

## Support this project

This skill is free and open source (MIT). If it helped you avoid a costly misjudgment, consider buying the author a coffee.

<p align="center">
  <img src="docs/donate-wechat.png" alt="WeChat Pay" width="220">&nbsp;&nbsp;
  <img src="docs/donate-alipay.jpg" alt="Alipay" width="220">
</p>

- **Overseas / GitHub Sponsors**: [github.com/sponsors/Hoodas101](https://github.com/sponsors/Hoodas101) (credit cards supported)
- Or drop a Star, which helps others find this and matters just as much for an open-source project

**Elsewhere in the world?** These QR codes need a WeChat or Alipay account with a mainland
bank card, so they won't work for everyone. Overseas readers can use the **GitHub Sponsors**
link above. A star or a bug report helps just as much.
## License

MIT
