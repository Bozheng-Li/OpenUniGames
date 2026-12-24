# 云南大学 · 呈贡校区

Yunnan University, Chenggong Campus · `YnuChenggong` · [打开场景](../Assets/Scenes/YnuChenggong.unity)

![从北门望向明远楼，右边是泽湖，远处是钟楼和图书馆](../../assets/ynu-campus.jpg)

在北门的拱廊下抬头，明远楼就在长阶尽头。沿龙门道登上平台，绕到楼后，西边是钟楼和花田，东边的小路还要再爬一段坡才到天文台。下山时可以沿百家大道去文典广场，也可以回到泽湖边，等一只黑天鹅游过来。

## 走进校园

用 Unity **6000.7.1f1** 打开 `unity/`。从 `Xiasha` 启动，选 **探索模式 → 国内高校 → 云南大学 → 呈贡校区 → 选择校区**，设定时辰、镜头和声音。也可以直接打开 `YnuChenggong` 场景，或在桌面版用 `-service ynu-chenggong` 预选。仓库的 `web/` 网页试玩包尚未收录这一页。

| 去处 | 玩法 |
| --- | --- |
| 83 个地点 | 按 **M** 展开[地图](../Assets/Campuses/Resources/YnuChenggongInk.png)，选一个地点步行前往。到访后可从空中回访。 |
| 22 处室内 | 在门前按 **F** 进出。看看天文台的望远镜、古生物研究中心的展台、仰止楼的书架，再去馀味堂吃饭。 |
| 20 枚纸印 | 按 **E** 读小记、收纸印，重复阅读不增加枚数。在地图里按 **P** 翻阅纸印簿。 |
| 泽湖 | 在开阔的湖岸按 **T** 选纸船，留意两只会避让的黑天鹅，靠岸再收船。图书馆前的喷泉只供观赏。 |

| 北门拱廊与校名石 | 云山花田与钟楼 |
| --- | --- |
| ![北门](../../assets/ynu-gate.jpg) | ![钟楼](../../assets/ynu-bell.jpg) |
| **泽湖的黑天鹅** | **天文台里的望远镜** |
| ![泽湖](../../assets/ynu-swan.jpg) | ![天文台](../../assets/ynu-telescope.jpg) |

这些图用本页的 Blender 模型渲染。布局参考[校区规划总平面图](https://www.ynu.edu.cn/__local/E/4B/5E/B04106428E0EBC38760260E2F0F_49EDBD11_94B13.pdf?e=.pdf)、[主要建筑道路示意图](https://kaoyan.eol.cn/yunnan/yanzhao/201912/t20191220_1700177.shtml)和[校园超越赛路线](https://www.sohu.com/a/1014549258_121123825)。景物与地名参考[四季校园](https://news.sina.com.cn/c/2022-02-23/doc-imcwipih4968350.shtml)、[泽湖](https://www.hqjt.ynu.edu.cn/info/1049/1824.htm)、[黑天鹅](https://www.hqjt.ynu.edu.cn/whjs/xymj/1.htm)、[云山花田](https://zixun.kunming.cn/c/9046656.shtml)、[云大天文台](https://www.astro.ynu.edu.cn/kxpj_Outreach/ydtwt_YNU_Astronomical_Observatory.htm)和[校内食堂介绍](https://itc.ynu.edu.cn/info/1061/1306.htm)。

纸景压缩了距离，简化了地势、楼群和水岸。不同季节的花在同一页开放。室内陈设、纸印故事和划船路线均为游戏创作，实际通行请以校内指引为准。校名只作文字标注。

## 维护这一页

- [校区平面](../Assets/Campuses/Resources/YnuChenggongPlan.json)与[服务包](../Assets/Community/Resources/Services/Packs-v3/ynu-chenggong.json)共用地点 ID。修改名称或小记时同步两处。纸印按平面中带有小记的地点顺序排列，图案见 [ynu_seals.py](ynu_seals.py)。
- [高校目录](../Assets/Community/Resources/ServiceCatalogZh.json)中，服务 `ynu-chenggong` 对应分支 `campus/ynu-chenggong`。旧版 v3 目录在读取时补入新校区，保留本地自定义条目，新增服务包只安装一次。存档位于玩家目录的 `Maps/Explore/ynu/ynu-chenggong/Foldbook.YnuChenggong.1.json`。
- [建筑](ynu_halls.py)、[门廊和长阶](ynu_gate.py)、[室内](ynu_rooms.py)、[景观](ynu_gardens.py)和[水面](ynu_water.py)使用项目的纸艺工具。模型在 `Atelier/Models/YnuChenggong*.blend`，裁片在 `Atelier/Exports/YnuChenggong*.folio`。网格、预制体和场景随工程提供。
- 云山的三层折坡由平面中的 `terraces` 定义。[裁切脚本](campus_folds.py)和[游戏中的地面高度](../Assets/Campuses/CampusSheet.cs)用同一组尺寸。改坡时核对建筑基座、门外落点和室内地板。改湖岸时保留天鹅的 `PoolOrbit0` 和 `PoolOrbit1`，确保两条轨迹都在水面上。

### 重建模型和地图

在 `unity/` 下执行。模型使用 Blender 5.3.1。为 Blender 自带的 Python 安装 Shapely 2.1 或更新版本，可用 `FOLDBOOK_DIECUT` 指向安装目录。地图和纸印需要 Python 3.10+ 与 Pillow。

```sh
blender -b --factory-startup --python-exit-code 1 -P Atelier/make.py -- ynu_halls ynu_gardens
blender -b --factory-startup --python-exit-code 1 -P Atelier/campus_finish.py -- YnuChenggongHalls YnuChenggongGardens
python -c "import sys; sys.path.insert(0, 'Atelier'); from campus_map import atlas; atlas('YnuChenggong')"
```

改动裁片后，用已激活的 Unity 更新这两组网格与预制体。若场景文件缺失，可从编辑器菜单 `Foldbook/Recovery/Bind missing visiting campuses` 恢复。

```sh
Unity -batchmode -nographics -projectPath . -executeMethod Press.Import -cuts YnuChenggongHalls,YnuChenggongGardens -meshesOnly -replaceCuts -quit
```

### 验证

用 `Foldbook/Verify/Visiting campuses` 检查标牌、地图、步行、室内和飞行。呈贡还会检查龙门道两侧的上下行、泽湖航行和天鹅轨迹。关闭编辑器后也可执行以下命令。第二条会模拟旧目录升级和跨校区存读档，每次请换一个未用过的、以 `OCCheck` 开头的字母数字组合。

```sh
Unity -batchmode -nographics -projectPath . -executeMethod CampusAudit.Check -quit
Unity -batchmode -nographics -projectPath . -executeMethod Letter.CheckCommunity -foldprofile OCCheckYnu01 -quit
```
