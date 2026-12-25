# 广东工业大学 · 揭阳校区

Guangdong University of Technology, Jieyang Campus · `GdutJieyang` · [Explore in Unity](../Assets/Scenes/GdutJieyang.unity)

![从白塔越过湖面，远处是图书馆和海湾](../../assets/gdut-jieyang-lake.jpg)

站在北门的校名石前，往后退两步。白色门梁下，远处的图书馆像几本摞起来的书，最上面托着一枚蓝色圆环。沿溪走到湖边，找一盏小帆灯，放一条纸船去对岸。

## 走进校园

用 Unity **6000.7.1f1** 打开 `unity/`。从 [Cover.unity](../Assets/Scenes/Cover.unity) 启动，选择 **探索模式 → 国内高校 → 广东工业大学 → 揭阳校区 → 选择校区**。也可以直接打开 [GdutJieyang.unity](../Assets/Scenes/GdutJieyang.unity)，或用桌面启动参数 `-service gdut-jieyang` 预选。本页仅开放探索，仓库现有的 `web/` 试玩包不含本页。

桌面版将揭阳打成独立的[校区包](Delivery.md)。首次进入时可从程序旁的 `CampusPacks/` 目录安装，也可以使用为该版本配置的下载源。移除校区包会保留足迹、纸印和晚饭回信。

![透过北门的椭圆天窗和校名石望向湖畔](../../assets/gdut-jieyang-gate.jpg)

### 跟着健步走的四站逛一圈

路线取自校工会的[揭阳校区健步走记录](https://gonghui.gdut.edu.cn/info/1004/2404.htm)。按 **M** 展开[导览地图](../Assets/Campuses/Prints/GdutJieyangInk.png)，从 67 个地点中选一个步行前往。到访过的地点也可以飞行回访。

1. **北门**。在校名石前按 **E** 收下第一枚纸印。从左右任一侧穿过门廊，在迎宾草坪往西转。经过实验楼和西区宿舍，可以去西区食堂找一碗粿条汤。
2. **学术交流中心**。在西门附近的池塘南面找入口。到门前按 **F** 走进工夫茶席，看看壶边的三只小杯。出门后沿塘边小路向东走，穿过西堤去北岸埠头。
3. **图书馆**。在北岸埠头按 **T** 选择纸船。朝湖对面两翼之间的开口划，靠近南岸后收船。沿十二级书阶上行就能进阅览区。绕到楼后，在望海台看远处的帆。湖面有四处小帆灯标记，溪流和小塘只供观赏。
4. **东区田径场**。沿环湖花径去生态农田，经过东区食堂，向北到蓝色跑道。按 **M** 再按 **P** 翻开纸印簿，查看还差哪些地点。

![图书馆入口正对临湖书阶，木台旁立着红白色的小帆灯](../../assets/gdut-jieyang-library.jpg)

校区有 19 处室内和 20 枚[纸印](../Assets/Campuses/Prints/GdutJieyangSeals.png)。想看机械臂去实验 1 号楼，想看纸车就去创新中心。有些纸印在室内，进门后再按 **E**。回到已经盖过印的地方可以重读小记。

在室外步行时按 **B**，让橘邮带你去东区食堂。选一碗牛肉粿条或一份潮汕蚝烙，等折痕对准红印时按 **E**，收下《折成纸船的饭票》的回信。

![环形阅览区的黄椅子、摊开的书和悬挂的纸页](../../assets/gdut-jieyang-reading.jpg)

## 参考与取舍

游览范围以学校发布的[首期平面图](https://www.gdut.edu.cn/info/1899/13806.htm)为底，结合[校区概况](https://www.gdut.edu.cn/info/2045/13883.htm)和[校园探访](https://www.gdut.edu.cn/info/2045/13925.htm)安排山海方位、东西两区与餐饮细节。[北门](https://photo.gdut.edu.cn/info/1445/2164.htm)、[西门](https://photo.gdut.edu.cn/info/1445/2174.htm)、[学术交流中心](https://photo.gdut.edu.cn/info/1445/2175.htm)和[东区跑道](https://photo.gdut.edu.cn/info/1445/2504.htm)参考校方影像。图书馆的叠层和圆环参考[项目设计介绍](https://www.archina.com/index.php?a=show&g=works&id=160611&m=index)。

![东区田径场的蓝色跑道、看台和教学区](../../assets/gdut-jieyang-track.jpg)

以上预览均用本页的 Blender 模型渲染。校名仅作文字标注。本页压缩了路程和楼群尺度，部分小径、地点称呼、室内布置、纸印故事和划船路线为游戏创作。海湾是纸景远景，实际游览请以学校指引为准。

## 维护与重建

- [校区平面](../Assets/Campuses/Resources/GdutJieyangPlan.json)定义地点、道路、台地、桥梁和水域。[服务包](../Assets/Community/Resources/Services/Packs-v3/gdut-jieyang.json)按相同 ID 保存地名、题字和小记。两份数据应同步更新。纸印按平面里带小记的地点顺序排列。地图和纸印保存在 `Assets/Campuses/Prints/`，由场景内的 `CampusVisit` 直接引用。
- [高校目录](../Assets/Community/Resources/ServiceCatalogZh.json)使用 `gdut` 作为学校 ID，服务为 `gdut-jieyang`，维护分支为 `campus/gdut-jieyang`。已有 v3 目录升级时只补入新校区。探索记录保存在玩家目录的 `Maps/Explore/gdut/gdut-jieyang/Foldbook.GdutJieyang.1.json`，与大学城校区分开。
- 选校缩略图来自 `GdutJieyangHalls` 的 `RoundLibrary`。更新模型后可运行 `CampusPortraits.Trips` 重印。晚饭的目的地 `EastMeal`、菜单和两封回信见 [SupperZh.json](../Assets/Community/Resources/SupperZh.json)。
- [建筑](jieyang_halls.py)、[地标](jieyang_landmarks.py)、[室内](jieyang_rooms.py)和[景观](jieyang_gardens.py)生成两份可编辑的 `.blend` 和对应的 `.folio` 裁片。[地图细节](jieyang_paper.py)与 3D 模型共用台阶、码头朝向和田块数据。[纸印](jieyang_seals.py)由制图脚本一同生成。

以下命令在 `unity/` 中执行。使用 Blender 5.3.1，令 `FOLDBOOK_DIECUT` 指向适配 Blender 内置 Python 的 Shapely 安装目录。本页用 Shapely 2.2 和带 Pillow 的 Python 3.12 制作。

```sh
blender -b --factory-startup --python-exit-code 1 -P Atelier/make.py -- jieyang_halls jieyang_gardens
blender -b --factory-startup --python-exit-code 1 -P Atelier/campus_finish.py -- GdutJieyangHalls GdutJieyangGardens
python -c "import sys; sys.path.insert(0, 'Atelier'); from campus_map import atlas; atlas('GdutJieyang')"
```

Unity 网格、预制体和场景已随项目提供。改过模型后，用已激活的 Unity 导入这两份裁片。场景文件缺失时可用 `Foldbook/Recovery/Bind missing visiting campuses` 恢复。

```sh
Unity -batchmode -nographics -projectPath . -executeMethod Press.Import -cuts GdutJieyangHalls,GdutJieyangGardens -meshesOnly -replaceCuts -quit
```

## 验证

在编辑器里用 `Foldbook/Verify/Visiting campuses` 检查场景引用、题字、地图选点、道路、室内、上下船及飞行回访。也可以关闭编辑器后执行下列命令。第二条会检查旧目录升级和两校区存档隔离，每次使用新的测试档名称，以 `OCCheck` 开头并只含字母数字。

```sh
Unity -batchmode -nographics -projectPath . -executeMethod CampusAudit.Check -quit
Unity -batchmode -nographics -projectPath . -executeMethod Letter.CheckCommunity -foldprofile OCCheckJieyang01 -quit
```
