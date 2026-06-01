#!/usr/bin/env python3
from pathlib import Path
import runpy

KB_ROOT = Path("/Users/bearmini/Desktop/03_老吕/2026最重要的事情/07_法律知识库")
runpy.run_path(str(KB_ROOT / "07_维护工具" / "search_marriage_kb.py"), run_name="__main__")
