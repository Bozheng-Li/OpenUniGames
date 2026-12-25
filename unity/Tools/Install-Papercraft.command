#!/bin/sh
# Install an unmodified, pinned copy of the MIT papercraft reference in this checkout only.
set -eu
root=$(CDPATH='' cd -- "$(dirname "$0")/../.." && pwd)
revision=d47993ebd53cb26e9ea9ad8af4a145ef8bfe033b
upstream=https://github.com/xikhar/papercraft.git
skills="$root/.agents/skills"
if [ -f "$skills/papercraft/SKILL.md" ]; then
    printf '%s
' "Existing local reference preserved: $skills/papercraft"
    exit 0
fi
mkdir -p "$skills"
work=$(mktemp -d "$skills/.papercraft.XXXXXXXX")
trap 'rm -rf -- "$work"' EXIT
if [ -n "${PAPERCRAFT_SOURCE:-}" ]; then
    source_dir=$PAPERCRAFT_SOURCE
else
    source_dir="$work/upstream"
    git init --quiet "$source_dir"
    git -C "$source_dir" fetch --depth 1 "$upstream" "$revision"
fi
git -C "$source_dir" archive --format=tar --output="$work/skill.tar" "$revision" skills/papercraft LICENSE
tar -xf "$work/skill.tar" -C "$work"
cp "$work/LICENSE" "$work/skills/papercraft/LICENSE"
test -f "$work/skills/papercraft/SKILL.md"
if [ -e "$skills/papercraft" ] || [ -L "$skills/papercraft" ]; then
    printf '%s
' 'Target already exists. Leaving it in place.' >&2
    exit 1
fi
mv "$work/skills/papercraft" "$skills/papercraft"
printf '%s
' "Installed $skills/papercraft at $revision"
