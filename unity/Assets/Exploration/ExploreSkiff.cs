using UnityEngine;
using static Paper;

internal sealed partial class ExploreCarriers
{
    readonly bool localSkiff;

    Transform FoldSkiff()
    {
        // Seat height is shared with Ink Lake. Keming's water is 43 mm below
        // the page. Sink the centre seam even at the top of the bob cycle.
        const float bottom=-.307f;
        paper.Fold(Ochre,V(-.47f,bottom,-.068f),V(.47f,bottom,-.068f),
            V(.47f,bottom,.068f),V(-.47f,bottom,.068f));
        for (int s = -1; s <= 1; s += 2)
        {
            var a = V(-.58f,0,.164f*s);
            var b = V(.58f,0,.164f*s);
            var c = V(.67f,.16f,.332f*s);
            var d = V(-.67f,.16f,.332f*s);
            Card(Shell,Ochre,a,b,c);
            Card(Cream,Shell,c,d,a);
            paper.Rod(Red,c,d,.017f);
            paper.Fold(Indigo,a,V(a.x,0),V(b.x,0),b);
            var underLeft=V(-.47f,bottom,.068f*s);
            var underRight=V(.47f,bottom,.068f*s);
            paper.Fold(Sunset,b,a,underLeft,underRight);
            paper.Rod(Gold,Vector3.Lerp(a,d,.48f),Vector3.Lerp(b,c,.48f),.008f);
            for (int dir = -1; dir <= 1; dir += 2)
            {
                var tip = V(dir,.272f,0);
                var keel = V(dir*.83f,-.144f,0);
                var bow = dir > 0 ? b : a;
                var rim = dir > 0 ? c : d;
                Card(Shell,Ochre,tip,rim,bow);
                Card(Sunset,Ochre,tip,bow,keel);
                paper.Rod(Red,tip,rim,.017f);
                paper.Fold(Indigo,bow,keel,V(bow.x,0));
                var stern = dir>0 ? underRight : underLeft;
                paper.Fold(Ochre,keel,bow,stern);
                paper.Fold(Sunset,keel,stern,V(stern.x,bottom));
            }
        }
        return paper.Bind(root,"Keming skiff");
    }
}

internal sealed partial class ExploreWalker
{
    readonly Transform satchel;

    Transform FoldSatchel()
    {
        var a = V(-.122f,-.072f,.245f);
        var b = V(.122f,-.072f,.245f);
        var c = V(.128f,.07f,.245f);
        var d = V(-.128f,.07f,.245f);
        var inset = V(0,0,-.054f);
        paper.Fold(Blue,a,b,c,d);
        paper.Fold(Shade,b,a,a+inset,b+inset);
        paper.Fold(Jade,d,c,c+inset,d+inset);
        paper.Fold(Wheat,a,d,d+inset,a+inset);
        paper.Fold(Wheat,c,b,b+inset,c+inset);
        paper.Fold("23c5c2",V(-.129f,.07f,.25f),V(0,-.023f,.257f),V(.129f,.07f,.25f));
        paper.Oval(Wheat,0,-.017f,.26f,.019f,.019f,8);
        for (int s=-1; s<=1; s+=2)
            paper.Rod(Wheat,V(.1f*s,.064f,.208f),V(.158f*s,.099f,.085f),.011f);
        return paper.Bind(coat,"Paper backpack", V(0,-.078f));
    }
}
