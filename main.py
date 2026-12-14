import os
entry = (
    "The 4:17 Pause: at 4:17, stop, look out the nearest window, "
    "and name one good ordinary thing aloud before the minute escapes."
)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(entry)
print(entry)
