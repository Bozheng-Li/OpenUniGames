# 广东工业大学 · 大学城校区

Guangdong University of Technology, University Town Campus · `GdutDxc` · [Explore in Unity](../Assets/Scenes/GdutDxc.unity)

![南门网架、校名石与创新大道](../../assets/gdut-gate.jpg)

从南门的网架下出发，沿创新大道穿过教学区。在团结湖边向西看，彩色窗格后面就是「工大魔方」的书架。逛完图书馆，去勤奋广场坐一会儿，再往西走到板球场。越过中环西路，可以到生活区找一碟刚出锅的肠粉。

## 走进校园

用 Unity 6000.7.1f1 打开 `unity/`。从 `Xiasha` 启动，选 **探索模式 → 国内高校 → 广东工业大学 → 大学城校区 → 选择校区**，设定时辰、镜头和声音后走进校园。桌面版可用 `-service gdut-dxc` 预选校区。直接打开 `GdutDxc` 场景也能从南门开始探索。已有的 `web/` 网页试玩包尚未包含这一页。

| 想去哪里 | 怎么走 |
| --- | --- |
| 60 个地点 | 按 **M** 展开[地图](../Assets/Campuses/Resources/GdutDxcInk.png)，选地点步行前往。到访后可以空中回访。 |
| 14 处室内 | 在门前按 **F** 进出。试试工学三号馆的工作台、教一的讲台和东二食堂的餐桌。 |
| 20 枚纸印 | 在纸印旁按 **E** 收下小记。在地图里按 **P** 翻阅纸印簿，查看还缺哪一枚。 |
| 团结湖 | 在开阔的湖岸按 **T**，选纸船下水。靠岸再收船。游泳池和观赏水景不通航。 |

![湖边的图书馆、彩色窗格和屋顶平台](../../assets/gdut-library.jpg)

两张预览图用本页的 Blender 模型渲染。方位与地名参考学校的[校园示意图](https://www.gdut.edu.cn/whsh/syxx/xysyt.htm)和[建筑与景观命名公告](https://www.gdut.edu.cn/info/1715/23413.htm)，外观参考[南门](https://photo.gdut.edu.cn/info/1294/1956.htm)与[图书馆](https://bkbx65.gdut.edu.cn/info/1013/1389.htm)。游戏压缩了距离，简化了楼群和水岸。室内布置、纸印故事与划船路线均为创作，实际通行请以校内指引为准。校名只作文字标注。

## 维护这一页

- [校区平面](../Assets/Campuses/Resources/GdutDxcPlan.json)定义道路、水域、入口、室内和纸印位置。[服务包](../Assets/Community/Resources/Services/Packs-v3/gdut-dxc.json)按同一组地点 ID 提供文字。改动时同步两份数据，保留已有 ID。纸印按照平面中带小记的地点顺序排版。
- [高校目录](../Assets/Community/Resources/ServiceCatalogZh.json)登记 `gdut-dxc`，维护分支为 `campus/gdut`。旧版 v3 本地目录会在读取时补入新条目，保留原文件、顺序与自定义来源。升级只安装一次新增服务包。探索进度在玩家目录的 `Maps/Explore/gdut/gdut-dxc/Foldbook.GdutDxc.1.json`。
- [建筑](gdut_halls.py)、[景观](gdut_gardens.py)和[纸印](gdut_seals.py)使用项目的纸艺工具。可编辑模型位于 `Atelier/Models/GdutDxc*.blend`，导出文件位于 `Atelier/Exports/GdutDxc*.folio`。Unity 的网格、预制体和场景已随项目提供。

### 更新模型或地图

以下命令在 `unity/` 下执行。模型使用 Blender 5.3.1，裁切需要适配 Blender 内置 Python 的 Shapely 2.1 或更高版本，可以用 `FOLDBOOK_DIECUT` 指向其安装目录。绘制地图和纸印需要 Python 3.10+ 与 Pillow。

```sh
blender -b --factory-startup --python-exit-code 1 -P Atelier/make.py -- gdut_halls gdut_gardens
blender -b --factory-startup --python-exit-code 1 -P Atelier/campus_finish.py -- GdutDxcHalls GdutDxcGardens
python -c "import sys; sys.path.insert(0, 'Atelier'); from campus_map import atlas; atlas('GdutDxc')"
```

更新模型后，用已激活的 Unity 重新导入这两份裁片。该命令会更新对应的网格和预制体。只有场景文件缺失时才需要使用编辑器菜单 `Foldbook/Recovery/Bind missing visiting campuses` 恢复场景。

```sh
Unity -batchmode -nographics -projectPath . -executeMethod Press.Import -cuts GdutDxcHalls,GdutDxcGardens -meshesOnly -replaceCuts -quit
```

### 验证

用 `Foldbook/Verify/Visiting campuses` 检查场景引用、标牌、地图选点、步行、室内、飞行和上下船。也可以在关闭编辑器后执行下面的命令。第二条命令会在独立的测试目录模拟旧目录升级和跨校区存读档，每次运行请换一个未用过的、以 `OCCheck` 开头的字母数字组合。

```sh
Unity -batchmode -nographics -projectPath . -executeMethod CampusAudit.Check -quit
Unity -batchmode -nographics -projectPath . -executeMethod Letter.CheckCommunity -foldprofile OCCheckGdut01 -quit
```
