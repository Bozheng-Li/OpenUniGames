"""Broad print faces, pale stone reveals and the two campus glazing palettes."""
from craft import Book, Part, CORE, tint


class PrintedPanel(Part):
    def slab(self,center,size,color,stock='Card',edge=None,back=None):
        # The default workshop slab is cut horizontally. For signs, books,
        # cladding, risers and legs the paper grain runs up the wall. Only the
        # narrow rim should show the kraft core. Use the actual thin dimension.
        w,h,d=size
        if h<=min(w,d) or not edge or back:
            return super().slab(center,size,color,stock,edge,back)
        x,y,z=center
        if edge==CORE and stock not in ('Gold','Book'):
            edge=tint(color,.28,CORE)
        if d<=w:
            self.cut([(x-w/2,y-h/2),(x+w/2,y-h/2),(x+w/2,y+h/2),(x-w/2,y+h/2)],
                     z-d/2,d,color,stock,edge)
        else:
            self.panel([(x-w/2,y+dy*h/2,z+dz*d/2) for dy,dz in ((-1,-1),(-1,1),(1,1),(1,-1))],
                       (w,0,0),color,stock,edge)

    def face(self,points,color,stock='Card'):
        # A low blue tint is visible through the colonnades. The atrium and
        # lobby still get a clear view out through the entrance and side doors.
        if stock=='Cellophane' and color=='9bd4d8' and self.name.startswith('Upper_'):
            points=list(points)
            if min(q[1] for q in points)>3.6:
                stock='Frost'
                color='3e829a' if self.name in ('Upper_Books','Upper_Industry','Upper_IndustryB') else '669ca6'
        super().face(points,color,stock)


class CampusBook(Book):
    part_type=PrintedPanel
