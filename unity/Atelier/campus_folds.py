"""Contour lines shared by the cutting plan and the printed pocket map."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Terrace:
    x: float
    z: float
    w: float
    d: float
    corner: float
    run: float
    height: float

    def contour(self, inset: float) -> list[tuple[float, float]]:
        a, b, c = self.w/2-inset, self.d/2-inset, self.corner
        if min(a,b) <= c or min(c,self.height,self.run) <= 0:
            raise ValueError("Not enough paper for a flat summit")
        return [(self.x+x,self.z+z) for x,z in (
            (-a+c,-b), (a-c,-b), (a,-b+c), (a,b-c),
            (a-c,b), (-a+c,b), (-a,b-c), (-a,-b+c))]

    def lift(self, x: float, z: float) -> float:
        # Keep in step with CampusSheet.Terrace.Lift. Between two
        # contours, the four mitred corners advance on both axes.
        dx, dz = self.w/2-abs(x-self.x), self.d/2-abs(z-self.z)
        inset = min(dx,dz,(dx+dz-self.corner)/2)
        return self.height*max(0,min(1,inset/self.run))
