# Ideas

This branch maintains ideas and gameplay notes for Origami Campus. It is not a playable build.

These notes are kept for later maintenance and optimization. After a playable change lands on `dev`, return here, check what is still unfinished, and update the notes before the next round of work.

Playable pull requests merge into `dev`. `main` keeps the stable build. The `ideas` branch keeps design notes, open questions, and gameplay thinking until a note is accepted.

## Folders

| Folder | What goes here |
| --- | --- |
| [`gameplay/`](gameplay) | How the current modes play, plus walking, travel, stamps, story, duo play, and saves. |
| [`campuses/`](campuses) | Campus sheets, map selection, and how a new school plugs in. |
| [`paper-style/`](paper-style) | Paper craft, folds, thickness, and keeping new campuses in the same look. |
| [`review/`](review) | How a contribution is branched, reviewed, and merged into `dev`. |
| [`maintenance/`](maintenance) | Later optimization work that should start from these notes. |
| [`thinking/`](thinking) | Later gameplay thinking and open questions that are not ready to implement. |

## How to use these notes later

1. Read the folder that matches the work: gameplay, campuses, paper style, or review.
2. Check the current playable baseline in that folder against `dev`.
3. Write down what changed, what is still unfinished, and what should wait.
4. Do not copy playable campus code onto this branch.

Chinese notes: [README.zh.md](README.zh.md)
