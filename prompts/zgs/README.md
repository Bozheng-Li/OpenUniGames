# zgs prompts

`zgs` is the school code for Zhejiang Gongshang University. This folder holds only the university's own production prompts. The shared controller prompt is [`../controller/00-controller.txt`](../controller/00-controller.txt).

Every prompt here is a `.txt` file with a numbered English filename. The number is the production order. The full Chinese index is in [`README.zh.md`](README.zh.md).

## Prompt order

| File | Agent role |
| --- | --- |
| [`01-main-game-xiasha.txt`](01-main-game-xiasha.txt) | Main game Xiasha polish: landmark positions, proportions, camera, and modeling. |
| [`02-exploration-mode.txt`](02-exploration-mode.txt) | Exploration mode production: entry, rules, camera, collection, day and night, map, and save. |
| [`03-exploration-mode-polish.txt`](03-exploration-mode-polish.txt) | Exploration mode polish: lantern explorer, unfolding scenery, camera, sound, and Xiasha orientation. |
| [`04-modeling-and-exploration-settings.txt`](04-modeling-and-exploration-settings.txt) | Modeling and exploration settings: campus fixes, clipping and flicker, and the day, night, season, and weather setup page. |
| [`05-launch-travel-duo-about.txt`](05-launch-travel-duo-about.txt) | Launch, menu, exploration travel, duo story, and About Us: launch origami, six travel modes, four duo chapters, and campus companions. |
| [`06-jiaogong-tonglu.txt`](06-jiaogong-tonglu.txt) | Jiaogong Road and Tonglu campuses: two walkable paper campuses, three-campus entry, and separate saves. |
| [`07-branch-merge-integration.txt`](07-branch-merge-integration.txt) | Branch merge and in-game integration: merge parallel work copies, fix clipping, and accept the build. |
| [`08-merge-review.txt`](08-merge-review.txt) | Merge, optimization, and review: map and model polish, two-round review, and commit to the integration branch. |

Future prompts are appended as `09-...`, `10-...` in order. Do not renumber existing files.

## Scope and sanitization

- Only prompts for features that exist in the current game are kept. Off-game website, promotion, and video prompts are not kept.
- The AMap Web Service key in the original working copies is replaced with `<YOUR_AMAP_WEB_SERVICE_KEY>`.
- Local absolute workspace paths were removed. Prompts use repository-relative paths such as `unity/` or material and project-document directory placeholders.
- Referenced source materials (school maps, photos, reference videos, and old spec documents) were not copied here. Supply your own materials when running a prompt.
- Approved contact address: aixiasang@163.com.
