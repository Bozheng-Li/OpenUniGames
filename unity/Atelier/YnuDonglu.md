# 云南大学 · 东陆校区

Yunnan University, Donglu Campus · `YnuDonglu` · [打开场景](../Assets/Scenes/YnuDonglu.unity)

![从南面看九五台阶、会泽院、钟楼和贡院旧址](../../assets/donglu-campus.jpg)

从翠湖北路进南门，右手边是腾蛟坊，左手边是起凤坊。登上第四十级台阶，绕过喷水池，再往上走五十五级，就到了会泽院的白色门廊。进楼能看到铜匾和向两边折回的木楼梯。

## 走进东陆

用 Unity **6000.7.1f1** 打开 `unity/`。从 [Cover](../Assets/Scenes/Cover.unity) 启动，选 **探索模式 → 国内高校 → 云南大学 → 东陆校区 → 选择校区**。编辑器也可以直接打开 `YnuDonglu` 场景。

桌面版可用 `-service ynu-donglu` 预选。首次游玩时，从应用旁的 `CampusPacks/` 安装东陆校区包，或从与客户端匹配的下载源获取。移除校区包会保留足迹、纸印和晚饭回信。打包步骤见[校区交付说明](Delivery.md)。仓库的 `web/` 试玩包仍是原来的三个校区。

| 去处 | 可以试试 |
| --- | --- |
| 71 个地点 | 按 **M** 展开[地图](../Assets/Campuses/Prints/YnuDongluInk.png)，选一个地点步行前往。第一次到访后就能从空中回访。 |
| 23 处室内 | 在门前按 **F** 进出。从会泽院绕到纪念碑、至公堂和怀周楼，东侧的贡院号舍里摆着窄板桌和笔筒。 |
| 20 枚纸印 | 在地标旁或进屋后按 **E** 读小记。按 **M** 再按 **P** 打开纸印簿，重读不增加枚数。 |
| 映秋院和银杏道 | 在天井往北看，二层围廊下就是咖啡角。穿过银杏道时留意树枝上的三只松鼠。走近时它们会往树干跳，退开一会儿再看。 |
| 东陆一食堂 | 按 **B** 拆开饭票，跟橘邮去一食堂。选焖肉饵丝或玫瑰冰粉，等折痕对准红印时按 **E**，两份晚饭各有一封回信。 |
| 钟楼和理科三馆 | 钟楼旁的草地上有只橘猫。到西边的物理馆看棱镜分光，或到东边的人类学博物馆看织机。 |
| 水边 | 第二平台的喷水池只供观赏。想坐纸船，可以换到同一所学校下的[呈贡校区](YnuChenggong.md)，前往泽湖。 |

| 南门和两扇打开的铁门 | 第二平台仰望会泽院 |
| --- | --- |
| ![南门](../../assets/donglu-gate.jpg) | ![喷水池和会泽院](../../assets/donglu-huize.jpg) |
| **至公堂的斗拱与门匾** | **钟楼的红窗和塔尖** |
| ![至公堂](../../assets/donglu-zhigong.jpg) | ![钟楼](../../assets/donglu-bell.jpg) |
| **银杏树上的松鼠** | **人类学博物馆里的织机** |
| ![抱着果子的纸松鼠](../../assets/donglu-squirrel.jpg) | ![织机、梭子与织品](../../assets/donglu-room.jpg) |

## 取景和取舍

平面以[东陆校区地图，第 10 页](https://people.mpi-inf.mpg.de/~weikum/weikum-vldbschool-kunming-finalslides/vldbschool-kunming-2012-program.pdf#page=10)为底稿，结合[云南大学校园导览](https://m.yunnan.cn/system/2023/07/28/032689869.shtml)确认主要地标之间的关系。南门一线参考[九五台阶和两侧建筑](https://www.kunming.cn/news/c/2026-04-22/14035542.shtml)、[会泽院的门廊与铜匾](https://llw.yunnan.cn/system/2019/11/01/030509389.shtml)和[贡院旧址](https://geohub.ynsmhy.com/articles/1822)。西边的地标参考[钟楼与理科三馆](https://geohub.ynsmhy.com/articles/3405)和[云南第一天文点](https://xsw.ynu.edu.cn/info/1003/1597.htm)。

图片由本页的 Blender 模型渲染。游戏压缩了距离，合并了部分楼群，把不同季节的花和金黄的银杏叶放在同一张纸上。分段高度、室内陈设、纸印小记和开放范围是游戏设计。真实校园的路线与开放情况以学校指引为准。校名仅用文字标注。

## 维护这一页

- [校区平面](../Assets/Campuses/Resources/YnuDongluPlan.json)和[服务包](../Assets/Community/Resources/Services/Packs-v3/ynu-donglu.json)共用地点 ID、标题、短名和小记。改动时同步两处。[纸印图版](donglu_seals.py)按平面中有小记的地点顺序排列。
- [地图](../Assets/Campuses/Prints/YnuDongluInk.png)与[纸印](../Assets/Campuses/Prints/YnuDongluSeals.png)保存在 `Campuses/Prints`，由场景里的 `CampusVisit.ink` 和 `CampusVisit.seals` 直接引用。[选校图](../Assets/Studio/Resources/Stationery/Places/YnuDonglu.png)取自会泽院的 `Huize` 模型。[晚饭约定](../Assets/Community/Resources/SupperZh.json)的目的地 `Dining` 对应东陆一食堂门口。
- [高校目录](../Assets/Community/Resources/ServiceCatalogZh.json)中，`ynu-donglu` 和 `ynu-chenggong` 共用学校 ID `ynu`，各有自己的服务包。东陆的维护分支是 `campus/ynu-donglu`。目录第 8 次修订加入东陆，旧版 v3 目录在读取时补入东陆，保留本地编辑和已经移除的校区包。东陆存档在玩家目录下的 `Maps/Explore/ynu/ynu-donglu/Foldbook.YnuDonglu.1.json`。
- [南门和屋顶](donglu_arch.py)、[建筑立面](donglu_halls.py)、[室内](donglu_rooms.py)、[台阶与水池](donglu_gardens.py)、[银杏与松鼠](donglu_ginkgo.py)分开制作。更改树枝位置时保留 `Squirrel`、`Whiskers` 和 `Plume` 的编号及父子关系，核对[松鼠的起跳和落点](../Assets/Campuses/DongluSquirrels.cs)。
- 四段台阶分别有 20、20、28、27 级，和 `terraces` 中四段坡面同起同止。改动时一起核对路面、扶栏、台面、两旁坡路和入口高度。非通航水池可以落在平台上，整个池岸必须位于同一块平地。可通航水面仍使用基础水位。

### 重建

在 `unity/` 目录执行。模型使用 Blender 5.3.1，Blender 自带的 Python 需安装 Shapely 2.1 或更新版本，也可用 `FOLDBOOK_DIECUT` 指向对应的安装目录。地图和纸印用 Python 3.10 以上版本与 Pillow 生成。先导出模型，地图会读取室外裁片中的树木位置。

```sh
blender -b --factory-startup --python-exit-code 1 -P Atelier/make.py -- donglu_halls donglu_gardens
blender -b --factory-startup --python-exit-code 1 -P Atelier/campus_finish.py -- YnuDongluHalls YnuDongluGardens
python -c "import sys; sys.path.insert(0, 'Atelier'); from campus_map import atlas; atlas('YnuDonglu')"
```

模型在 `Atelier/Models/YnuDonglu*.blend`，裁片在 `Atelier/Exports/YnuDonglu*.folio`。网格、预制体、场景与元数据随工程提供。裁片变更后，在已激活的 Unity 中更新这两份模型。场景缺失时可用编辑器菜单 `Foldbook/Recovery/Bind missing visiting campuses` 恢复。

```sh
Unity -batchmode -nographics -projectPath . -executeMethod Press.Import -cuts YnuDongluHalls,YnuDongluGardens -meshesOnly -replaceCuts -quit
Unity -batchmode -nographics -projectPath . -executeMethod CampusPortraits.Trips -quit
```

### 验证

`CampusAudit.Check` 检查地图选点、道路、室内进出和飞行落点，东陆另查 95 级台阶、喷水池两侧上下行、禁航和松鼠往返。`Letter.CheckCommunity` 检查服务升级、本地修改、删包和两校区存档隔离。关闭编辑器后运行，每次为第二条命令换一个未用过、以 `OCCheck` 开头的字母数字测试档名。

```sh
Unity -batchmode -nographics -projectPath . -executeMethod CampusAudit.Check -quit
Unity -batchmode -nographics -projectPath . -executeMethod Letter.CheckCommunity -foldprofile OCCheckDonglu01 -quit
```
