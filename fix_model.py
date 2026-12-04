import glob

OLD = "llama-3.3-70b-versatile"
NEW = "openai/gpt-oss-120b"

for f in glob.glob("*.py"):
    if f == "fix_model.py":
        continue
    text = open(f, encoding="utf-8").read()
    if OLD in text:
        open(f, "w", encoding="utf-8").write(text.replace(OLD, NEW))
        print("updated", f)