"""Show when each binding obligation in the crosswalk applies, how the dates
moved during 2026, and what is in force on a given day.

Usage:
    python timeline.py               uses the as_of date in data/timeline.json
    python timeline.py 2027-06-01
"""

import json
import os
import sys
from datetime import date

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data", "timeline.json")
OUT = os.path.join(HERE, "outputs")


def load_timeline(path=DATA):
    with open(path) as f:
        return json.load(f)


def months_moved(entry):
    if not entry["original"] or not entry["current"]:
        return None
    a = date.fromisoformat(entry["original"])
    b = date.fromisoformat(entry["current"])
    return (b.year - a.year) * 12 + (b.month - a.month)


def status_on(entry, day):
    if not entry["current"]:
        return "no date"
    return "in force" if date.fromisoformat(entry["current"]) <= day else "not yet"


def in_force(timeline, day):
    return [e for e in timeline["entries"] if status_on(e, day) == "in force"]


def write_markdown(timeline, day, path):
    lines = ["# Application dates as of %s" % day.isoformat(), ""]
    lines.append("| Obligation | Original date | Current date | Moved | Status |")
    lines.append("|---|---|---|---|---|")
    for e in timeline["entries"]:
        moved = months_moved(e)
        moved_text = "none" if moved == 0 else "no date" if moved is None else "%d months" % moved
        lines.append("| %s | %s | %s | %s | %s |" % (e["obligation"], e["original"] or "none",
                                                    e["current"] or "none", moved_text, status_on(e, day)))
    lines.append("")
    for e in timeline["entries"]:
        lines.append("%s: %s" % (e["obligation"], e["note"]))
        lines.append("")
    with open(path, "w") as f:
        f.write("\n".join(lines))


def plot_timeline(timeline, day, path):
    dated = [e for e in timeline["entries"] if e["current"]]
    fig, ax = plt.subplots(figsize=(11, 0.6 * len(dated) + 1.5))
    for i, e in enumerate(dated):
        a = date.fromisoformat(e["original"])
        b = date.fromisoformat(e["current"])
        ax.plot([a, b], [i, i], color="grey")
        ax.scatter([a], [i], facecolors="white", edgecolors="black", zorder=3)
        ax.scatter([b], [i], color="black", zorder=3)
    ax.axvline(day, color="grey", linestyle=":")
    ax.set_yticks(range(len(dated)))
    ax.set_yticklabels([e["obligation"][:60] for e in dated], fontsize=8)
    ax.invert_yaxis()
    ax.set_title("Original date (open) and current date (filled). Dotted line is %s" % day.isoformat())
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def main(args):
    timeline = load_timeline()
    day = date.fromisoformat(args[0]) if args else date.fromisoformat(timeline["as_of"])
    os.makedirs(OUT, exist_ok=True)
    write_markdown(timeline, day, os.path.join(OUT, "timeline.md"))
    plot_timeline(timeline, day, os.path.join(OUT, "timeline.png"))
    for e in timeline["entries"]:
        print(status_on(e, day).ljust(9) + (e["current"] or "none").ljust(12) + e["obligation"])


if __name__ == "__main__":
    main(sys.argv[1:])
