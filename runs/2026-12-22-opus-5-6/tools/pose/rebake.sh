#!/bin/zsh
# 測定 → 比べる → 表を書き出す
cd /private/tmp/claude-501/s/787324840394/scratchpad/pose; node model.js && for f in headpose headcmp bake; do uv run -q --with numpy python -I -c "
import sys; sys.path.insert(0,'.'); sys.argv=['$f.py']
exec(open('$f.py').read())" || exit 1; done
