# Design Rationale — The Daily Reflection Tree

## Why These Questions

The assignment asks for questions that make a tired employee **stop and think** — not click through. Every question in this tree went through a single test: *would I pause here, or would I coast?*

**Axis 1 — Locus:** The opening question ("one word for your day") is deliberately low-stakes — it lowers defences. What it actually does is pre-load a routing variable that the next question reflects back: *"You said 'Frustrating'..."* That interpolation creates a mirror effect. The employee sees their own framing returned to them, which primes them to examine it. The follow-up questions on Axis 1 are calibrated to Rotter's original insight: locus of control isn't binary — it's contextual. The same person can be internal about some events and external about others on the same day. So the branching distinguishes not just *internal vs. external* but *how clearly* the locus is expressed — strong internal, shared internal, hidden internal under a hard day. The final Axis 1 question ("one moment of choice") is the most important: it forces the employee to locate a specific instance of agency, not a general self-assessment. Self-assessments are inflated. Specific memories are honest.

**Axis 2 — Orientation:** The opening question ("your role in one interaction") is deliberately concrete. The employee has to pick a specific moment, not describe themselves in the abstract. The distinction between *helping them* vs. *making sure I got credit* vs. *doing what was asked* vs. *getting what I needed* maps onto Campbell et al.'s entitlement construct (a stable belief that one deserves outcomes independent of contribution) and Organ's OCB framework (discretionary effort, not required by the role). The follow-up question on whether extra was given closes the axis: it distinguishes between intention and behaviour, which is where entitlement hides — in the gap between feeling generous and actually being generous.

**Axis 3 — Radius:** Maslow's 1969 addendum to his own hierarchy is underappreciated. His argument was that the peak isn't self-actualization — it's the outward expansion of identity so that contributing to something larger feels continuous with self-interest, not contrary to it. The Axis 3 questions start by establishing *whose frame* the employee was actually in during their hardest moment (not: whose frame should they have been in). Then — critically — they probe whether that awareness translated into a *choice or decision*. Concern that stays in the head is not yet Axis 3 growth. The final meaning question lands the session: not *do you feel good* (evaluative) but *did you feel connected to something larger* (transcendent).

---

## How I Designed the Branching

**The primary trade-off:** depth vs. coverage. A fully branched tree — every option leading to a unique path — would be dramatically more personalised but exponentially harder to author without shallow nodes. I chose a hybrid: strong branching at the *first* decision in each axis (where the signal is clearest), with convergence before the *cross-axis follow-up question* (which all paths enter). This gives three distinct tone-paths per axis while keeping the total tree tractable.

**Routing on two dimensions:** Decision nodes use both *answer-matching* (what the employee just said) and *accumulated signals* (what kind of day has emerged). The summary nodes resolve based on signals, not just the final answer — because a person who gave "internal" answers throughout but then said today felt transactional gets a different read than someone who was external throughout but briefly glimpsed meaning.

**Reflection tone calibration:** I wrote every reflection node to avoid two failure modes: (1) *moralising* — "you should have been more present" — which shuts down honesty in future sessions; and (2) *empty validation* — "great work!" — which is the LLM pathology the assignment warns against. The model I used: *a wise colleague who just read your diary and has one observation*. Not a therapist. Not a scorecard.

---

## What I'd Improve With More Time

1. **Temporal memory.** The tree could compare today's signal tallies against a rolling average from previous sessions. "This is the third consecutive day you've leaned external on Axis 1" is a qualitatively different insight than a single-session reflection. This doesn't require LLMs — just a local JSON log.

2. **Richer interpolation.** The current system interpolates previous answers by node ID. With more time, I'd build a lightweight state-narrative engine that could construct a one-sentence story of the employee's day from their answers — still deterministic, just via template composition rather than LLM generation.

3. **A fourth axis.** The three axes are clean but don't cover *temporal orientation* — whether the employee is stuck in today's events vs. orienting toward tomorrow. That dimension maps onto research on resilience and forward-focus. It would sit after Axis 3 as a natural close.

4. **Mobile interface.** The CLI agent is functional for testing but a progressive web app — with one question per card, progress bar across axes, and saved session history — would be the natural product form.

---

## Sources

- Rotter, J. B. (1966). Generalized expectancies for internal versus external control of reinforcement. *Psychological Monographs*.
- Dweck, C. S. (2006). *Mindset: The New Psychology of Success.* Random House.
- Campbell, W. K., Bonacci, A. M., Shelton, J., Exline, J. J., & Bushman, B. J. (2004). Psychological entitlement: Interpersonal consequences and validation of a self-report measure. *Journal of Personality Assessment*.
- Organ, D. W. (1988). *Organizational Citizenship Behavior: The Good Soldier Syndrome.* Lexington Books.
- Maslow, A. H. (1969). Various meanings of transcendence. *Journal of Transpersonal Psychology*.
- Batson, C. D. (2011). *Altruism in Humans.* Oxford University Press.
