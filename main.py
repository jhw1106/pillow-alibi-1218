import os

TEXT = "I plead soft: he whispered 'five more minutes', I gave him forty, and I'd do it again — that's not guilt, that's memory foam."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
