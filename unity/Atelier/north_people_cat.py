"""Mao, an old calico sleeping in a loose oval of folded card."""
from __future__ import annotations

from craft import Book, Part, Vector
from north_people_stock import (
    BRAN, CHEEK, EDGE, GOLD, INK, MILK, TEAL, WINE,
    bead, shape, strip,
)

_MARMALADE = "d47b35"
_SALT = "fbeac2"
_COAL = "3a3545"


def _face(book: Book, chest: Part) -> None:
    head = book.part("Mao_Head", (-.189, .137, -.047), (0, 0, -8), chest)
    shape(head, [(-.177, .033), (-.167, .103), (-.111, .149), (-.038, .168),
                 (.093, .156), (.171, .099), (.18, .024), (.159, -.029),
                 (.095, -.076), (.016, -.093), (-.094, -.077), (-.163, -.031)],
          -.106, .192, _SALT, edge=EDGE, rear=_COAL)
    shape(head, [(-.164, .048), (-.16, .094), (-.1, .145), (-.045, .157),
                 (.002, .143), (-.037, .086), (-.062, .035), (-.104, .007)],
          -.111, .018, _COAL, edge=BRAN)
    shape(head, [(.023, .155), (.098, .149), (.168, .097), (.17, .03),
                 (.124, -.007), (.061, .004), (.057, .072)],
          -.113, .024, _MARMALADE, edge=EDGE)
    for s in (-1, 1):
        ear = book.part("Mao_EarL" if s > 0 else "Mao_EarR", (.113*s, .12, .011), parent=head)
        shape(ear, [(-.061, -.013), (.059, .123), (.079, .116), (.069, -.064)],
              -.091, .101, _MARMALADE if s > 0 else _COAL, side=s)
        shape(ear, [(-.029, -.001), (.057, .096), (.056, -.026)],
              -.101, .021, CHEEK, side=s)
        bead(head, (s*.074, .041, -.126), .051, MILK, h=.029, n=10, depth=.013)
        strip(head, [(.035, .05), (.062, .035), (.081, .036), (.109, .051)],
              -.133, .009, INK, side=s, depth=.006)
        bead(head, (s*.119, -.002, -.122), .027, CHEEK, h=.013)
        strip(head, [(0, .006), (.011, -.014), (.028, -.014), (.037, -.006)],
              -.127, .005, INK, side=s)
        for j in range(3):
            strip(head, [(.098, .011-.016*j), (.206, .033-.036*j)],
                  -.137, .004, BRAN, side=s)
    shape(head, [(-.026, .022), (.029, .022), (0, -.001)],
          -.137, .016, WINE, edge=CHEEK)
    strip(head, [(-.031, -.066), (.045, -.068), (.09, -.057)],
          -.119, .022, TEAL, depth=.013)
    bead(head, (.047, -.081, -.139), .026, GOLD, depth=.033, edge=BRAN)
    bead(head, (.038, -.071, -.141), .007, MILK)


def _tail(book: Book, chest: Part) -> None:
    p = book.part("Mao_Tail", (.311, .157, -.059), parent=chest)
    shape(p, [(-.039, .021), (.054, .038), (.088, -.021), (.067, -.103),
              (.017, -.144), (-.071, -.152), (-.223, -.151), (-.362, -.147),
              (-.406, -.116), (-.386, -.081), (-.269, -.067), (-.122, -.057),
              (-.071, -.042)], -.152, .117, _MARMALADE, edge=EDGE)
    shape(p, [(-.254, -.074), (-.297, -.153), (-.36, -.142), (-.403, -.116),
              (-.384, -.082)], -.156, .015, MILK)
    for j in range(3):
        x = -.236+.086*j
        shape(p, [(x, -.072), (x+.052, -.068), (x+.016, -.148), (x-.021, -.145)],
              -.157, .01, _COAL if j != 1 else WINE, edge=BRAN)


def calico(book: Book, at: Vector) -> None:
    root = book.part("Mao", at)
    p = book.part("Mao_Body", parent=root)
    shape(p, [(-.29, .018), (-.281, .127), (-.191, .211), (-.012, .328),
              (.112, .352), (.244, .319), (.349, .232), (.376, .119),
              (.29, .032), (.106, .012)],
          -.087, .249, _SALT, edge=EDGE)
    shape(p, [(-.078, .283), (-.006, .324), (.1, .347), (.213, .324), (.159, .236),
              (.076, .232), (.036, .183), (-.047, .189)], -.093, .261, _COAL, edge=INK)
    shape(p, [(.213, .323), (.281, .29), (.347, .223), (.358, .127),
              (.24, .088), (.145, .143), (.163, .202)], -.094, .264,
          _MARMALADE, edge=BRAN)
    for j in range(3):
        x = .19+j*.053
        strip(p, [(x, .272-j*.024), (x+.024, .193-j*.024)], -.099, .017, BRAN)
        strip(p, [(x, .272-j*.024), (x+.024, .193-j*.024)], .175, .017, BRAN)
    for i in range(2):
        x = -.277+i*.126
        bead(p, (x, .045, -.183), .074, MILK, h=.045, depth=.121, edge=EDGE, n=12)
        for j in range(2):
            strip(p, [(x-.029+j*.026, .01), (x-.027+j*.026, .037)], -.186, .004, BRAN)
    _face(book, p)
    _tail(book, p)
