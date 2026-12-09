"""Remove locked content from demo builds, so it is not in the public page at all."""
import re


def _brace_end(s, i, depth=1):
    """Index just past the brace that closes a block whose opening brace ends at i."""
    while depth:
        ch = s[i]
        depth += (ch == "{") - (ch == "}")
        i += 1
    return i


# ---------------------------------------------------------------- CrayonTalk
LOCK_ART = ('<g data-d2n-lock="1"></g><rect x="30" y="30" width="140" height="140" rx="26" fill="#F4EFE6" '
            'stroke="#C9BBA4" stroke-width="4" stroke-dasharray="10 8"/><path d="M84 96 V82 Q84 64 100 64 '
            'Q116 64 116 82 V96" stroke="#B9A88E" stroke-width="9" fill="none" stroke-linecap="round"/>'
            '<rect x="72" y="94" width="56" height="46" rx="10" fill="#B9A88E"/><circle cx="100" cy="114" r="6" fill="#F4EFE6"/>')


def crayontalk(s, per_topic=2):
    """Keep each topic's cover + first drawings; replace the rest with a lock picture."""
    items = re.findall(r"\['(\w+)',(\w+),'([^']+)'\]", s[s.index("const ITEMS=["):s.index("const slug=")])
    keep = set(re.search(r"const DRAW_BY_NAME=\{([^}]*)\}", s).group(1).split(","))
    seen = {}
    for topic, fn, _ in items:
        seen.setdefault(topic, 0)
        if seen[topic] < per_topic:
            keep.add(fn)
            seen[topic] += 1
    strip = [fn for _, fn, _ in items if fn not in keep]
    for fn in strip:
        m = re.search(r"\nfunction %s\(c\)\{" % re.escape(fn), s)
        assert m, fn
        end = _brace_end(s, m.end())
        s = s[:m.start() + 1] + "function %s(c){return'%s'}" % (fn, LOCK_ART) + s[end:]
    print(f"  crayontalk: kept {len(keep)} drawings, removed {len(strip)}")
    return s


# ---------------------------------------------------------------- Sprout Math
SKILL = re.compile(r"^(  add\((\d+), '((?:[^'\\]|\\.)*)', '((?:[^'\\]|\\.)*)', '((?:[^'\\]|\\.)*)', )(.*)\);\s*$")


def sprout(s, per_grade=2):
    """Keep the first skills of each grade; locked skills keep name + example but lose their generator."""
    lines, seen, kept, removed = s.split("\n"), {}, 0, 0
    for i, ln in enumerate(lines):
        if not ln.startswith("  add("):
            continue
        m = SKILL.match(ln)
        assert m, ln[:80]
        g = m.group(2)
        seen[g] = seen.get(g, 0) + 1
        if seen[g] <= per_grade:
            kept += 1
        else:
            lines[i] = m.group(1) + "null);"
            removed += 1
    print(f"  sprout: kept {kept} skills, removed {removed}")
    return "\n".join(lines)


# ---------------------------------------------------------------- Learning Journal
def journal(s, open_months=(4, 5)):
    """Fix the demo to the open months and delete every other month's content."""
    old = "const currentMonth = new Date().getMonth(); // 0-indexed"
    assert s.count(old) == 1
    s = s.replace(old, f"const currentMonth = {open_months[0]}; // demo: fixed to the free months")

    start = s.index("  const monthThemes = [")
    i = s.index("[", start) + 1
    blocks = []
    while True:
        j = s.index("{", i)
        if s[i:j].strip().startswith("]"):
            break
        end = _brace_end(s, j + 1)
        blocks.append((j, end))
        i = end
        if s[i:i + 1] == ",":
            i += 1
        if s[i:].lstrip().startswith("]"):
            break
    assert len(blocks) == 12, len(blocks)
    for k in reversed(range(12)):
        if k not in open_months:
            a, b = blocks[k]
            s = s[:a] + "null" + s[b:]
    close = s.index("];", start) + 2
    fill = (f"\n  // Demo: locked months reuse a free month's look (their content is not included)\n"
            f"  for (let i = 0; i < 12; i++) if (!monthThemes[i]) monthThemes[i] = monthThemes[{open_months[0]}];")
    s = s[:close] + fill + s[close:]
    print(f"  journal: kept months {[m + 1 for m in open_months]}, removed 10")
    return s
