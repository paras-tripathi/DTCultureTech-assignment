# The Daily Reflection Tree
**DeepThought Fellowship Assignment — Part A + Part B**

A deterministic end-of-day reflection tool. No LLM at runtime. All intelligence is encoded in the tree structure.

---

## Repository Structure

```
/tree/
  reflection-tree.json     ← Part A: the full tree (58 nodes)
  tree-diagram.md          ← Part A: Mermaid flowchart of all branches

/agent/
  agent.py                 ← Part B: Python CLI agent (no dependencies beyond stdlib)

/transcripts/
  persona-1-transcript.md  ← Victim / Entitled / Self-Centric path
  persona-2-transcript.md  ← Victor / Contributing / Altrocentric path

write-up.md                ← Design rationale (2 pages)
README.md                  ← This file
```

---

## How to Run the Agent (Part B)

**Requirements:** Python 3.8+. No external dependencies.

```bash
cd agent
python3 agent.py
```

The agent reads `../tree/reflection-tree.json` at startup. It walks the tree, renders each node, waits for input at question nodes, and auto-advances through decision/bridge/reflection nodes.

---

## How to Read the Tree (Part A)

The tree is a JSON array of **node objects**. Each node has:

| Field | Purpose |
|-------|---------|
| `id` | Unique node identifier |
| `parentId` | Parent in the tree hierarchy (null for root/orphan nodes reachable by target) |
| `type` | Node type — governs rendering and interaction |
| `text` | What the employee sees. `{NODE_ID.answer}` is replaced at runtime. |
| `options` | Question: array of visible choices. Decision: array of routing rules. |
| `target` | Explicit jump target (overrides child-lookup) |
| `signal` | State tally — `axis1:internal`, `axis2:contribution`, etc. |

### Node Types

| Type | Behaviour |
|------|-----------|
| `start` | Opens session, auto-advances |
| `question` | Displays options, waits for employee selection |
| `decision` | Invisible routing based on last answer or accumulated signals |
| `reflection` | Shows a reframe, employee reads and continues |
| `bridge` | Transitions between axes, auto-advances |
| `summary` | End-of-session synthesis with interpolated path results |
| `end` | Closes session |

### Decision Routing Rules

Decision nodes route using pipe-separated rules in their `options` array:

```
"answer=Productive|Surprising:A1_Q_AGENCY_HIGH"
```
Reads: if the previous answer was "Productive" or "Surprising", go to `A1_Q_AGENCY_HIGH`.

### Signal Accumulation

As the employee moves through the tree, nodes with a `signal` field tally into session state:

```
axis1:internal  →  state.axis1.internal += 1
axis2:entitlement → state.axis2.entitlement += 1
```

At the summary, the dominant pole per axis is resolved by whichever tally is higher.

---

## Tree Statistics

| Metric | Count | Requirement |
|--------|-------|-------------|
| Total nodes | 58 | 25+ |
| Question nodes | 15 | 8+ |
| Decision nodes | 15 | 4+ |
| Reflection nodes | 19 | 4+ |
| Bridge nodes | 4 | 2+ |
| Summary nodes | 3 | 1+ |
| Axes covered | 3 | All 3 |
| Options per question | 4–5 | 3–5 |

---

## Tracing a Path

To trace a conversation without running code:

1. Start at node `id: "START"`
2. Follow `target` if present; otherwise find nodes whose `parentId` matches current node
3. At `decision` nodes, evaluate `options` rules against `state.answers` and `state.signals`
4. Record `signal` on each node that has one
5. At `summary` nodes, resolve `{axis*.dominant}` by checking accumulated signal tallies

Both transcripts in `/transcripts/` show complete paths with routing decisions annotated.
