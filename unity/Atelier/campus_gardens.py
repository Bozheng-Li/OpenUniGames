"""Run from Atelier/make.py to press independently editable outdoor masters."""
from campus_plan import Plan
from craft import Book
from campus_ground import crossing, substrate
from campus_border import hem
from campus_grove import dress, pocket_garden, horizon
from campus_sport import make_sports
from campus_square import squares


def landscape(name: str) -> None:
    book = Book(name+"Gardens")
    plan = Plan(name)
    substrate(book,plan)
    crossing(book,plan)
    make_sports(book,plan)
    pocket_garden(book,plan)
    hem(book, plan)
    horizon(book,plan)
    dress(book,plan,squares(book,plan))
    book.save()


def make() -> None:
    for name in ("Jiaogong","Tonglu"):
        landscape(name)
