<p align="center">
  <img src="assets/logo.png" width="160" alt="折纸高校">
</p>

<h1 align="center">折纸高校</h1>

<p align="center">
  <a href="README.md">English</a> · 中文
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-PolyForm%20Noncommercial-blue" alt="许可证：PolyForm Noncommercial 1.0.0"></a>
  <img src="https://img.shields.io/badge/Unity-6000.7.1f1-black" alt="Unity 6000.7.1f1">
  <img src="https://img.shields.io/badge/campuses-6-e53c2a" alt="六个校区">
  <img src="https://img.shields.io/badge/WebGL-playable-173451" alt="含 WebGL 网页试玩">
</p>

<p align="center"><b>把一所高校折到纸上，再走进这本立体书。</b></p>

《折纸高校》是一款开源的纸艺高校游戏。Unity 工程里有浙江工商大学的下沙、教工路、桐庐校区，广东工业大学的大学城校区、云南大学的呈贡校区和华南理工大学的广州国际校区。你可以独自提灯逛校园，也可以在下沙和局域网里的同伴一起，把断掉的路折成桥，给四季写一封信。

这个文件夹是单独的 GitHub 仓库：[sangcodex/OpenUniGames](https://github.com/sangcodex/OpenUniGames)。官网在另一个仓库。Unity 工程和 Unity 导出的网页端都已放进本仓库。

## 仓库结构

| 路径 | 内容 |
| --- | --- |
| [`unity/`](unity) | Unity 6000.7.1f1 工程：`Assets/`、`Packages/`、`ProjectSettings/`，以及美术与配乐源管线 `Atelier/`。 |
| [`web/`](web) | Unity WebGL 静态导出。可直接打开 `web/index.html`，或用静态服务器托管。 |
| [`prompts/`](prompts) | 多 Agent 协作提示词：通用总控提示词在 [`prompts/controller/`](prompts/controller)，下面每所学校一个文件夹。第一套是浙江工商大学的 [`prompts/zgs/`](prompts/zgs)。 |
| [`assets/`](assets) | 项目标志和校区预览图。 |

## 分支

| 分支 | 放什么 |
| --- | --- |
| `main` | 可玩的稳定版本。 |
| `dev` | 可玩的 pull request 提交到这里。复核通过后，合并进 `dev` 即可。 |
| `ideas` | 只维护想法和游戏玩法笔记。这些笔记留给后续维护和优化，这个分支不放可玩工程。 |
| `web` | GitHub Pages 网页试玩。 |

### 试玩网页版

在线试玩：<https://sangcodex.github.io/OpenUniGames/>（由 `web` 分支通过 GitHub Pages 发布）。

`web/` 是纯静态网站，不需要后端、密钥或特殊响应头。

```bash
cd web
python3 -m http.server 8000
# 用桌面浏览器打开 http://localhost:8000/
```

也可以用桌面版 Chrome 直接打开 `web/index.html`。保留 `Build/`、`StreamingAssets/`、`Flight.jpg` 与 `index.html` 的相对位置。首次加载约 174 MiB，需要 WebGL 2 和 WebAssembly。网页端可探索下沙、教工路和桐庐，剧情从下沙出发。网页端未开放双人局域网模式，双人请使用桌面或移动客户端。详见 [`web/README.zh.md`](web/README.zh.md)。

### 打开 Unity 工程

用 Unity **6000.7.1f1** 打开 [`unity/`](unity)。场景在 `unity/Assets/Scenes/`（`Xiasha`、`Jiaogong`、`Tonglu`、`GdutDxc`、`YnuChenggong`、`ScutGzic`）。构建命令在 Unity 编辑器的 `Foldbook` 菜单里。`Library/`、`Logs/`、`UserSettings/` 和本地 `Build/` 输出不纳入版本管理。

从 `Xiasha` 启动，进入 **探索模式 → 国内高校**，选学校和校区，点「选择校区」。也可以直接打开 [`GdutDxc.unity`](unity/Assets/Scenes/GdutDxc.unity) 从广工南门出发，打开 [`YnuChenggong.unity`](unity/Assets/Scenes/YnuChenggong.unity) 从云大北门出发，或打开 [`ScutGzic.unity`](unity/Assets/Scenes/ScutGzic.unity) 从华工广州国际校区南门出发。当前仓库里的 `web/` 试玩包仍是三个校区的版本。

## 观看

- 哔哩哔哩：[折纸高校-众创版](https://b23.tv/2rglgu1)
- YouTube：[折纸高校 众创版](https://youtu.be/s-3h1FhwT3I?si=yVH0pckRq0ClDXhS)

## 游戏介绍

校园被折小以后，走路、折桥、划船和飞行，都还在同一张纸上发生。立体书在桌上展开，人就可以从这一页走进去。

- **探索模式。** 选个晴天出门，或者让天气与时辰随机决定。提灯散步，走进楼里，沿路收纸印，回到手账看自己走过的地方。
- **双人模式（局域网）。** 一人压住纸角，一人把另一头接上。也可以走进双人剧情，一人执火，一人引水。
- **剧情模式。** 带着一封信出发，折起桥，收齐四季印记，读一读路上的回信。
- **同一张借阅证。** 可选纸猫或纸偶。围巾、提灯和信封跟着你走，足迹留在原来的校区。
- **纸上出行。** 提灯步行、御剑、跳伞、纸鹤、纸飞机和纸船。

目前默认纸高校和下沙校区提供三种模式。教工路、桐庐、广工大学城、云大呈贡和华工广州国际校区开放探索。海外校区留了位置。进度保存在本机。双人需要两个游戏实例。

后续模式可能会调整。场景经过艺术化处理。角色、纸景和配乐由项目自制。校名只作文字标注，不使用学校图形标志。

## 六座校园

| 校区 | 这张纸页上能走到哪里 |
| --- | --- |
| 下沙 | 主舞台。飞翔门、玻璃金字塔、墨湖、花钟、图书馆，以及四季邮路。 |
| 教工路 | 西区图书馆和博物馆、园林、体育馆，经天桥走向中区，再走到东区。 |
| 桐庐 · 杭州商学院 | 图书馆、青春广场、可名湖、教学组团、文体场所和书院宿舍。 |
| 广东工业大学 · 大学城 | 从南门沿创新大道走到团结湖，进「工大魔方」读书，去板球场看球，再到生活区吃肠粉。 |
| 云南大学 · 呈贡 | 从北门登龙门道，去泽湖找黑天鹅，穿过云山花田到钟楼，再进天文台看星图。 |
| 华南理工大学 · 广州国际 | 沿棕榈道走到砖红外挑体量和中央玻璃中庭组成的 E3 图书馆，经过智核和钟楼，穿过亮灯的廊桥去北岸书院。 |

[广工大学城](unity/Atelier/GdutDxc.md)有 60 个地点和 14 处室内，[云大呈贡](unity/Atelier/YnuChenggong.md)有 83 个地点和 22 处室内，[华工广州国际校区](unity/Atelier/ScutGzic.md)有 63 个地点和 16 处室内。三个校区各有 20 枚纸印。按 **M** 展开地图，**F** 进出建筑，**E** 收集纸印，在地图里按 **P** 翻阅纸印簿。在华工的湖畔纸船埠按 **T** 选纸船。

浙江工商大学是第一所高校模型。后面每一所学校都可以按同样的办法，折成自己的纸页。

## 开源，并维护自己的高校

为了推广和维护，我们把全部源代码开放出来，欢迎大家加入，维护自己的高校。国内高校和海外高校都收。

你可以认领自己的学校，在自己的分支上维护它。校区改动留在这个分支上。pull request 提到 `dev`。复核通过后，合并进 `dev` 即可。不要提交到 `main`。

- `main` 保留可玩的稳定版本，不接收新的提交
- `dev` 接收可玩的 pull request，复核通过后合并即可
- `ideas` 维护想法和游戏玩法笔记，留给后续维护和优化，不放可玩校区代码
- 各高校和校区在复核完成前，都留在自己的分支上
- 不要直接向 `main` 提交或推送
- 校区地图尽量做成单独纸页，方便以后把高校地图选择做成可插拔

### 提交 PR

欢迎提交 PR。请在分支上完成工作，再等待复核：

1. Fork 本仓库，并克隆自己的 fork。
2. 开工前先拉取本仓库最新的 `dev`，打开 pull request 前再同步一次。
3. 新建自己的分支，例如校区维护用 `campus/your-university`，修问题用 `fix/topic`。
4. 新校区保持和现有校园一致的折纸风格：纸底、折痕、纸厚、纸树和纸建筑。
5. 在本地用 Unity 工程验证。
6. 把分支推到自己的 fork，再向本仓库的 `dev` 发起 pull request。
7. 等待复核。通过后，维护者把 pull request 合并进 `dev` 即可。不要提交到 `main`。

新校区、修问题、文档和翻译都欢迎。也可以先提一个小 PR，试试整个流程。

`ideas` 分支保存后续维护和优化要用的笔记：当前玩法说明、选校、折纸风格、复核，以及后续玩法思考。改模式或加学校之前先读这些笔记。可玩改动进入 `dev` 之后，再回到同一批笔记，把还没做完的事项补上。

制作时用过的多 Agent 提示词放在 [`prompts/`](prompts)，方便别人按同样的路径，把自己的校园折进游戏。

## 制作经过

思路来自折纸，也来自 GPT Astra 6.3 的能力。

这个项目用 GPT Prox 20，五个 agent 并行，在一天里从零做出可玩的折纸高校游戏。引擎是 Unity。第一所模型学校是浙江工商大学，三个校区一起落地。之后的校区可以先放在各自的分支上，复核后再进入 `dev`。合并进 `dev` 即可，不要提交到 `main`。玩法想法留在 `ideas` 分支，方便后续维护时从同一批笔记继续。

## 合作、赞助与高校定制

期待游戏厂商合作，欢迎赞助。

我们后续会把游戏上架海内外平台。欢迎厂商合作、发行和赞助。也接受高校特殊定制，按学校自己的校区、活动和纪念需求做纸页。游戏内广告位正在等待合作方，具体位置和期限以双方确认为准。

写信：[aixiasang@163.com](mailto:aixiasang@163.com)

## 许可

采用 PolyForm Noncommercial 1.0.0，并附加 Claude 限制。不允许商用。Claude 与 Anthropic 不得使用本作品。全文见 [LICENSE](LICENSE)。
