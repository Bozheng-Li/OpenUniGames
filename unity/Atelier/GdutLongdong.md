# 广东工业大学 · 龙洞校区

Guangdong University of Technology, Longdong Campus · `GdutLongdong` · [打开场景](../Assets/Scenes/GdutLongdong.unity)

![站在芒果校道上方看圆广。左侧是图书馆，右侧是弧形行政楼，长阶尽头是教学大楼。](../../assets/gdut-ld-plaza.jpg)

约在「圆广」见面。从迎龙路进正门，沿着两排挂果的芒果树走，看到圆形广场中央的方格就到了。面向教学大楼，往左是图书馆，往右绕过行政楼就能找到实验楼。想去湖边，可以先登上十六级台阶，穿过教学大楼的门洞，到山顶公园看木棉，再沿坡道下到洞平湖。

## 走进校园

用 Unity **6000.7.1f1** 打开 `unity/`。从 [`Cover`](../Assets/Scenes/Cover.unity) 启动，选 **探索模式 → 国内高校 → 广东工业大学 → 龙洞校区 → 选择校区 → 直接出发**。编辑器也可以直接打开 `GdutLongdong` 场景。

桌面版可用 `-service gdut-longdong` 预选。首次进入请从应用旁的 `CampusPacks/` 或已配置的下载地址[安装校区包](Delivery.md)。移除包会保留本地足迹、纸印和回信。仓库的 `web/` 试玩包仍只含原来的三个校区。

| 想做什么 | 玩法 |
| --- | --- |
| 找路 | **M** 展开[地图](../Assets/Campuses/Prints/GdutLongdongInk.png)，可选 69 个地点步行前往。走过的地点可以从空中回访。 |
| 进楼 | 在门前按 **F** 进出 17 处室内。实验楼 D 区有概率钉板，C1 区有模拟法庭，A 区有企业沙盘。 |
| 集印 | **E** 读小记、收纸印。20 枚[图案](../Assets/Campuses/Prints/GdutLongdongSeals.png)各不相同，可重读。在地图里按 **P** 打开纸印簿。 |
| 划船 | 在洞平湖或水上餐厅一侧的开阔岸边按 **T** 选纸船。遇到绿头鸭时收桨等一等。洞庭湖和内区小湖只供观赏。 |
| 赴约 | 步行时按 **B** 打开晚饭约定，跟墨点去水上餐厅。选鲜虾云吞或蜜汁叉烧饭，盖好饭盒收回信。 |

| 迎龙路正门 | 从芒果树下望向圆广 |
| --- | --- |
| ![正门两侧的校名和校区名](../../assets/gdut-ld-gate.jpg) | ![芒果校道](../../assets/gdut-ld-mango.jpg) |
| **通往水上餐厅的栈道** | **洞平湖的绿头鸭** |
| ![洞平湖栈道](../../assets/gdut-ld-boardwalk.jpg) | ![游过栈道的绿头鸭](../../assets/gdut-ld-duck.jpg) |
| **实验楼 C1 区** | **水上餐厅** |
| ![模拟法庭的案卷和法槌](../../assets/gdut-ld-court.jpg) | ![餐厅窗口和餐桌](../../assets/gdut-ld-dining.jpg) |

## 取景与创作

布局参考校方的[龙洞校区平面示意图](https://www.gdut.edu.cn/info/1899/9553.htm)及[新生入学须知中的校区分布图](https://yx.gdut.edu.cn/longdongxiaoqu-2022nianxinshengruxuexuzhi.pdf#page=12)。正门至教学区的视线参考[教学大楼航拍](https://photo.gdut.edu.cn/info/1295/1954.htm)和[圆广](https://photo.gdut.edu.cn/info/1295/1981.htm)。图书馆、行政楼和湖岸参考[龙洞校园风光](https://hqfw.gdut.edu.cn/xyfg1/ldxq.htm)、[图书馆介绍](https://library.gdut.edu.cn/info/1128/1556.htm)和[洞平湖栈道](https://hqfw.gdut.edu.cn/info/1059/4799.htm)。校道、实验区与餐厅还参考了[校区导览](https://www.sohu.com/a/249924544_696021)和[食堂介绍](https://www.sohu.com/a/875170483_121061786)。

预览图由本页的 Blender 模型渲染。校名只作文字标注。纸景压缩了距离，简化了楼群、地形和岸线。室内陈设、花果时节、水鸟、划船路线和小记均为游戏创作。实地通行请以校内指引为准。

## 维护这一页

- [校区平面](../Assets/Campuses/Resources/GdutLongdongPlan.json)和[服务包](../Assets/Community/Resources/Services/Packs-v3/gdut-longdong.json)共用地点 ID。名称、题字和小记在两处同步更新。[印章](longdong_seals.py)按平面中有小记的地点顺序排版。地图和纸印图集保存在 `Assets/Campuses/Prints`，由场景里的 `CampusVisit` 引用。
- [高校目录](../Assets/Community/Resources/ServiceCatalogZh.json)在同一所 `gdut` 学校下登记 `gdut-dxc` 和 `gdut-longdong`。龙洞的维护分支是 `campus/gdut-longdong`，玩家进度位于 `Maps/Explore/gdut/gdut-longdong/Foldbook.GdutLongdong.1.json`。旧版 v3 目录在读取时补入新校区，保留用户的目录文件和自定义来源。
- [建筑](longdong_halls.py)、[室内](longdong_rooms.py)、[景观](longdong_gardens.py)和[湖面](longdong_lake.py)分别制作。模型在 `Atelier/Models/GdutLongdong*.blend`，裁片在 `Atelier/Exports/GdutLongdong*.folio`，Unity 网格、预制体和场景已随工程提供。
- 教学平台和山顶公园共用平面里的两层 `terraces`。改动后核对台阶、教室门口与地板。调整洞平湖时检查栈道两端和栏杆，保留 `PoolOrbit0`、`PoolOrbit1` 的水面净空。

### 重建模型与地图

在 `unity/` 下运行。使用 Blender 5.3.1，给 Blender 自带的 Python 安装 Shapely 2.1 或更新版本，可用 `FOLDBOOK_DIECUT` 指向该安装目录。绘制地图和纸印需要 Python 3.10+ 与 Pillow。

```sh
blender -b --factory-startup --python-exit-code 1 -P Atelier/make.py -- longdong_halls longdong_gardens
blender -b --factory-startup --python-exit-code 1 -P Atelier/campus_finish.py -- GdutLongdongHalls GdutLongdongGardens
python -c "import sys; sys.path.insert(0, 'Atelier'); from campus_map import atlas; atlas('GdutLongdong')"
```

改动裁片后，用已激活的 Unity 重建两组网格和预制体，通过 `CampusPortraits.Trips` 从教学大楼生成[校区缩略图](../Assets/Studio/Resources/Stationery/Places/GdutLongdong.png)。若场景文件缺失，可用编辑器菜单 `Foldbook/Recovery/Bind missing visiting campuses` 恢复。

```sh
Unity -batchmode -nographics -projectPath . -executeMethod Press.Import -cuts GdutLongdongHalls,GdutLongdongGardens -meshesOnly -replaceCuts -quit
```

### 验证

在编辑器用 `Foldbook/Verify/Visiting campuses` 检查场景引用、地图、步行、室内、飞行与上下船。关闭编辑器后也可执行以下命令。第二条模拟旧目录升级和广工两个校区之间的存读档，测试档名每次换一个未用过的、以 `OCCheck` 开头的字母数字组合。

```sh
Unity -batchmode -nographics -projectPath . -executeMethod CampusAudit.Check -quit
Unity -batchmode -nographics -projectPath . -executeMethod Letter.CheckCommunity -foldprofile OCCheckLongdong01 -quit
```

试玩时，在圆广和图书馆各收一枚纸印，切换到大学城后再回龙洞，确认回到原来的房间且纸印数不变。沿长阶穿楼上山，再下到湖边。走一遍栈道，从开阔岸边上船，留意绿头鸭经过时的减速和避让。
