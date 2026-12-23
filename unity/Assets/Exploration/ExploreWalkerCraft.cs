using UnityEngine;
using static Paper;

// A folded rice dumpling in a teal paper coat. The little ginkgo above the hood,
// the sleeve and the book ribbon all have independent creases.
internal sealed partial class ExploreWalker
{
    const string Edge = "202941", Jade = "189f91", Shade = "146776", Poppy = "ed5031";
    const string Wheat = "ffcc63", Ivory = "fff4cf", Clay = "983931", LeafTip = "b6db51";
    static readonly Vector3 Hook = V(.586f, .462f, -.082f);
    static readonly Vector3 Wick = V(0, -.297f);

    void FoldCoat()
    {
        var p = paper;
        for (int i = 0; i < 2; ++i)
        {
            p.Sleeve(Ivory, Wheat, V(), V(0,.19f), .047f, .056f);
            gaiters[i] = p.Bind(root, "Pleated gaiter");
            p.Sleeve(Edge, Blue, V(0,.012f,-.026f), V(0,.084f,-.026f), .074f, .063f, 1.41f);
            p.Sleeve(Clay, Poppy, V(0,.062f,-.03f), V(0,.094f,-.03f), .074f, .057f, 1.36f);
            boots[i] = p.Bind(root, "Folded shoe");
        }

        p.Sleeve(Edge, Shade, V(0,-.173f), V(0,-.129f), .213f, .212f, .82f);
        p.Sleeve(Wheat, Orange, V(0,-.148f), V(0,-.117f), .221f, .215f, .82f);
        p.Sleeve(Jade, Shade, V(0,-.125f), V(0,.135f), .224f, .128f, .85f);
        p.Fold("68c9b2", V(-.012f,-.113f,-.19f), V(-.11f,.1f,-.107f), V(.117f,.1f,-.107f));
        p.Fold("187787", V(-.04f,-.119f,-.192f), V(.113f,.104f,-.117f), V(.14f,-.11f,-.155f));
        p.Rod(Wheat, V(-.041f,-.124f,-.198f), V(.102f,.089f,-.136f), .009f);
        coat = p.Bind(root, "Jade overcoat");
        p.Sleeve(Clay, Poppy, V(0,.081f), V(0,.18f), .202f, .187f);
        p.Sleeve(Poppy, "ff8243", V(0,.118f), V(0,.167f), .217f, .203f);
        p.Oval(Wheat, 0, .068f, -.199f, .046f, .046f, 8);
        p.Oval(Clay, 0, .068f, -.204f, .019f, .019f, 8);
        for (int side = -1; side <= 1; side += 2)
        {
            var knot = V(0,.088f,.229f);
            var crease = V(.133f*side,.085f,.209f);
            p.Fold(Poppy, knot, V(.114f*side,.135f,.205f), crease);
            p.Fold("ff813d", knot, crease, V(.118f*side,.026f,.215f));
            p.Fold(Clay, knot, V(.041f*side,.074f,.206f),
                V(.097f*side,-.072f,.204f), V(.045f*side,-.045f,.221f));
        }
        p.Oval(Wheat, 0, .086f, .232f, .034f, .033f, 8);
        collar = p.Bind(coat, "Folded scarf");

        p.Fold(Clay, V(0,0), V(-.054f,.06f), V(-.279f,.028f,.095f), V(-.211f,-.081f,.106f));
        p.Fold(Poppy, V(0,0,-.004f), V(-.054f,.066f,-.005f), V(-.33f,.078f,.105f), V(-.235f,-.007f,.1f));
        p.Fold(Wheat,V(-.23f,.071f,.056f),V(-.264f,.075f,.073f),V(-.205f,-.012f,.071f),V(-.181f,-.008f,.056f));
        ribbon = p.Bind(coat, "Book ribbon", V(-.13f,.139f,.045f));
        p.Sleeve(Shade, Jade, V(), V(-.105f,-.124f,-.056f), .058f, .08f);
        p.Sleeve(Wheat, Ivory, V(-.101f,-.122f,-.058f), V(-.121f,-.183f,-.095f), .059f, .043f);
        freeArm = p.Bind(coat, "Loose sleeve", V(-.14f,.059f));
    }

    static readonly Vector3[] crown = {
        V(-.145f,.178f,-.018f), V(.179f,.203f,-.021f),
        V(-.023f,.151f,-.059f), V(.065f,.195f,-.076f),
        V(-.112f,.087f,.01f), V(.139f,.098f,.026f)
    };

    void FoldHood()
    {
        var p = paper;
        p.Sleeve(Shade, Jade, V(0,0,-.101f), V(0,0,.082f), .323f, .282f, .86f, 16);
        p.Sleeve(Shade, "174c62", V(0,0,.082f), V(0,0,.153f), .282f, .158f, .86f, 16);
        // A fan-folded ginkgo sits on the back seam of the hood.
        var stem = V(0,-.042f,.176f);
        p.Rod(Wheat, stem, V(.016f,-.102f,.159f), .009f);
        for (int side = -1; side <= 1; side += 2)
        {
            var peak = V(.042f*side,.097f,.16f);
            var ridge = V(.107f*side,.061f,.179f);
            var end = V(.133f*side,.011f,.158f);
            p.Fold(Wheat, stem, V(0,.052f,.171f), peak);
            p.Fold(Ivory, stem, peak, ridge);
            p.Fold("ffae41", stem, ridge, end);
            p.Fold(Wheat, stem, end, V(.096f*side,-.029f,.167f));
        }
        p.Oval(Edge, 0, 0, -.106f, .328f, .284f, 20);
        p.Oval(Jade, 0, .007f, -.109f, .307f, .264f, 20);
        p.Oval(Shade, 0, -.012f, -.113f, .289f, .237f, 20);
        p.Oval(Wheat, 0, -.019f, -.117f, .275f, .218f, 20);
        p.Oval(Ivory, 0, -.005f, -.123f, .27f, .21f, 20);
        p.Fold("ffe2a4", V(0,.197f,-.126f), V(.106f,.18f,-.126f), V(.049f,.113f,-.126f));
        p.Fold("fabc59", V(0,.197f,-.127f), V(.049f,.113f,-.127f), V(-.035f,.139f,-.127f));
        for (int side = -1; side <= 1; side += 2)
        {
            p.Oval("f98164", .181f * side, -.064f, -.128f, .051f, .028f, 10);
            p.Rod(Clay, V(.046f * side,-.048f,-.134f), V(.019f * side,-.071f,-.134f), .009f);
        }
        p.Rod(Clay, V(-.02f,-.071f,-.134f), V(.02f,-.071f,-.134f), .009f);
        hood = p.Bind(coat, "Rice paper hood", V(0,.345f,.016f));

        for (int side = -1; side <= 1; side += 2)
        {
            float x = .109f * side;
            p.Oval(Edge, x, 0, 0, .034f, .047f, 12);
            p.Oval(Cream, x - .01f, .016f, -.004f, .011f, .013f, 8);
        }
        eyes = p.Bind(hood, "Ink eyes", V(0,.012f,-.134f));

        p.Rod(Shade, V(), V(.019f,.111f), .014f);
        var a = V(.012f,.077f);
        p.Fold("6ebc51", a, crown[2], crown[0]);
        p.Fold("20855f", a, crown[0], crown[4]);
        p.Fold(LeafTip, a, crown[3], crown[1]);
        p.Fold("70af38", a, crown[1], crown[5]);
        sprout = p.Bind(hood, "Two folded leaves", V(.005f,.246f));
    }

    void FoldLantern()
    {
        var p = paper;
        var grip = V(.187f,.046f,-.074f);
        p.Sleeve(Shade, Jade, V(), grip * .86f, .061f, .078f);
        p.Sleeve(Ivory, Wheat, grip + V(0,-.044f), grip + V(0,.057f), .056f, .06f);
        p.Oval(Ivory, grip.x, grip.y, -.137f, .055f, .055f);
        rightSleeve = p.Bind(coat, "Lantern sleeve", V(.137f,.056f,-.037f));
        p.Rod(Edge, V(.087f,-.049f,-.068f), Hook, .026f);
        p.Rod(Wheat, V(.23f,.077f,-.096f), Hook + V(0,0,-.021f), .011f);
        p.Oval(Poppy, Hook.x, Hook.y, -.115f, .041f, .038f, 8);
        staff = p.Bind(coat, "Bamboo handle", V(.137f,.056f,-.037f));

        var link = V(0,.082f);
        for (int side = -1; side <= 1; side += 2)
        {
            Vector3 loop = V(side * .105f,-.016f);
            p.Rod(Edge, link, loop, .014f);
            p.Rod(Edge, loop, V(side * .102f,-.172f), .014f);
            var rib = V(.093f * side,-.297f,-.121f);
            p.Rod(Clay, V(.071f * side,-.211f,-.098f), rib, .009f);
            p.Rod(Clay, rib, V(.071f * side,-.412f,-.098f), .009f);
        }
        p.Sleeve(Clay, Poppy, V(0,-.203f), V(0,-.149f), .154f, .085f, .9f);
        p.Sleeve(Edge, Clay, V(0,-.222f), V(0,-.193f), .153f, .151f, .9f);
        p.Sleeve(Poppy, Clay, V(0,-.451f), V(0,-.398f), .087f, .143f, .9f);
        p.Sleeve(Wheat, Orange, V(0,-.418f), V(0,-.394f), .145f, .141f, .91f);
        cage = Group(staff, title: "Hanging lantern");
        cage.localPosition = Hook;
        cage.localScale = V(1.17f, 1.04f, 1.15f);
        var ribs = p.Bind(cage, "Suspension and rims", -link);
        p.Sleeve(Wheat, Orange, V(0,-.105f), V(), .122f, .162f, .85f);
        p.Sleeve("fff5b3", Gold, V(), V(0,.094f), .162f, .121f, .85f);
        p.Oval(Cream, 0, 0, -.14f, .046f, .064f, 6);
        flame = p.Bind(ribs, "Folded amber lantern", Wick, .73f);
        p.Rod(Edge, V(), V(0,-.062f), .012f);
        p.Sleeve(Poppy, "fe7737", V(0,-.143f), V(0,-.049f), .043f, .016f);
        p.Oval(Wheat, 0, -.046f, -.022f, .029f, .026f, 8);
        tassel = p.Bind(ribs, "Silk knot", V(0,-.442f));
    }
}
