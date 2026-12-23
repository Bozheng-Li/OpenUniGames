"""Local outlines shared by the cut masters and their small illustrations."""
from math import cos, sin, tau


def moon_bay():
    for j in range(72):
        a = j*tau/72
        x, z = cos(a), sin(a)
        yield 6.048*x*(1.47-.47*x*x), 2.468*z*(1.41-.41*z*z)+.268*x-.182*x*x+.326


def lotus_garden():
    for j in range(48):
        a = j*tau/48
        yield 3.128*cos(a)+.243*sin(3*a), 2.409+1.893*sin(a)+.141*cos(4*a)


def stream(river):
    axis = river["centre"]
    span = .5*river["width"]
    return [(x,z-span) for x,z in axis] + [(x,z+span) for x,z in reversed(axis)]
