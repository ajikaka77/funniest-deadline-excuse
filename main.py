from pathlib import Path
import os

LINE = "I missed the deadline when your requirements changed mid-sprint. Please approve the PR for the changes you made while reviewing it."

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", Path(__file__).resolve().parent))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
