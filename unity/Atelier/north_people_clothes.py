"""Tailored uniforms, outwear, bags and separately pivoted walking cuts."""
from __future__ import annotations

from craft import Book, Part, Vector, Y, Z, tint
from north_people_stock import (
    BASE, BRAN, COCOA, CORAL, CREAM, EDGE, GOLD, HIP, INK, KNEE,
    KRAFT, MILK, NAVY, RED, SKY, SPRUCE, TEAL, THIGH, WINE, Person,
    bead, child, segment, shape, strip,
)


def _jackets(p: Part, person: Person) -> None:
    u = person.width
    h = person.shoulder-BASE
    c, contrasting = person.coat, person.cuffs
    dark = person.trim
    shape(p, [(-.15, -.044), (-.143, .152), (-u, h-.048), (-u+.023, h+.007),
              (-.066, h+.047), (.061, h+.047), (u-.014, h+.003), (u, h-.041),
              (.139, .148), (.148, -.045), (.017, -.059)],
          -.069, .139, c, edge=tint(c, .23, EDGE), rear=c)
    shape(p, [(-.056, h-.033), (-.052, h+.13), (.052, h+.13), (.054, h-.044)],
          -.033, .088, person.skin, edge=person.shadow)
    for s in (-1, 1):
        shape(p, [(.136, -.009), (.123, .187), (u-.017, h-.026), (u, h-.043),
                  (.143, .153), (.155, -.03)], -.073, .029, dark, edge=dark, side=s)
    if person.id in ("Qiao", "Xu"):
        shape(p, [(-.165, -.049), (-.149, .029), (-.159, .269), (-.047, h+.027),
                  (.05, h+.025), (.116, .294), (.156, -.056)],
              -.077, .024, c, edge=dark)
        shape(p, [(-.083, h+.025), (.087, h+.026), (.012, h-.211)],
              -.082, .014, person.shirt, edge=CREAM)
        for s in (-1, 1):
            shape(p, [(.069, h+.044), (.154, h-.021), (.102, h-.058),
                      (.146, h-.085), (-.002, .157)],
                  -.089, .021, tint(c, .22), edge=dark, side=s)
            strip(p, [(.053, .094), (.133, .112)], -.084, .013, tint(c, .183), side=s)
            shape(p, [(.012, h-.014), (.063, h+.038), (.072, h-.057)],
                  -.092, .022, MILK, side=s)
        for i in range(3):
            bead(p, (-.012, .025+.064*i, -.086), .008, GOLD)
        if person.id == "Xu":
            shape(p, [(0, h-.004), (.027, h-.022), (.013, h-.055), (.024, h-.151),
                      (.004, h-.183), (-.022, h-.154), (-.01, h-.051), (-.024, h-.018)],
                  -.093, .013, WINE, edge=RED)
            for j in range(3):
                strip(p, [(-.012, h-.094-j*.023), (.015, h-.081-j*.023)], -.098, .006, GOLD)
            strip(p, [(-.065, h-.156), (-.128, h-.146)], -.103, .008, PALE_BLUE)
            strip(p, [(-.093, h-.147), (-.098, h-.097)], -.109, .008, GOLD)
        else:
            shape(p, [(-.073, h+.066), (.076, h+.053), (.061, h-.008), (-.012, h-.037),
                      (-.071, h-.012)], -.095, .038, RED, edge=WINE)
            shape(p, [(-.011, h-.038), (.041, h+.003), (.142, h-.106),
                      (.086, h-.092), (.079, h-.132)], -.098, .014, CORAL, edge=WINE)
            _lanyard(p, h, TEAL)
    elif person.id == "He":
        # The cream lining turns out over the front of the blue zip jacket.
        shape(p, [(-.053, -.031), (-.089, h+.017), (.071, h+.039), (.076, -.035)],
              -.074, .024, person.shirt)
        shape(p, [(-.148, h+.006), (-.103, h+.073), (.089, h+.064), (.142, h+.003),
                  (.062, h-.078), (-.048, h-.084)], -.088, .104, CREAM, edge=KRAFT)
        for s in (-1, 1):
            shape(p, [(.063, -.044), (.051, h-.059), (.102, h+.017), (.144, h-.048),
                      (.136, -.047)], -.085, .023, c, edge=dark, side=s)
            strip(p, [(.058, -.036), (.053, h-.061), (.099, h+.021)], -.095, .009, CREAM, side=s)
            strip(p, [(.027, h-.026), (.029, h-.145)], -.107, .006, KRAFT, side=s)
            bead(p, (.029*s, h-.145, -.11), .008, RED)
            strip(p, [(.062, .009), (.14, .009)], -.094, .018, RED, side=s)
    elif person.id == "Yue":
        shape(p, [(-.075, h+.042), (-.027, .202), (.026, .202), (.086, h+.041)],
              -.075, .018, CREAM)
        for s in (-1, 1):
            strip(p, [(.088, h+.032), (.018, .213), (.012, -.035)],
                  -.08, .018, WINE, side=s)
            shape(p, [(.004, h-.014), (.068, h+.049), (.083, h-.047)],
                  -.09, .021, MILK, side=s)
            shape(p, [(.006, h-.032), (.082, h-.018), (.071, h-.087)],
                  -.095, .014, TEAL, edge=SPRUCE, side=s)
            strip(p, [(.065, .037), (.128, .037)], -.078, .01, CORAL, side=s)
        bead(p, (0, h-.044, -.103), .018, GOLD)
        for j in range(4):
            bead(p, (0, .015+.053*j, -.089), .009, CREAM, edge=GOLD)
    elif person.id == "Bo":
        for j, ink in enumerate((NAVY, "afc7d0", CREAM, NAVY)):
            y = .132+j*.043
            shape(p, [(-.134, y), (-.143, y+.041), (.142, y+.041), (.134, y)],
                  -.074, .011, ink, edge=ink)
            shape(p, [(-.132, y), (-.137, y+.041), (.139, y+.041), (.131, y)],
                  .069, .006, ink, edge=ink)
        strip(p, [(-.087, h+.025), (-.023, h-.037), (.023, h-.037), (.087, h+.025)],
              -.081, .026, CREAM)
        strip(p, [(-.103, h+.016), (-.024, h-.061), (.026, h-.061), (.099, h+.014)],
              -.084, .016, RED)
        strip(p, [(-.144, .005), (.134, .005)], -.084, .023, NAVY)
        _satchel(p, h, person.bag)
    else:
        trim = CREAM if person.id == "Lin" else NAVY
        shape(p, [(-.159, -.027), (-.149, .013), (.144, .012), (.14, -.036)],
              -.076, .017, contrasting, edge=dark)
        for s in (-1, 1):
            shape(p, [(.001, h-.011), (.086, h+.046), (.115, h+.001), (.061, h-.043)],
                  -.082, .018, trim, side=s)
            strip(p, [(.081, .057), (.122, .113)], -.078, .011, dark, side=s)
            strip(p, [(.051, h-.103), (.153, h-.091)], -.076, .016, MILK, side=s)
        strip(p, [(0, .005), (0, h-.004)], -.077, .014, trim)
        strip(p, [(.003, .005), (.003, h-.004)], -.082, .005, KRAFT)
        bead(p, (0, h-.047, -.089), .01, GOLD, h=.016)
        if person.id == "Lin":
            _lanyard(p, h, SKY)
    if person.id != "Qiao":
        # A two-colour paper dart recurs on the day bags and the athletes' jackets.
        y = h-.163
        shape(p, [(.055, y+.008), (.126, y+.031), (.099, y-.018), (.079, y-.003)],
              -.103, .009, CREAM if c != NAVY else RED, edge=GOLD)
        shape(p, [(.077, y-.003), (.126, y+.031), (.087, y-.012)],
              -.106, .004, GOLD, edge=KRAFT)


PALE_BLUE = "b2d7dc"


def _lanyard(p: Part, h: float, ink: str) -> None:
    for side in (-1, 1):
        strip(p, [(.066, h+.022), (.062, h-.043), (0, h-.222)], -.102, .008, ink, side=side)
    shape(p, [(-.042, h-.217), (.044, h-.217), (.042, h-.279), (-.042, h-.279)],
          -.114, .017, CREAM, edge=ink)
    bead(p, (-.022, h-.244, -.119), .011, TEAL)
    for j in range(2):
        strip(p, [(-.004, h-.238-j*.012), (.027, h-.238-j*.012)], -.117, .005, NAVY)


def _satchel(p: Part, h: float, c: str) -> None:
    strip(p, [(.117, h+.027), (.107, h-.037), (-.156, .061)], -.109, .032, c, depth=.019)
    strip(p, [(.117, h+.027), (.105, h-.021), (-.149, .061)], .081, .03, c, depth=.021)
    shape(p, [(-.221, .122), (-.083, .141), (-.066, -.006), (-.206, -.029)],
          -.032, .169, c, edge=BRAN, rear=c)
    shape(p, [(-.218, .12), (-.086, .142), (-.081, .081), (-.133, .049), (-.21, .059)],
          .129, .016, EDGE)
    bead(p, (-.145, .068, .146), .014, NAVY)


def _backpack(p: Part, who: Person) -> None:
    h = who.shoulder-BASE
    c = who.bag
    hi, low = tint(c, .249), tint(c, .346, INK)
    if who.id in ("Yue", "Bo", "Qiao", "Xu"):
        p.local((0, 0, .074), (0, 180, 0))
        strip(p, [(-.139, h-.044), (-.008, h-.083), (.138, h-.044)], -.001, .007,
              tint(who.coat, .284))
        strip(p, [(-.129, .045), (.124, .045)], -.001, .007, who.trim)
        if who.id == "Xu":
            strip(p, [(0, .04), (0, h-.079)], -.002, .004, who.trim)
            strip(p, [(-.114, h+.007), (0, h-.042), (.123, h+.008)], -.005, .023, BROWN)
        elif who.id == "Yue":
            shape(p, [(-.14, h-.041), (-.086, h+.031), (.087, h+.031), (.141, h-.044),
                      (0, h-.115)], -.013, .021, WINE)
            strip(p, [(-.084, h-.041), (0, h-.093), (.088, h-.041)], -.016, .009, CREAM)
        p.local()
        return
    if who.id == "He":
        shape(p, [(-.172, h-.001), (-.091, h+.071), (.12, h+.067), (.162, h-.006),
                  (.121, h-.068), (.006, h-.121), (-.128, h-.076)],
              .046, .083, CREAM, edge=KRAFT)
    for s in (-1, 1):
        p.stroke([(s*.136, .081, -.08), (s*.147, h-.094, -.091),
                  (s*.133, h+.016, -.084), (s*.131, h+.027, .062),
                  (s*.094, h-.013, .14)], .029, low)
        p.slab((s*.142, .23, -.108), (.037, .029, .015), GOLD)
    p.local((0, .027, .072), (0, 180, 0))
    strip(p, [(-.05, h-.036), (-.047, h+.018), (.051, h+.018), (.054, h-.037)],
          -.031, .022, low, depth=.029)
    shape(p, [(-.146, .039), (-.142, h-.095), (-.102, h-.038), (.102, h-.038),
              (.146, h-.098), (.146, .027), (.119, -.007), (-.12, -.007)],
          -.115, .122, c, edge=low)
    shape(p, [(-.127, h-.097), (-.089, h-.047), (.081, h-.047), (.132, h-.096),
              (.119, h-.152), (-.128, h-.151)], -.126, .027, hi, edge=low)
    shape(p, [(-.115, .169), (.115, .169), (.112, .055), (.075, .036), (-.104, .041)],
          -.154, .049, low, edge=hi)
    strip(p, [(-.116, .145), (.119, .145)], -.155, .008, CREAM)
    bead(p, (.094, .138, -.167), .011, GOLD, h=.019)
    for side in (-1, 1):
        strip(p, [(.069, h-.083), (.061, h-.196)], -.136, .018, low, side=side)
        bead(p, (side*.061, h-.176, -.141), .011, GOLD)
    if who.id == "An":
        shape(p, [(-.033, .095), (.033, .127), (.016, .067), (.002, .087)],
              -.162, .008, CREAM)
        p.rod((-.154, .011, -.028), (-.154, .218, -.028), .035, TEAL, n=7, top=.029)
        p.rod((-.154, .209, -.028), (-.154, .233, -.028), .028, GOLD, n=7)
    p.local()


BROWN = "59333b"


def tailor(p: Part, who: Person) -> None:
    _jackets(p, who)
    _backpack(p, who)


def _trainer(p: Part, who: Person, side: int) -> None:
    q = -Y*KNEE
    p.local(q)
    shoe = who.shoe
    rim = "473039" if who.id in ("Qiao", "Xu") else CREAM
    skin = [(-.06, -.111), (-.038, -.149), (.038, -.15), (.067, -.122),
            (.059, .059), (.036, .074), (-.035, .074), (-.059, .052)]
    p.flat([(x*side, z) for x, z in skin], .029, .029, rim, "Card", tint(rim, .321, BRAN), COCOA)
    side = [(-.14, .029), (-.14, .058), (-.112, .074), (-.087, .079),
            (-.04, .118), (.045, .109), (.064, .071), (.06, .029)]
    p.local(q, (0, 90, 0))
    p.cut([(-z, y) for z, y in side], -.056, .112, shoe, "Card", shoe, shoe)
    p.local(q)
    if who.id not in ("Qiao", "Xu"):
        for j in range(3):
            y = .081+j*.011
            p.beam((-.037, y, -.104+.017*j), (.039, y, -.101+.017*j), .009, CREAM)
        p.slab((0, .051, -.143), (.109, .029, .015), CREAM)
        p.slab((0, .072, .064), (.077, .036, .014), GOLD)
        strip(p, [(-.034, .151), (.034, .151)], -.056, .012, who.cuffs)
    else:
        p.slab((0, .07, -.109), (.117, .018, .033), BRAN, "Card", GOLD)
        p.slab((0, .079, -.109), (.033, .011, .041), KRAFT)
    p.local()


def legs(book: Book, who: Person, root: Part) -> None:
    for s in (-1, 1):
        c = who.pants
        shadow = tint(c, .327, INK)
        hip = child(book, who, root, "Leg", (s*HIP, BASE, 0), side=s)
        knee = child(book, who, hip, "Knee", (0, -THIGH, 0), side=s)
        shape(hip, [(-.069, .022), (-.068, -.156), (-.055, -THIGH),
                    (-.023, -THIGH-.026), (.042, -THIGH-.017), (.061, -THIGH+.048),
                    (.079, -.05), (.067, .024), (.028, .057), (-.035, .059)],
              -.071, .142, c, edge=tint(c, .112), rear=shadow, side=s)
        shape(hip, [(.037, -.036), (.074, -.036), (.06, -THIGH+.051),
                    (.033, -THIGH+.074), (.049, -.21)],
              -.073, .007, shadow, edge=c, side=s)
        bead(hip, (0, -.009, -.073), .049, c, depth=.004, edge=shadow)
        shape(knee, [(-.057, .009), (-.051, -.14), (-.039, -.268),
                     (.042, -.268), (.057, -.061), (.042, .017), (.014, .039), (-.034, .032)],
              -.067, .131, c, edge=tint(c, .142), rear=shadow, side=s)
        shape(knee, [(.023, -.022), (.055, -.059), (.042, -.237),
                     (.036, -.146), (.011, -.049)], -.069, .004, shadow, edge=c, side=s)
        strip(knee, [(-.039, -.052), (.014, -.029)], -.073, .008, tint(c, .117), side=s)
        strip(knee, [(-.021, -.022), (.033, -.044)], -.073, .006, shadow, side=s)
        cuff = tint(c, .199) if who.id in ("Lin", "Yue", "He") else shadow
        knee.slab((0, -.256, 0), (.104, .043, .147), cuff)
        knee.slab((0, -.31, 0), (.088, .087, .102), CREAM if who.id != "Xu" else NAVY)
        if who.id == "An":
            strip(hip, [(.05, -.015), (.039, -.301)], -.079, .014, CREAM, side=s)
            strip(knee, [(.031, -.023), (.026, -.236)], -.077, .012, CREAM, side=s)
        # Taper the trouser seat below the hem to keep the front panel continuous.
        hip.vertices = [(x, z+.019 if z < -.055 and y > -.091 else z, y)
                        for x, z, y in hip.vertices]
        hip.lookup.clear()
        _trainer(knee, who, s)


def _palm(p: Part, who: Person, q: Vector, s: int) -> None:
    skin = who.skin
    relaxed = who.id == "An" or (s == 1 and who.id == "Bo")
    lifted = s < 0 and who.id in ("Xu", "He", "Yue")
    p.local(q)
    if relaxed:
        shape(p, [(-.034, .021), (-.031, -.023), (-.008, -.059), (.023, -.057),
                  (.037, -.025), (.027, .039), (-.026, .046)],
              -.023, .064, skin, edge=who.shadow, side=s)
        shape(p, [(-.021, .031), (-.053, -.012), (-.047, -.033), (-.015, -.015)],
              -.032, .042, skin, edge=who.shadow, side=s)
        for j in range(2):
            strip(p, [(-.009+.014*j, -.031), (-.004+.011*j, -.056)],
                  -.027, .003, who.shadow, side=s)
    elif lifted:
        bead(p, (0, 0, -.032), .044, skin, depth=.059, h=.054, edge=who.shadow)
        for j in range(4):
            a = j-1.5
            folded = who.id == "Xu" and j > 0
            tip = .046-j*.005 if folded else .1-.012*abs(a)
            v = Vector((a*(.02 if folded else .028)*s, tip, -.017))
            q0 = Vector((a*.019*s, .018, -.015))
            segment(p, q0, v, .023, .017, .026, skin, edge=who.shadow, fold=False)
            bead(p, v-Z*.012, .009, skin, depth=.025, edge=who.shadow, n=6)
        thumb = (-.048*s, .029, -.043) if who.id == "Xu" else (-.065*s, .044, -.017)
        segment(p, (-.028*s, .004, -.021), thumb, .024, .017, .025,
                skin, edge=who.shadow, fold=False)
        strip(p, [(-.021, .018), (-.008, .009), (.016, .008)], -.035, .003, who.shadow)
    else:
        bead(p, (0, 0, -.032), .046, skin, depth=.071, h=.051, edge=who.shadow)
        for j in range(3):
            u = .022-j*.022
            bead(p, (-s*.011, u, -.046+j*.002), .039, skin, h=.012, depth=.028, edge=who.shadow)
        shape(p, [(-.015, .016), (-.065, .034), (-.063, .049), (-.032, .051),
                  (.009, .032), (.023, -.001)], -.053, .029, skin, edge=who.shadow, side=s)
    p.local()


def arms(book: Book, who: Person, body: Part) -> tuple[Part, Part]:
    fingers = []
    for s, pose in ((1, who.left), (-1, who.right)):
        q = Vector((s*who.width, who.shoulder, 0))
        elbow = Vector(pose.elbow)
        palm = Vector(pose.palm)
        v = (elbow-q).normalized()
        d = (palm-elbow).normalized()
        arm = child(book, who, body, "Arm", q-Y*BASE, side=s)
        hand = child(book, who, arm, "Hand", elbow-q, side=s)
        c = who.coat
        bead(arm, (-s*.011, -.009, -.059), .066, c, depth=.119, h=.062, edge=tint(c, .168), n=10)
        segment(arm, -v*.012, elbow-q+v*.029, .12, .093, .112, c,
                edge=tint(c, .168, KRAFT))
        bead(hand, (0, 0, -.052), .054, c, depth=.104, edge=who.trim)
        segment(hand, -d*.019, palm-elbow-d*.027, .105, .084, .094, c, edge=tint(c, .234))
        segment(hand, palm-elbow-d*.071, palm-elbow-d*.022, .096, .092, .103,
                who.cuffs, edge=who.cuffs, fold=False)
        segment(hand, palm-elbow-d*.049, palm-elbow-d*.04, .101, .097, .111,
                GOLD if who.id in ("Qiao", "Xu") else CREAM, edge=CREAM, fold=False)
        if who.id == "An":
            strip(arm, [(.028, .011), (.065, -.175)], -.061, .016, CREAM, side=s)
        elif who.id in ("Lin", "He", "Bo"):
            for k, ink in enumerate((who.cuffs, CREAM)):
                length = .068+.024*k
                segment(arm, v*length, v*(length+.019), .123, .124, .118, ink,
                        edge=ink, fold=False)
        segment(hand, palm-elbow-d*.033, palm-elbow, .058, .053, .061,
                who.skin, edge=who.shadow, fold=False)
        _palm(hand, who, palm-elbow, s)
        fingers.append(hand)
    return fingers[0], fingers[1]
