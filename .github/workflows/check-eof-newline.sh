#!/usr/bin/env bash

warn_only=0
fix=0
for arg in "$@"; do
  case "$arg" in
    --warn-only) warn_only=1 ;;
    --fix) fix=1 ;;
    *) echo "未知参数：$arg" >&2; exit 2 ;;
  esac
done

# 根据模式选择每行的标志与措辞
if [ "$warn_only" -eq 1 ]; then
  flag="⚠️ "
  label="警告：文件末尾缺少换行符"
else
  flag="❌ "
  label="错误：文件末尾缺少换行符"
fi

tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT

git ls-files -z | while IFS= read -r -d '' f; do
  [ -s "$f" ] || continue
  grep -Iq . "$f" || continue
  if [ -n "$(tail -c 1 "$f")" ]; then
    if [ "$fix" -eq 1 ]; then
      printf '\n' >> "$f"
      echo "🔧 已修复：$f" >&2
    else
      echo "${flag}${label}：$f" >&2
      echo x >> "$tmp"
    fi
  fi
done

if [ -s "$tmp" ]; then
  if [ "$warn_only" -eq 1 ]; then
    echo "⚠️  发现末尾缺少换行符的文件（仅警告，不判定失败）。" >&2
    exit 0
  fi
  echo "❌ 发现末尾缺少换行符的文件。" >&2
  exit 1
fi

if [ "$fix" -eq 1 ]; then
  echo "✅ 修复完成，所有被检查的文件均以换行符结尾。" >&2
else
  echo "✅ 所有被检查的文件均以换行符结尾。"
fi
