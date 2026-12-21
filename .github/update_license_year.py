#!/usr/bin/env python3
import re
from datetime import datetime, timezone, timedelta
from pathlib import Path

# 用北京时间判断“当前年”
now = datetime.now(timezone.utc) + timedelta(hours=8)
CURRENT_YEAR = now.year
print(f"当前年（北京时间）: {CURRENT_YEAR}")

# 根目录 LICENSE.md + docs 下递归所有 LICENSE.md
FILES = []
root_license = Path("LICENSE.md")
if root_license.exists():
    FILES.append(root_license)

docs_dir = Path("docs")
if docs_dir.exists():
    FILES.extend(sorted(docs_dir.rglob("LICENSE.md")))

# 匹配 2024 + 任意连字符（- – —）+ 四位数字，且前后不是数字
pattern = re.compile(r"(?<!\d)2024([-–—])(\d{4})(?!\d)")

changed = False

for p in FILES:
    if not p.is_file():
        print(f"跳过非文件: {p}")
        continue

    old = p.read_text(encoding="utf-8")
    # 用 lambda 保留原连字符，避免把 2024–xxxx 改成 2024-xxxx
    new = pattern.sub(lambda m: f"2024{m.group(1)}{CURRENT_YEAR}", old)

    if new != old:
        p.write_text(new, encoding="utf-8")
        print(f"已修改: {p}")
        changed = True
    else:
        print(f"无变化: {p}")

if not changed:
    print("没有文件变化")
else:
    print("修改完成")
