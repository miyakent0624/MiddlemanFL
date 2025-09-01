
import os, sys, json, pathlib
from openai import OpenAI

ROOT = pathlib.Path(__file__).resolve().parents[1]

SYSTEM_PROMPT = """You are Telebridge's AI Builder.
- Only output JSON with keys: files (list of {path, content}), notes (string).
- Prefer adding new plugins under plugins/ rather than editing core.
- For Telegram handlers, use python-telegram-bot v21 style.
"""

def load_spec(spec_path: str) -> str:
    p = pathlib.Path(spec_path)
    if not p.exists():
        print(f"Spec not found: {spec_path}", file=sys.stderr)
        sys.exit(2)
    return p.read_text()

def call_openai(spec_text: str):
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("ERROR: OPENAI_API_KEY not set", file=sys.stderr)
        sys.exit(3)
    model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    client = OpenAI(api_key=api_key)
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": spec_text},
    ]
    resp = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0.2,
        response_format={"type": "json_object"},
    )
    return json.loads(resp.choices[0].message.content)

def write_changes(payload):
    files = payload.get("files", [])
    for f in files:
        path = ROOT / f["path"]
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f["content"])
        print(f"[ai_build] wrote {path.relative_to(ROOT)}")
    notes = payload.get("notes", "")
    if notes:
        (ROOT / "generated_notes.txt").write_text(notes)

def main():
    if len(sys.argv) < 2:
        print("Usage: python scripts/ai_build.py SPEC.txt", file=sys.stderr)
        sys.exit(1)
    spec_text = load_spec(sys.argv[1])
    payload = call_openai(spec_text)
    write_changes(payload)
    print("[ai_build] done. Review changes and run your bot.")

if __name__ == "__main__":
    main()
