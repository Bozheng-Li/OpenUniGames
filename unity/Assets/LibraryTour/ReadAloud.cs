using static Paper;

// Apply the isolated voice envelope after Yeye's original facial animation.
// Expressions, blinks and the scarf continue to belong to the game.
public sealed partial class Yeye
{
    internal void ReadAloud(float energy)
    {
        if (energy<.006f) return;
        mouth.localScale=V(1-.12f*energy,1+.33f*energy,1);
        lip.localScale=V(1+.22f*energy,1+energy*2.34f,1);
    }
}
