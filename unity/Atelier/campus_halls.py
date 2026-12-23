"""Press the two sets of buildings separately from terrain and planting."""
from campus_facades import gate, roof, shell, stock
from campus_landmarks import through
from campus_detail import elevation
from campus_plan import OPEN, Plan
from campus_rooms import furnish
from craft import Book, CREAM, NAVY, CORE, TEAL, KRAFT


def buildings(name: str) -> None:
    book=Book(name+"Halls")
    plan=Plan(name)
    for site in plan.sites.values():
        for s in site.blocks:
            building(book,plan,s,stock(site,plan.old))
    book.save()


def building(book, plan, s, ink):
    if s.form=="gate":
        gate(book,plan,s)
        return
    if s.form in OPEN:
        return
    root=book.part(s.id,(s.x,0,s.z),(0,s.angle,0))
    if s.form=="tower":
        root.rod((0,0,0),(0,4.31,0),.663,KRAFT,n=10,top=.45)
        root.rod((0,4.26,0),(0,5.1,0),.633,TEAL,n=10,top=1.51)
        root.rod((0,5.1,0),(0,6.59,0),1.51,CREAM,n=10)
        root.disc((0,6.71,0),1.59,.127,NAVY,n=10,edge=CORE)
        book.block((0,0,0),1.18,1.18,4.36,parent=root)
        return
    upper=book.part("Upper_"+s.id,parent=root)
    if s.form in ("portal","quad"):
        through(book,s,root,upper,ink)
    else:
        level=shell(book,s,root,upper,ink,plan.old)
        roof(upper,s,ink,level,plan.old)
        elevation(book,s,root,upper,ink,plan.old,level)
    furnish(book,s,root)


def make() -> None:
    for name in ("Jiaogong","Tonglu"):
        buildings(name)
