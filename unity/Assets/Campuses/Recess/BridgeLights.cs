using System;

// Every tile has exactly two terminals. A path entering from the west is
// unambiguous, even when it leaves the original cut line for a shorter route.
internal sealed class BridgeLights : RecessRound
{
    internal const int North=1, East=2, South=4, West=8;
    internal int Columns => Index+3;
    internal int Rows => Index==0 ? 2 : 3;
    internal int Size => Rows*Columns;
    internal readonly int[] Tiles=new int[15];
    readonly int[] path=new int[15];
    internal int Live { get; private set; }
    internal int Entry { get; private set; }
    internal int Exit { get; private set; }
    internal int Turns { get; private set; }
    internal int Budget { get; private set; }
    internal int Helps { get; private set; }
    internal int Last { get; private set; }
    internal float Spark { get; private set; }
    internal int Points => Math.Max(150,(Index==2 ? 400 : 300)-
        10*Math.Max(0,Turns-Budget)-40*Helps);

    internal BridgeLights(Random random) : base(random,3) => Prepare();
    internal static int Spin(int shape) => ((shape<<1)&15)|(shape>>3);
    internal bool Powered(int id) => (Live & (1<<id))!=0;

    protected override void Prepare()
    {
        Array.Clear(path,0,path.Length);
        int row=Entry=random.Next(Rows);
        // Cut a continuous line through the columns, turning between rows.
        // The extra, unconnected pieces do not restrict the solution.
        for (int x=0;x<Columns;x++)
        {
            path[row*Columns+x]|=West;
            int to=row;
            if (Index==0 ? x==1 : x==1 || x==Columns-2 || random.Next(3)!=0)
                to=(row+random.Next(1,Rows))%Rows;
            while (row!=to)
            {
                bool down=row<to;
                path[row*Columns+x]|=down?South:North;
                row+=down ? 1 : -1;
                path[row*Columns+x]|=down?North:South;
            }
            path[row*Columns+x]|=East;
        }
        Exit=row;
        Turns=Helps=0;
        Last=-1;
        Spark=0;
        Budget=Index==0 ? 1 : 3;
        for (int i=0;i<Size;i++)
        {
            int shape=path[i];
            if (shape==0)
            {
                shape=random.Next(3)==0 ? East|West : North|East;
                for (int k=random.Next(4);k>0;k--) shape=Spin(shape);
            }
            else
            {
                int cycle=Spin(Spin(shape))==shape ? 2 : 4;
                int cost=Index==0 ? (i%Columns==1 ? 1 : 0) : random.Next(cycle);
                Budget+=cost;
                for (int j=cost;j<cycle;j++) shape=Spin(shape);
            }
            Tiles[i]=shape;
        }
        // Keep the first column disconnected if an accidental alternate path
        // made the shuffle a solved board. Rotation preserves solvability.
        if (Trace())
        {
            int id=Entry*Columns;
            do { Tiles[id]=Spin(Tiles[id]); Budget++; } while ((Tiles[id]&West)!=0);
            Budget+=2;
            Trace();
        }
    }

    internal bool Trace()
    {
        int x=0,y=Entry,from=West;
        Live=0;
        while (x>=0 && x<Columns && y>=0 && y<Rows)
        {
            int id=y*Columns+x, ports=Tiles[id];
            if (Powered(id) || (ports&from)==0) return false;
            Live|=1<<id;
            switch (ports^from)
            {
                case North: y--; from=South; break;
                case East: x++; from=West; break;
                case South: y++; from=North; break;
                case West: x--; from=East; break;
                default: return false;
            }
        }
        return x==Columns && y==Exit;
    }

    protected override void Step(float dt) => Spark=Math.Max(0,Spark-dt);
    internal void Rotate(int id)
    {
        if (!Ready || (uint)id>=Size) return;
        Tiles[id]=Spin(Tiles[id]);
        Turns++;
        Check(id);
    }
    internal void Help()
    {
        if (!Ready) return;
        for (int x=0;x<Columns;x++)
        for (int y=0;y<Rows;y++)
        {
            int id=y*Columns+x;
            if (path[id]==0 || path[id]==Tiles[id]) continue;
            Tiles[id]=path[id];
            Helps++;
            Check(id);
            return;
        }
    }
    void Check(int id)
    {
        Last=id;
        Spark=.43f;
        if (Trace()) Collect(Points);
        else Play?.Invoke(RecessCue.Press);
    }
}
