"""Shared Xiasha school-map corrections. Keep the painted coast and walking polygon identical."""
from math import sin, cos, tau
import json
from shorelines import moon_bay, lotus_garden, stream


def survey(atlas, directory, point, series):
    # Fixed wharf widths at both ends. Beyond them the shore turns into an
    # inlet in the west and a long convex bank towards the library.
    for i, v in enumerate(atlas["pond"]):
        x, z = v["x"], v["z"]
        angle = tau * i / len(atlas["pond"])
        w = min(1., max(0., (abs(x)-1.8)/2.7))
        v.update(point(x+w*(.44*cos(angle)+.17*sin(4*angle)),
                       z+w*(.42*sin(3*angle-.53)+.21*cos(angle-.43))))
    atlas["details"] = []
    sectors = atlas["waters"] = []
    for name, outline in (("MoonBay", moon_bay()), ("Chulan", lotus_garden())):
        at = next(p["origin"] for p in atlas["places"] if p["id"] == name)
        sectors.append(dict(id=name, bank=series((at["x"]+x, at["z"]+z) for x,z in outline)))
    for pack in ("playing","bank","quartier"):
        path = directory / (pack+".json")
        sheet = json.loads(path.read_text())
        for water in sheet.get("water", []):
            sectors.append(dict(id="YueyaLake", bank=series(water)))
        for river in sheet.get("rivers", []):
            sectors.append(dict(id=river["group"], bank=series(stream(river))))
        for name, centre in sheet["origins"].items():
            atlas["support"].append(dict(id=name,origin=point(*centre)))
        for location in sheet["places"]:
            if location.get("kind")=="existing":
                continue
            item = {key:location[key] for key in ("id","label","width","depth")}
            item.update(centre=point(*location["centre"]),front=point(*location["front"]))
            if item["id"]=="YueyaLake":item["front"]["y"]=.302
            item["sector"] = {"playing":5, "bank":3, "quartier":6}[pack]
            if item["id"] == "ShurenSquare":item["sector"] = 2
            if item["id"] == "GardenGate":item["sector"] = 4
            item["number"] = location.get("number",0)
            atlas["details"].append(item)
        for course in sheet.get("through",[]):
            for key in ("axis","cross"):
                atlas["side"].append(dict(width=1.65,name="",grade="Deck",points=series(course[key])))
        for lane in sheet.get("lanes",[]):
            atlas["side"].append(dict(width=lane["width"],name=lane.get("name",""),grade=lane.get("grade","Lane"),
                                      points=series(lane["points"])))

