# 北方工业大学 · 石景山校区

[English](README.md) · [通用总控](../controller/00-controller.txt) · [校区制作说明](../../unity/Atelier/Ncut.md) · [七区实机预览](../../assets/demo/ncut-shijingshan.gif)

先读通用总控，再将 [01-shijingshan.txt](01-shijingshan.txt) 全文交给校区维护 Agent。按反馈选择下表中的路线，同时检查相邻分区的连接。七区共用一个探索场景 `Ncut`、一份地图和存档域 `ncut/ncut`。

## 按分区定位

| 制作分区 | 代表地点 ID | 重点走查 |
| --- | --- | --- |
| 1 · 正门核心 | `Gate` → `Dunpin` → `WestDoor` | 绕开校名石与旗台，核对广学楼西侧入口的导航。 |
| 2 · 南部教学与文体、南区东侧 | `Circle` → `Library` → `YueMiddle` → `Shangde` | 图书馆台阶、球场网门、悦斋底层通道与向西上行的聚贤阁外梯。 |
| 3 · 北部教学中轴 | `Bozhi` → `Lingxiu` → `Lixue` → `NorthGate` | 藤架和树冠遮挡、励学楼双梯与一层绕行。 |
| 4 · 西北实验与实习区 | `Jingxue` → `Bowen` → `Practice` | 静学楼四门、博闻楼架空段与工厂院门外的路线终点。 |
| 5 · 中东部学生生活 | `First` → `Moon` → `Xinrong` | 月亮门净空、向东上梯再左转向北到欣荣居，检查平台与地面分流。 |
| 6 · 西区体育与博远楼 | `RoundStair` → `GuangBridge` → `Arena` → `BoyuanBridge` | 广学桥与博远桥上下分层、体育馆弧形台阶侧墙、图书馆接驳。 |
| 7 · 北部与东侧生活 | `PineGarden` → `Ya` → `MealGate` → `PrintWorks` | 古松园池岸、雅斋东门、清真餐厅北侧绕行和印刷厂南侧空地。 |

## 维护入口

- [地图](../../unity/Assets/Campuses/Resources/NcutPlan.json)与[文字包](../../unity/Assets/Community/Resources/Services/Packs-v3/ncut.json)当前为第 8 版，共 80 个地点、39 枚纸印。分区编号用于制作，游戏地图保留三个分组。旧档按地点 ID 恢复。
- 调整建筑、庭园或道路时，按[制作说明](../../unity/Atelier/Ncut.md)核对门点、楼梯、碰撞和纸印。重导庭园后运行[近景植被脚本](../../unity/Atelier/ncut_foliage.py)，保留六条路的 427 株行道树及秋色。
- 按[交付流程](../../unity/Atelier/Delivery.md)使用独立测试档。重点检查灵秀园树冠与博闻楼屋顶下的人物和提灯开口、纸印簿翻页及重装后的进度。把实际复现路线、截图、日志、共享补丁和未测项交给总控。
