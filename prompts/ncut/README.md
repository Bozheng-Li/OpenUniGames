# North China University of Technology · Shijingshan Campus

[Chinese index](README.zh.md) · [Shared controller](../controller/00-controller.txt) · [Campus guide](../../unity/Atelier/Ncut.md) · [Seven in-game views](../../assets/demo/ncut-shijingshan.gif)

Read the shared controller first. Give the complete [Shijingshan maintenance prompt](01-shijingshan.txt) to the campus maintainer. Use the table to find the affected route and check its connections to adjacent areas. All seven areas share one Explore scene, `Ncut`, one map and the `ncut/ncut` save scope.

## Route checks by area

| Area | Representative site IDs | What to check |
| --- | --- | --- |
| 1 · Main entrance | `Gate` → `Dunpin` → `WestDoor` | Walk around the name stone and flag platform. Check navigation to the west entrance of Guangxue. |
| 2 · Southern teaching, sports and southeast residences | `Circle` → `Library` → `YueMiddle` → `Shangde` | Check the library steps, field gates, ground passage through Yuezhai and westbound stairs to Juxian Pavilion. |
| 3 · Northern teaching axis | `Bozhi` → `Lingxiu` → `Lixue` → `NorthGate` | Check the pergola, canopy cutouts, both stairways at Lixue and the ground route around it. |
| 4 · Northwest labs and workshops | `Jingxue` → `Bowen` → `Practice` | Visit all four Jingxue entrances, pass beneath Bowen and stop outside the factory gates. |
| 5 · Student quarter | `First` → `Moon` → `Xinrong` | Pass through the moon gate. Climb east, turn north to Xinrongju and return to the foot of the stairs at street level. |
| 6 · Western sports grounds and Boyuan | `RoundStair` → `GuangBridge` → `Arena` → `BoyuanBridge` | Test both bridges and the roads beneath them separately. Check the curved arena steps, side wall and library connection. |
| 7 · Northern and eastern residences | `PineGarden` → `Ya` → `MealGate` → `PrintWorks` | Follow the pond bank, use Yazhai's east entrance, go around the north side of the dining hall and stop south of the print works. |

## Maintenance references

- The [plan](../../unity/Assets/Campuses/Resources/NcutPlan.json) and [local text pack](../../unity/Assets/Community/Resources/Services/Packs-v3/ncut.json) share edition 8, 80 destinations and 39 stamps. The in-game map groups them into three sections. Preserve the site IDs used by earlier saves.
- Follow the [campus guide](../../unity/Atelier/Ncut.md) for entrances, stairs, collision volumes and stamps. After exporting the gardens, rerun the [foliage baker](../../unity/Atelier/ncut_foliage.py) and check the autumn colors and placement of all 427 street trees along six roads.
- Follow the [delivery guide](../../unity/Atelier/Delivery.md) with isolated profiles. Check the walker and lantern cutouts under the Lingxiu canopy and Bowen roof, stamp pagination and progress after reinstalling the campus. Hand the controller the routes tested, screenshots, logs, shared patches and outstanding checks.
