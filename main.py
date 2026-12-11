"""The 3-Ingredient Home Recipe That Tastes Expensive - Variant A (glass-crisp chicken, lemon, garlic): one-line entry for make.fun.

The program writes exactly one line - a glass-crisp chicken thigh recipe with lemon and garlic that makes its own glossy pan sauce - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 148 UTF-8 characters, inside the 1-160 gate.
"""
import os

LINE = 'Render chicken thighs skin-down in a cold pan till glass-crisp, flip once with lemon halves and smashed garlic — the pan makes its own glossy sauce.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
