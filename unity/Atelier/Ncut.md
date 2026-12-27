# 北方工业大学 · 正门与南部教学区

在 Unity 里打开 `Assets/Scenes/Cover.unity`，运行后选择探索模式，切换到北方工业大学，选择「直接出发」。也可以直接打开 `Assets/Scenes/Ncut.unity` 预览模型。测试选校和本地包安装时请从封面进入。

## 校区接入

- `Assets/Community/Resources/ServiceCatalogZh.json` 第 14 版追加 `ncut`，保留原校区顺序。学校 ID 和服务 ID 都为 `ncut`，存档作用域为 `ncut/ncut`。场景名为 `Ncut`，仅开放 Explore。桌面端从同级 `CampusPacks` 读取独立包。
- `Assets/Campuses/Resources/NcutPlan.json` 定义米制边界、入口、道路、分区和目标。`Assets/Community/Resources/Services/Packs-v3/ncut.json` 按同一版次和地点 ID 提供文字。保留已有 ID 可延续收集记录。
- `CampusVisit` 负责移动、镜头、地图、纸印与存档。`CampusTrail` 和 `Footprints` 使用模型内的 `PaperVolume`。两边的门房、校名石、旗台、楼体、花坛和树干等用简化体积，主入口台阶逐级铺设 Deck。原版默认校区需要水域，当前片区与东风路一样允许空水域，保留其余校区校验。此处没有晚餐目的地。
- `Assets/Campuses/Prints/NcutInk.png` 表示整个边界的外接矩形，图上方为北。八枚纸印按正门、升旗广场、敦品楼、广学楼、瀚学楼南门、圆形广场、图书馆、小操场排列，每行最多五枚。`WestDoor` 与广学楼共享地点主题，仅提供另一个导航点。瀚学楼北门和小操场西门也只用于导航。

## 空间与范围

从 NCUT 秋景纸模提取正门、升旗台、敦品楼、广学楼及周边景观。原坐标向东平移 92.02 米，将正门中轴设为 X = 0。Blender 的东、北、高映射到 Unity 的 X、Z、Y。铺装高度压平至与原版角色脚底相符。出生点 (0, −55) 面向北。沿玉兰路向西时，广学楼在左手边。

| 地点 | 导航点 (X, Z) | 到达方式 |
| --- | --- | --- |
| 正门 | 0, −53.6 | 从校名石两侧进校 |
| 升旗广场 | 0, −26.5 | 旗台南侧 |
| 敦品楼 | 0, −4.2 | 主楼南门台阶前 |
| 广学楼 | −120.12, −16.6 | 朝北的两处入口中靠东的一处 |
| 广学楼西侧入口 | −161.04, −17 | 继续沿玉兰路向西 |
| 瀚学楼北门 | 81.22, −91.70 | 从正门沿法桐路向东，转入北侧横路，沿步道向南 |
| 瀚学楼南门 | 82.72, −150.35 | 走通德路绕至楼南，面向北上九级台阶 |
| 圆形广场 | 80.03, −183.38 | 从南门向南过横路到圆心 |
| 图书馆 | 62.79, −228.70 | 广场向南，沿草坪北沿西折，再向南上四级台阶 |
| 小操场西门 | 150.57, −171.44 | 慧德路东侧，西围网靠北的缺口 |
| 小操场 | 178.76, −205.03 | 进门后向东南到中圈 |

第二版在同一场景沿用第一版的坐标、出生点和五个地点 ID。打开本地第一版文字包时，`CampusServices.Select` 在内存中补全六个新地点，校验后保留旧文字。存档沿用 `CampusArchive` 的地点相对偏移恢复位置和已收集纸印。位置失效时回到出生点。

## 步行体验

在地图中选中目标后按回车。北工大的长途导航通过 `CampusRoads.cs` 在道路中心线上寻路。图中路口和地点用完全相同的 X、Z 顶点连接，增加道路时要同时在相交的两条折线上插入顶点。程序会检查接入段和整条路线的实际碰撞。短距离、远离道路或路线不可用时回到原有网格寻路。手动移动可中断自动行走。第三人称镜头随路线转动，在目标前九米转向地点视角，主动调整镜头后停止跟随，下一次导航重新启用。

瀚学楼北门接窄步道，南侧设柱廊。圆形广场按铺地处理。图书馆入口在金字墙西侧，台阶和平台取自同一纸模的博远桥东端。小操场北侧与网球场共用围网，设置网门、球门、灯杆和球网碰撞。

示意范围止于纸模切边。道路边缘、绿化和可通行空间经过游戏化简化。伸缩门收拢用于通行。玉兰、法桐、垂柳按路名示意，位置、株数、台阶高度、门房尺寸等未经现场测量。本轮限室外，未开放室内、跨街天桥和第二分区的生活配套。地理轮廓参考 © OpenStreetMap contributors，ODbL 1.0，见 [来源与许可](https://www.openstreetmap.org/copyright)。

## 编辑和回归

以 `Atelier/Models/NcutHalls.blend` 与 `NcutGardens.blend` 为可编辑母版。保留网格名、Pigment 面角颜色、Fibre UV、碰撞空物体的 role 和 extents。按 [Delivery.md](Delivery.md) 从 unity 目录执行下列操作。

1. 在 Blender 中分别打开两份母版并运行 `Atelier/press.py` 导出同名 folio。Unity 批处理导入参数为 `-executeMethod Press.Import -cuts NcutHalls,NcutGardens -meshesOnly -replaceCuts`。
2. 场景缺失时才运行 `CampusPrint.OpenNewSheets`。卡片取自敦品楼网格 Dunpin，形状变更后用 `CampusPortraits.Trips` 重绘并检查无关文件。
3. 执行 `CampusAudit.Check` 检查地图、所有目标、道路及两侧通道。用不同的新测试档执行 `Letter.CheckCommunity` 和 `TandemDriver.CheckLetters`。
4. 启用 CAMPUS_PLAYTEST 的开发构建支持 `-foldprofile OCCheckNcut123 -eveningProof ncut <截图目录>`。每次换用新的 OCCheck 档案，保持游戏前台。自动测试模拟按键、加速步行，在台阶平台转身观察，检查八次盖章、两区往返、绕楼、两组台阶、操场入场、回封面、卸载重装和进度恢复。完整的 campus 测试也包含该路线。
