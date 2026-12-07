import os

LINE = "Our codebase has a 4,000-line function called doStuff(), a variable named temp2_final_FINAL, and a TODO from 2019 that just says 'fix later' — we are now the later, and nothing is fixed."
print(LINE)

_out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
if _out_dir:
    with open(os.path.join(_out_dir, "entry.txt"), "w", encoding="utf-8") as _f:
        _f.write(LINE)
