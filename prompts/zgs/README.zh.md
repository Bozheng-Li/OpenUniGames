# 浙江工商大学（zgs）提示词

`zgs` 是浙江工商大学的学校简称。这个文件夹只放浙江工商大学自己的提示词；通用的多 Agent 协作总控提示词在上一层 [`../controller/00-controller.txt`](../controller/00-controller.txt)。

这里只保留当前游戏内部玩法的 `.txt` 提示词，文件名使用英文加数字顺序编号，每份提示词对应一个 Agent 角色。

## 提示词列表

| 编号和文件 | Agent 角色 | 负责范围 |
| --- | --- | --- |
| [`01-main-game-xiasha.txt`](01-main-game-xiasha.txt) | 主游戏下沙精修 Agent | 下沙主校区地标位置、比例、镜头与建模精修，高德与校图核对。 |
| [`02-exploration-mode.txt`](02-exploration-mode.txt) | 探索模式 Agent | 探索模式入口、玩法规则、镜头、收集、昼夜、地图与独立存档。 |
| [`03-exploration-mode-polish.txt`](03-exploration-mode-polish.txt) | 探索模式精修 Agent | 提灯探索者、倒伏展开、镜头、声音与下沙方位精修。 |
| [`04-modeling-and-exploration-settings.txt`](04-modeling-and-exploration-settings.txt) | 场景建模与探索设定 Agent | 按七张校图修建模位置与穿模闪烁；探索进入时的昼夜、四季、天气设定页。 |
| [`05-launch-travel-duo-about.txt`](05-launch-travel-duo-about.txt) | 启动、菜单、探索出行与双人剧情 Agent | 启动折纸、标题菜单、关于我们、探索六种出行、双人剧情四章与校园同伴。 |
| [`06-jiaogong-tonglu.txt`](06-jiaogong-tonglu.txt) | 三校区建模 Agent | 教工路校区、桐庐校区的纸艺校园与室内外场景，三校区入口与独立存档。 |
| [`07-branch-merge-integration.txt`](07-branch-merge-integration.txt) | 集成复检 Agent（总控） | 合并并行工作副本、手工合并共享文件、建模与穿模修复、整包验收。 |
| [`08-merge-review.txt`](08-merge-review.txt) | 集成复检 Agent（总控） | 合并后地图与建模优化、两轮复检、提交到集成工作分支。 |

后续新增提示词按 `09-...`、`10-...` 顺序继续补充，不要重排已有编号。

## 多 Agent 协作说明

- 开工前先读 [`../controller/00-controller.txt`](../controller/00-controller.txt)，统一使用当前游戏名称：游戏《折纸高校》（Origami Campus），模式「剧情模式」「双人模式（折桥同行、双人剧情）」「探索模式」「关于我们」，校区「下沙校区」「教工路校区」「桐庐校区」。
- 并发时只改自己负责的文件；共享文件由总控统一合并；冲突先协商，协商不成绕开并写明。

## 范围和脱敏

- 只保留当前游戏内部的玩法提示词，不含游戏外网站、宣发和视频提示词。
- 原工作副本里的高德 Web 服务 Key 已替换为 `<YOUR_AMAP_WEB_SERVICE_KEY>`。
- 已移除本机绝对路径；提示词使用仓库相对路径（如 `unity/`）或占位符（如 `<素材目录>`、`<项目文档>`）。
- 提示词中提到的校图、照片、参考视频和旧规范文档没有复制过来，运行前请自备。
- 公开联系邮箱：aixiasang@163.com。

English notes: [README.md](README.md)
