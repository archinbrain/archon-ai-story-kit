"""Copy the archon-story skill into Claude Code. Never overwrites a different skill unless you add --force."""
import filecmp, shutil, sys
from pathlib import Path
src = Path(__file__).resolve().parent / "skills" / "archon-story" / "SKILL.md"
dst = Path.home() / ".claude" / "skills" / "archon-story" / "SKILL.md"
if dst.exists() and not filecmp.cmp(src, dst, shallow=False) and "--force" not in sys.argv:
    sys.exit(f"A different archon-story skill is already at {dst}. Nothing was changed. Add --force to replace it.")
dst.parent.mkdir(parents=True, exist_ok=True); shutil.copy(src, dst)
print(f"Installed: {dst}\nRestart Claude Code, then type /archon-story")
