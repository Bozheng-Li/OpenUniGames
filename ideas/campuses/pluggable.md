# Pluggable campus maps

Keep this note for later selection work. Do not implement it on the `ideas` branch.

## Why

Each new school currently edits shared selection code and a fixed scene list. Later maintenance will be easier if campus selection loads a campus pack.

## Later slice

- One campus pack holds scene name, catalog text, stamps, and save folder.
- Shared selection reads the pack list.
- Adding a school does not require rewriting story or duo.
- A missing pack fails clearly.

## Not in this note

- Do not change playable selection code on `ideas`.
- Do not merge this note into `dev` until a playable slice is ready.
