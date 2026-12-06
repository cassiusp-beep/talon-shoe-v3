"""Export the Shoe V3 chat sessions as readable Markdown for teammates (Cassius 2026-12-06).
Keeps only Cassius's messages and Claude's replies (text): no tool calls/output, no system text, no agent hand-backs.
Redacts email addresses, the home path and long tokens. The repo is public.
Run: "../Shoe V2/.venv/bin/python" scripts/export_chat.py
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import memguard; memguard.guard(4)

SRC = os.path.expanduser("~/.claude/projects/-Users-cassiuspalacio-Documents-TUI")
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs", "chat")
SESSIONS = [("897de483-a3e4-4d50-b62e-a2929203964a", "2026-12-05/06: V3 pivot, sketches, 3D v3a-v3h (session froze)", r"\bV3\b|Shoe V3|strap-on|attachment"),
            ("8daf7cc9-5d66-4932-abe8-544fc3b1faac", "2026-12-06: resume, v3h-v3j, crash, print prep, git", None)]
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
TOKEN = re.compile(r"\b(gh[pousr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9-]{20,}|[A-Za-z0-9_\-]{40,})\b")
DROP_USER = re.compile(r"^(<task-notification>|Another Claude session sent a message|\[SYSTEM NOTIFICATION|<local-command|<command-name>|Caveat:)", re.S)


def clean(t):
    t = re.sub(r"<system-reminder[^>]*>.*?</system-reminder[^>]*>", "", t, flags=re.S)
    t = re.sub(r"<(ide_selection|ide_opened_file|command-[a-z-]+|local-command-[a-z]+)>.*?</\1>", "", t, flags=re.S)
    t = t.replace("/Users/cassiuspalacio", "~")
    t = EMAIL.sub("[email removed]", t)
    t = TOKEN.sub("[token removed]", t)
    return t.strip()


def texts(content, role):
    if isinstance(content, str):
        return [content]
    out = []
    for b in content or []:
        if not isinstance(b, dict): continue
        if b.get("type") == "text": out.append(b.get("text", ""))
        elif b.get("type") == "image" and role == "user": out.append("[image attached]")
    return out


os.makedirs(OUT, exist_ok=True)
index = ["# Chat history: Shoe V3", "", "Cassius's messages and Claude's replies, exported from the Claude Code sessions.",
         "Tool output, system text and reviewer-agent reports are left out; emails and long tokens are removed.", ""]
for sid, title, start_pat in SESSIONS:
    path = os.path.join(SRC, sid + ".jsonl")
    lines, started, n = [f"# {title}", ""], start_pat is None, 0
    with open(path) as f:
        for raw in f:
            try:
                r = json.loads(raw)
            except Exception:
                continue
            if r.get("type") not in ("user", "assistant") or r.get("isSidechain") or r.get("isMeta"):
                continue
            msg = r.get("message") or {}
            role = msg.get("role")
            body = clean("\n\n".join(texts(msg.get("content"), role)))
            if not body or (role == "user" and DROP_USER.search(body)):
                continue
            if not started:
                if role == "user" and re.search(start_pat, body):
                    started = True
                else:
                    continue
            ts = (r.get("timestamp") or "")[:16].replace("T", " ")
            who = "**Cassius**" if role == "user" else "**Claude**"
            lines += [f"### {who} · {ts}", "", body, ""]; n += 1
    fn = f"{sid[:8]}.md"
    open(os.path.join(OUT, fn), "w").write("\n".join(lines))
    index.append(f"- [{title}]({fn}): {n} messages")
    print(fn, n, "messages", os.path.getsize(os.path.join(OUT, fn)) // 1024, "KB")
open(os.path.join(OUT, "README.md"), "w").write("\n".join(index) + "\n")
