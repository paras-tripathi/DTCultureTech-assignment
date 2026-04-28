#!/usr/bin/env python3
"""
The Daily Reflection Tree — Deterministic Agent
DeepThought Fellowship Assignment

No LLM calls at runtime. All intelligence is encoded in the tree structure.
Loads tree from ../tree/reflection-tree.json and walks it deterministically.
"""

import json
import os
import sys
import re
import time
from pathlib import Path


# ─── ANSI colour helpers ─────────────────────────────────────────────────────
RESET  = "\033[0m"
BOLD   = "\033[1m"
DIM    = "\033[2m"
CYAN   = "\033[36m"
GREEN  = "\033[32m"
YELLOW = "\033[33m"
MAGENTA= "\033[35m"
BLUE   = "\033[34m"
WHITE  = "\033[97m"


def c(colour, text):
    return f"{colour}{text}{RESET}"


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def slow_print(text, delay=0.018):
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)
    print()


def divider(char="─", width=60):
    print(c(DIM, char * width))


# ─── Tree loader ─────────────────────────────────────────────────────────────

def load_tree(path: Path) -> dict:
    with open(path) as f:
        data = json.load(f)
    nodes = {node["id"]: node for node in data["nodes"]}
    return nodes, data["meta"]


# ─── State management ─────────────────────────────────────────────────────────

class SessionState:
    def __init__(self):
        self.answers: dict[str, str] = {}          # node_id → chosen option text
        self.signals: dict[str, dict] = {           # axis → {pole → count}
            "axis1": {"internal": 0, "external": 0},
            "axis2": {"contribution": 0, "entitlement": 0},
            "axis3": {"altrocentric": 0, "selfcentric": 0},
        }

    def record_answer(self, node_id: str, answer: str):
        self.answers[node_id] = answer

    def record_signal(self, signal: str | None):
        if not signal:
            return
        axis, pole = signal.split(":")
        if axis in self.signals and pole in self.signals[axis]:
            self.signals[axis][pole] += 1

    def dominant(self, axis: str) -> str:
        counts = self.signals[axis]
        if not any(counts.values()):
            return list(counts.keys())[0]
        return max(counts, key=counts.get)

    def interpolate(self, text: str) -> str:
        """Replace {NODE_ID.answer} and {axis*.dominant}, {axis*.summary} placeholders."""
        # {NODE_ID.answer}
        pattern = re.compile(r"\{(\w+)\.answer\}")
        def replace_answer(m):
            node_id = m.group(1)
            return self.answers.get(node_id, "[your earlier answer]")
        text = pattern.sub(replace_answer, text)

        # {axis1.dominant} etc.
        axis_dom = re.compile(r"\{(axis\d)\.dominant\}")
        def replace_dominant(m):
            axis = m.group(1)
            return self.dominant(axis)
        text = axis_dom.sub(replace_dominant, text)

        return text

    def apply_summary_templates(self, node: dict) -> str:
        """For summary nodes, fill {axis*.summary} using the embedded templates."""
        text = node["text"]
        templates = node.get("summary_templates", {})
        for axis_key, poles in templates.items():
            dominant_pole = self.dominant(axis_key)
            summary_text = poles.get(dominant_pole, "")
            text = text.replace(f"{{{axis_key}.summary}}", summary_text)
        return self.interpolate(text)


# ─── Routing logic ────────────────────────────────────────────────────────────

def resolve_decision(node: dict, state: SessionState, parent_answer: str) -> str:
    """
    Parse routing rules from options column of a decision node.
    Rules format: "answer=A|B:TARGET_NODE_ID" separated by ";"
    Also supports signal-based routing: "axis1.dominant=internal:TARGET"
    """
    rules = node["options"]
    for rule in rules:
        condition, target = rule.split(":")
        cond_type, cond_value = condition.split("=")

        if cond_type == "answer":
            accepted = [v.strip() for v in cond_value.split("|")]
            if parent_answer in accepted:
                return target

        elif "." in cond_type:
            # axis1.dominant=internal
            axis, attr = cond_type.split(".")
            if attr == "dominant":
                if state.dominant(axis) == cond_value:
                    return target

    # Fallback: first target
    _, fallback = rules[0].split(":")
    return fallback


# ─── Node renderers ──────────────────────────────────────────────────────────

def render_start(node: dict, state: SessionState):
    clear()
    divider("═")
    slow_print(c(BOLD + CYAN, "  🌙  THE DAILY REFLECTION TREE"), delay=0.012)
    divider("═")
    print()
    slow_print(c(WHITE, state.interpolate(node["text"])), delay=0.015)
    print()
    input(c(DIM, "  Press Enter to begin..."))


def render_question(node: dict, state: SessionState) -> str:
    clear()
    divider()
    print()
    slow_print(c(BOLD + WHITE, "  " + state.interpolate(node["text"])), delay=0.014)
    print()
    options = node["options"]
    for i, opt in enumerate(options, 1):
        print(f"  {c(CYAN, str(i) + '.')}  {opt}")
    print()

    while True:
        try:
            raw = input(c(DIM, "  Your choice (number): ")).strip()
            idx = int(raw) - 1
            if 0 <= idx < len(options):
                chosen = options[idx]
                state.record_answer(node["id"], chosen)
                return chosen
            print(c(YELLOW, "  Please enter a number between 1 and " + str(len(options))))
        except ValueError:
            print(c(YELLOW, "  Please enter a number."))


def render_reflection(node: dict, state: SessionState):
    clear()
    divider()
    print()
    print(c(BOLD + MAGENTA, "  ◆ Reflection"))
    print()
    slow_print(c(WHITE, "  " + state.interpolate(node["text"]).replace("\n", "\n  ")), delay=0.016)
    print()
    input(c(DIM, "  Press Enter to continue..."))


def render_bridge(node: dict, state: SessionState):
    clear()
    divider("·")
    print()
    slow_print(c(BOLD + BLUE, "  " + state.interpolate(node["text"]).replace("\n", "\n  ")), delay=0.016)
    print()
    time.sleep(1.0)
    input(c(DIM, "  Press Enter to continue..."))


def render_summary(node: dict, state: SessionState):
    clear()
    divider("═")
    print(c(BOLD + GREEN, "  ✦  Today's Reflection Summary"))
    divider("═")
    print()
    text = state.apply_summary_templates(node)
    slow_print(c(WHITE, "  " + text.replace("\n", "\n  ")), delay=0.016)
    print()
    input(c(DIM, "  Press Enter to close..."))


def render_end(node: dict, state: SessionState):
    clear()
    divider("═")
    slow_print(c(BOLD + CYAN, "  " + node["text"]), delay=0.02)
    divider("═")
    print()


# ─── Tree walker ─────────────────────────────────────────────────────────────

def walk(nodes: dict, start_id: str, state: SessionState):
    current_id = start_id
    last_answer = ""

    while current_id:
        node = nodes.get(current_id)
        if not node:
            print(c(YELLOW, f"  [ERROR] Node '{current_id}' not found in tree."))
            break

        ntype = node["type"]

        # ── Render & interact ────────────────────────────────────────────────
        if ntype == "start":
            render_start(node, state)
            last_answer = ""

        elif ntype == "question":
            last_answer = render_question(node, state)

        elif ntype == "decision":
            pass  # invisible — routing only

        elif ntype == "reflection":
            render_reflection(node, state)

        elif ntype == "bridge":
            render_bridge(node, state)

        elif ntype == "summary":
            render_summary(node, state)

        elif ntype == "end":
            render_end(node, state)
            break

        else:
            print(c(YELLOW, f"  [WARN] Unknown node type: {ntype}"))

        # ── Record signal ────────────────────────────────────────────────────
        state.record_signal(node.get("signal"))

        # ── Determine next node ──────────────────────────────────────────────
        if ntype == "decision":
            current_id = resolve_decision(node, state, last_answer)
        elif node.get("target"):
            current_id = node["target"]
        else:
            # Find children in tree (nodes whose parentId == current_id)
            children = [n for n in nodes.values() if n.get("parentId") == current_id]
            if children:
                current_id = children[0]["id"]
            else:
                current_id = None


# ─── Entry point ─────────────────────────────────────────────────────────────

def main():
    # Locate tree file relative to this script
    tree_path = Path(__file__).parent.parent / "tree" / "reflection-tree.json"
    if not tree_path.exists():
        print(f"[ERROR] Tree file not found at: {tree_path}")
        sys.exit(1)

    nodes, meta = load_tree(tree_path)
    state = SessionState()

    print(f"\n  {c(DIM, 'Loading: ' + meta['name'])}")
    time.sleep(0.5)

    walk(nodes, "START", state)

    # Print raw signal tallies (for debugging / transcript purposes)
    print(c(DIM, "\n  ── Session signals ──"))
    for axis, poles in state.signals.items():
        dominant = state.dominant(axis)
        print(c(DIM, f"  {axis}: {poles}  →  dominant: {dominant}"))
    print()


if __name__ == "__main__":
    main()
