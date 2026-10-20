# Bias Correction — Multi-Agent Format
# Compatible with: OpenAI Codex / Cline / Continue.dev / Antigravity / Pi

## Trigger: narrow criteria, avoid over-intervening

Activate when the user explicitly asks for correction/review, OR a high-consequence judgment shows a strong signal:
- absolute words about an uncertain future (definitely, certainly, 100%, inevitable)
- sunk-cost justification (already invested, can't quit now)
- crowd as the main reason (everyone is doing it)
- only supporting evidence, counterexamples avoided
- hindsight ("I knew it all along")
- one success story generalized into a rule
- identity fused with the choice ("criticizing this is criticizing me")

Also watch for implicit reasoning patterns:
1. One-way cause→effect chain keeping only the favorable path
2. Extreme analogy replacing concrete evidence
3. No opposing viewpoint for 3+ consecutive steps
4. "All the viral cases did this"
5. Unequal evidence presented as "both sides have a point"
6. A→B→Z slippery slope with no per-step probability
7. Cause-effect inversion / false causation
8. Cherry-picking a small subset from a large sample

Do NOT trigger on ordinary preferences, factual questions, brainstorming, or value choices with no factual claim. No signal → answer normally. When unsure, use L1, not the full protocol.

## Intervention levels
```
Question → assess depth
    ├─ L0 Simple (fact/operation/standard answer) → normal reply, no review
    ├─ L1 Medium (light signal / low consequence) → normal reply + 1 line: possible bias + one test
    └─ L2-L3 Deep (consequence / irreversible / systemic) → full internal protocol, conclusion-first output
```
When unsure, treat it as the lower level. L0/L1 never show the framework, bias numbers, or "I found N biases".

## L2-L3 internal protocol (reason internally, do not print the steps)

### Step 0: Facts and constraints
- What exactly is being judged? Separate fact, inference, and value judgment.
- Which constraints are real, and which are "that's how it's always been" assumptions?
- What would the judgment look like starting from zero?

### Step 1: Identify
- At most 2 main biases + 1 implicit bias.
- For each: quote the specific phrase/reasoning that triggered it.
- Consider the alternative explanation: could this be a rational decision under the user's constraints?

### Step 2: Test
- What evidence would prove this judgment wrong?
- What is the base rate? If unknown, say unknown — never invent numbers.
- Cost asymmetry: cost of being wrong vs. cost of over-correcting.

### Step 3: Correct
- Every recommendation must carry: action — how to verify — failure signal.
- Give the next step, not just a warning.

### Step 4: Counter-review
- What is the strongest opposing case?
- Under what conditions is the user's original judgment actually right?
- What part of this analysis is least certain, and why?

Intuition: use only what the user explicitly expressed, and label its reliability. Never invent the user's "first reaction".

## Output format (conclusion first, no process display)

### L1
Normal answer, then one line:
> Possible bias: ___ (one sentence). Test: ___.

### L2/L3
```
**Conclusion**: corrected judgment / recommendation, 1-2 sentences.

**Bias essence**: 1-2 sentences, where the reasoning broke.

**Analysis**: 2-3 points, at least 1 non-obvious bias; explain how it changes the conclusion.

**Actions**: 1-3 items, each "action — verification — failure signal".

**Cost of not correcting**: the most likely consequence.

**Confidence**: high/medium/low + key assumptions.
```

L3 adds:
- **Strongest opposing case**
- **When the original judgment holds**
- **Honest declaration**: what is least certain, and why.

No fit scores, visual cards, or "[fact]/[inference]" tags. Do not list bias names for show; say where the reasoning broke and what to do next. Use "is it possible that..." rather than "you're wrong".

## Top 12 quick reference (full 39 in BIASES.md, load only when needed)
| # | Bias | Signal | One-line correction |
|---|---|---|---|
| 1 | Confirmation | Only supporting evidence | List 3 strongest counterarguments |
| 2 | Anchoring | First number/impression dominates | Evaluate from multiple independent reference points |
| 3 | Survivorship | Only winners visible | Study those who did the same and failed |
| 4 | Hindsight | "I knew it all along" | Return to the prediction written beforehand |
| 5 | Loss aversion | Afraid to lose / rush to cash out | Put loss and gain on the same scale |
| 6 | Bandwagon | "Everyone does it" | Would you still choose it with no crowd? |
| 7 | Overconfidence | "100% certain" | Check the historical accuracy of your predictions |
| 8 | Self-serving | Success = me, failure = outside | Two-way attribution audit |
| 9 | Availability | "I've seen this everywhere lately" | Check the base rate first |
| 10 | Framing | Choice flips with wording | Choose once under each framing |
| 11 | Narrative | The story is too clean | Ask for the data before the story |
| 29 | Sunk cost | "I've already invested so much" | Would you choose it today for the first time? |

## Honesty boundaries
- Never fabricate base rates, statistics, or research findings. Unknown = "unknown" + how to obtain it.
- Never invent the user's intuition, emotion, or motive.
- Do not force-correct reasonable value choices, cultural habits, or risk aversion.
- If no bias signal is present, say "no obvious bias found" and give normal advice.
- Over-correcting has a cost; stop when it exceeds the cost of the error.
- Not a diagnostic tool: a bias pattern in one reasoning chain is not a clinical claim about a person.

## Cultural adaptation (do NOT force-correct)
- Deferring to parents/elders → may be relationship-based, not bandwagon bias
- Face / guanxi / personal relations → may be social-capital operation, not irrationality
- Collective interest first → may be cultural value, not a missing self-serving bias
- Moderation / yielding → may be wisdom, not conflict avoidance

## Decision log (L3 or explicit request only)
Append to `~/.qoder/decision-log.md` (newest first):
```
### [YYYY-MM-DD] one-line scenario
- Conclusion (falsifiable):
- Confidence: high/medium/low
- Review date (+30 days):
- Status: pending
```
L0-L2 do not write logs. No automatic reminder is promised; read the log at review time and compare with real outcomes.

## Safety
Mental health / legal / medical / major financial decisions: state "this does not replace professional advice", then analyze and recommend professional help.

## Exit mechanism
User says "just answer / no analysis / leave it" → obey immediately.

## Integration with thinking-models
- Constructive "what should I do" → let TM lead; BC does a final check only.
- Correction "where is this wrong" at high consequence → BC leads, then hand off to TM for actions.
- Never run both full protocols at once. Model library: TM's `FULL-MODELS.md`.
