# 广东工业大学 · 东风路校区

Guangdong University of Technology, Dongfeng Road Campus · `GdutDongfeng` · [打开场景](../Assets/Scenes/GdutDongfeng.unity)

![沿南苑榕荫道望向升旗广场和七号楼](../../assets/gdut-dongfeng-seven.jpg)

从东风东路的校门往里走，榕树尽头是七号楼的两根圆柱。进楼后抬头看，层层回廊把天光框成一个小方格。出门向西，去四号楼的沙盘上找一座更小的七号楼。看完展览，从五号楼西侧绕到南苑北门，走过开满勒杜鹃的人行天桥，到北苑吃一笼虾饺。

## 开始探索

用 Unity **6000.7.1f1** 打开 `unity/`，从 [`Cover`](../Assets/Scenes/Cover.unity) 启动。选择 **探索模式 → 国内高校 → 广东工业大学 → 东风路校区 → 选择校区**，点「直接出发」或「自定时光」。也可以直接打开 `GdutDongfeng` 场景，或在桌面版用 `-service gdut-dongfeng` 预选。

桌面版首次到访时，用「安装校区」从应用旁的 `CampusPacks/` 安装，或从已配置的发布源下载。移除校区包后仍会保留落脚点、纸印和晚饭回信。打包和安装步骤见[校区制作手册](Delivery.md)。仓库内的 `web/` 试玩包尚未收录这一页。

| 想试什么 | 怎么走 |
| --- | --- |
| 63 个地点 | 按 **M** 打开[地图](../Assets/Campuses/Prints/GdutDongfengInk.png)，从南门出发，选地点步行前往。到访后可以空中回访。 |
| 18 处室内 | 到门前按 **F** 进出。土木楼有桁架纸桥，浩泽莱德设计博物馆里陈列着老摄影机。在工业设计展览馆走近纸风轮，看它加速转动，退开后等它慢慢停下。 |
| 20 枚纸印 | 按 **E** 读小记、收纸印。室内纸印要进门再收，天桥纸印要走上桥面。按 **M** 再按 **P** 翻阅纸印簿，重读同一篇不会多算一枚。 |
| 环市东路 | 从天桥南端的东梯或西梯上桥，转向北走过花栏，再从北端任一侧下桥。桥下的两条路沿东西方向通行，中央是绿篱。 |
| 晚饭约定 | 在南苑按 **B**，跟着青苔走过天桥到北苑第一饭堂，选虾饺或陈皮绿豆沙。等金色折痕对准红印，按 **E** 盖上饭盒、收回信。 |
| 空中回访 | 在空地按 **T** 选御剑、纸鹤或纸飞机。东风路没有可供纸船通行的水域。 |

| 东风东路的南苑正门 | 南苑教学区和东侧田径场 |
| --- | --- |
| ![南苑正门](../../assets/gdut-dongfeng-gate.jpg) | ![俯瞰南苑](../../assets/gdut-dongfeng-campus.jpg) |
| **浩泽莱德设计博物馆** | **广东省工业设计展览馆** |
| ![三脚架上的纸摄影机](../../assets/gdut-dongfeng-museum.jpg) | ![风从纸上来](../../assets/gdut-dongfeng-wheel.jpg) |
| **环市东路人行天桥** | **沿花栏向北苑走** |
| ![桥两端通向东西两侧的四道楼梯](../../assets/gdut-dongfeng-bridge.jpg) | ![桥上的勒杜鹃和北苑宿舍](../../assets/gdut-dongfeng-flowers.jpg) |

## 取景与创作

位置和路线参考学校的[校区平面图](https://www.gdut.edu.cn/info/1899/9555.htm)和[天桥校史](https://xq2018.gdut.edu.cn/info/1021/1056.htm)。建筑细节参考广工图库的[七号楼](https://photo.gdut.edu.cn/info/1296/1973.htm)、[图书馆](https://photo.gdut.edu.cn/info/1296/1976.htm)和[东风路校园风光](https://photo.gdut.edu.cn/info/1296/2668.htm)。三号楼和五号楼的用途分别参考[继续教育学院](https://chjxy.gdut.edu.cn/zs/contactus.aspx)和[艺术与设计学院毕业展](https://yssjxy.gdut.edu.cn/xb2022/xwxx_v2/zlxx_v2.htm)。两处展馆参考[设计博物馆摄影机展区](https://detc.gdut.edu.cn/tjyhj/hjtj.htm)和[工业设计展览馆介绍](https://www.gdut.edu.cn/info/1709/20488.htm)。

上图均由本页的 Blender 模型渲染。纸景缩短了楼间距离，简化了宿舍楼群和台阶。为了方便分别探访，图书馆与工业设计展览馆各有独立入口。展品、房间布置、菜单与纸印故事按游戏创作。校名只作文字标注，实际通行请以校内指引为准。

## 维护这一页

- [校区平面](../Assets/Campuses/Resources/GdutDongfengPlan.json)定义位置、朝向、楼层、入口和道路。[服务包](../Assets/Community/Resources/Services/Packs-v3/gdut-dongfeng.json)按相同的地点 ID 提供文字。改动名称、牌匾或小记时同步两份数据。纸印按平面中带小记的地点顺序排列，图案在 [dongfeng_seals.py](dongfeng_seals.py)。
- [高校目录](../Assets/Community/Resources/ServiceCatalogZh.json)中，`gdut-dxc` 和 `gdut-dongfeng` 共用学校 ID `gdut`。目录第 4 次修订加入东风路，保留原有的本地来源和删除记录。进度在玩家目录的 `Maps/Explore/gdut/gdut-dongfeng/Foldbook.GdutDongfeng.1.json`。
- `CampusVisit` 直接引用 `Assets/Campuses/Prints/` 下的地图和[纸印图集](../Assets/Campuses/Prints/GdutDongfengSeals.png)。目录的 `art` 对应七号楼的根节点 `Seven`，[晚饭约定](../Assets/Community/Resources/SupperZh.json)指向 `CanteenOne` 的门口。
- [建筑](dongfeng_halls.py)、[室内](dongfeng_rooms.py)、[景观](dongfeng_gardens.py)和[天桥](dongfeng_bridge.py)使用项目的纸艺工具。可编辑模型在 `Atelier/Models/GdutDongfeng*.blend`，导出裁片在 `Atelier/Exports/GdutDongfeng*.folio`。Unity 网格、预制体和场景已随工程提供。
- `Crossing` 的局部 X 轴沿南北向，`overpass` 依次给出半跨、桥面相对地面高度和厚度。桥面两端留出转弯平台。改动楼梯时同步检查[地图图案](campus_ink.py)与[桥下寻路](../Assets/Campuses/CampusRoutes.cs)。风轮的轴心名为 `DesignWheel`，其[转动逻辑](../Assets/Campuses/DesignWheel.cs)只作用于叶片，展台的碰撞体固定。

### 重建

在 `unity/` 下执行。模型使用 Blender 5.3.1。为 Blender 内置 Python 安装 Shapely 2.1 或更高版本，或用 `FOLDBOOK_DIECUT` 指向兼容的安装目录。地图需要 Python 3.10+ 和 Pillow。请先导出景观，再印地图，地图上的树冠取自景观裁片。

```sh
blender -b --factory-startup --python-exit-code 1 -P Atelier/make.py -- dongfeng_halls dongfeng_gardens
blender -b --factory-startup --python-exit-code 1 -P Atelier/campus_finish.py -- GdutDongfengHalls GdutDongfengGardens
python -c "import sys; sys.path.insert(0, 'Atelier'); from campus_map import atlas; atlas('GdutDongfeng')"
```

模型改动后，用已激活的 Unity 更新这两份裁片对应的网格和预制体。场景缺失时可用菜单 `Foldbook/Recovery/Bind missing visiting campuses` 恢复。

```sh
Unity -batchmode -nographics -projectPath . -executeMethod Press.Import -cuts GdutDongfengHalls,GdutDongfengGardens -meshesOnly -replaceCuts -quit
Unity -batchmode -nographics -projectPath . -executeMethod CampusPortraits.Trips -quit
```

### 验证

在编辑器中运行 `Foldbook/Verify/Visiting campuses`，或关闭编辑器后执行以下命令。第二条使用独立测试档，每次换用一个未使用过、以 `OCCheck` 开头的字母数字组合。

```sh
Unity -batchmode -nographics -projectPath . -executeMethod CampusAudit.Check -quit
Unity -batchmode -nographics -projectPath . -executeMethod Letter.CheckCommunity -foldprofile OCCheckDongfeng01 -quit
```

手动复查时，先在南苑收印，到桥下点击街道，再走上桥收印。抵达北苑后切换到大学城校区，确认其足迹和纸印保持原样。在封面移除并重新安装东风路校区包，回到东风路，核对北苑的落脚点与两枚纸印。若已赴过晚饭之约，按 **B** 重读回信。
