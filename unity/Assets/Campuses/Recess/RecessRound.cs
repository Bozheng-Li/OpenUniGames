using System;

// Round state is independent of the camera, the exploration clock and the save file.
// A paused table simply stops advancing. Only a finished round can post a score.
internal enum RecessCue { Press, Miss, Good, Bell1, Bell2, Bell3, Bell4 }

internal abstract class RecessRound
{
    protected readonly Random random;
    internal readonly int Count;
    internal int Index { get; private set; }
    internal int Score { get; private protected set; }
    internal bool Done => Index==Count;
    internal bool Ready => !Done && Hold<=0;
    internal float Hold { get; private set; }
    internal Action<RecessCue> Play;

    protected RecessRound(Random random,int count)
    {
        this.random=random;
        Count=count;
    }

    protected abstract void Prepare();
    protected virtual void Step(float dt) { }
    protected void Collect(int points)
    {
        Score+=points;
        Hold=.83f;
        if (points>0) Play?.Invoke(RecessCue.Good);
    }

    internal void Tick(float dt)
    {
        if (Done || dt<=0) return;
        if (Hold<=0) { Step(dt); return; }
        Hold=Math.Max(0,Hold-dt);
        if (Hold==0 && ++Index<Count) Prepare();
    }
}

internal sealed class TeaOrders : RecessRound
{
    internal static readonly int[] Prices={6,4,3,5,2};
    internal int Amount { get; private set; }
    internal int Items { get; private set; }
    internal int Required { get; private set; }
    internal int Tray { get; private set; }
    internal int Hint { get; private set; }
    internal int Due { get; private set; }
    internal int Total => Sum(Tray);
    internal int Portions => Bits(Tray);
    internal bool Missing => Required>=0 && (Tray & (1<<Required))==0;
    internal bool Checked { get; private set; }
    int lastAmount,solution;

    internal TeaOrders(Random random) : base(random,5) => Prepare();

    static int Bits(int mask)
    {
        int count=0;
        for (;mask!=0;mask&=mask-1) ++count;
        return count;
    }
    static int Sum(int mask)
    {
        int sum=0;
        for (int i=0;i<Prices.Length;i++)
            if ((mask & (1<<i))!=0) sum+=Prices[i];
        return sum;
    }

    protected override void Prepare()
    {
        Items=Index<2 ? 2 : 3;
        // Draw a real basket first. The player can serve ANY valid combination.
        int choices=0;
        for (int mask=1;mask<32;mask++)
            if (Bits(mask)==Items && Sum(mask)!=Amount && Sum(mask)!=lastAmount &&
                random.Next(++choices)==0) solution=mask;
        lastAmount=Amount;
        Amount=Sum(solution);
        Required=-1;
        if (Index>=3)
        {
            int pick=random.Next(Items);
            for (int i=0;i<Prices.Length;i++)
                if ((solution & (1<<i))!=0 && pick--==0) Required=i;
        }
        Checked=false;
        Tray=Hint=0;
        Due=200;
    }

    internal void Toggle(int dish)
    {
        if (!Ready || (uint)dish>=Prices.Length) return;
        Tray^=1<<dish;
        Checked=false;
        Play?.Invoke(RecessCue.Press);
    }

    internal void Help()
    {
        if (!Ready || Hint!=0) return;
        Hint=solution;
        Due=100;
        Play?.Invoke(RecessCue.Press);
    }

    internal void Serve()
    {
        if (!Ready || Checked) return;
        if (Portions==Items && Total==Amount && !Missing) { Collect(Due); return; }
        Checked=true;
        Due=Math.Max(100,Due-30);
        Play?.Invoke(RecessCue.Miss);
    }
}

internal sealed class LakeRun : RecessRound
{
    internal const int Lanes=4, Lights=20;
    internal readonly int[] Lantern=new int[Lights], Rock=new int[Lights];
    internal readonly float[] Crossing=new float[Lights];
    internal float Elapsed { get; private set; }
    internal int Lane { get; private set; }=1;
    internal float Boat { get; private set; }=1;
    internal int Passed { get; private set; }
    internal int Collected { get; private set; }
    internal int Chain { get; private set; }
    internal int Longest { get; private set; }
    internal int Change { get; private set; }
    internal float Flash { get; private set; }
    internal float Duration => Crossing[^1];

    internal LakeRun(Random random) : base(random,1) => Prepare();
    protected override void Prepare()
    {
        // At most two lanes per gate. The slowest full crossing takes .6 s,
        // while even the last pair of gates is separated by over a second.
        int previous=1;
        float at=2.4f;
        for (int i=0;i<Lights;i++)
        {
            int lane=previous;
            if (i>0)
            {
                int step=i<6 ? 1 : 2;
                int first=Math.Max(previous-step,0),last=Math.Min(previous+step,Lanes-1);
                lane=random.Next(first,last);
                if (lane>=previous) lane++;
            }
            Lantern[i]=lane;
            Rock[i]=i<3 || i%4==0 ? -1 : (lane+random.Next(1,Lanes))%Lanes;
            previous=lane;
            Crossing[i]=at;
            at+=1.64f-.031f*i;
        }
    }
    internal void Steer(int lane)
    {
        if (Ready) Lane=Math.Clamp(lane,0,Lanes-1);
    }

    protected override void Step(float dt)
    {
        float end=Math.Min(Elapsed+dt,Duration);
        // Resolve each crossing at its exact time, even on a long frame.
        while (Elapsed<end)
        {
            float next=Math.Min(end,Crossing[Passed]), step=next-Elapsed;
            Boat+=Math.Clamp(Lane-Boat,-5*step,5*step);
            Elapsed=next;
            Flash=Math.Max(0,Flash-step);
            if (Elapsed<Crossing[Passed]) break;
            if (Math.Abs(Lantern[Passed]-Boat)<.48f)
            {
                Collected++;
                Longest=Math.Max(Longest,++Chain);
                Change=50;
                Play?.Invoke(RecessCue.Good);
            }
            else
            {
                Chain=0;
                bool bump=Math.Abs(Rock[Passed]-Boat)<.42f;
                Change=bump ? -Math.Min(Score,20) : 0;
                if (bump) Play?.Invoke(RecessCue.Miss);
            }
            Score+=Change;
            Flash=.66f;
            if (++Passed==Lights) { Collect(0); break; }
        }
    }
}

internal sealed class HallEcho : RecessRound
{
    internal const int Keys=4;
    internal readonly int[] Pattern=new int[7];
    internal int Length => Index+3;
    internal int Played { get; private set; }
    internal int Light { get; private set; }
    internal int Attempts { get; private set; }
    internal bool Showing { get; private set; }
    internal bool Missed { get; private set; }
    internal int Guidance => Ready && !Showing && Attempts>=2 ? Pattern[Played] : -1;
    internal int Points => Math.Max(100,200-40*Attempts);
    internal int Beat { get; private set; }
    float wait;
    internal HallEcho(Random random) : base(random,5) => Prepare();
    protected override void Prepare()
    {
        // Short, independent visual memory drills. No score, recorded tune or beat matching.
        for (int i=0;i<Length;i++)
            Pattern[i]=i==0 ? random.Next(Keys) : (Pattern[i-1]+random.Next(1,Keys))%Keys;
        Attempts=0;
        Start(false);
    }
    void Start(bool miss)
    {
        Played=0;
        Beat=Light=-1;
        Showing=true;
        Missed=miss;
        wait=miss ? 1.1f : .55f;
    }
    void Ring(int key)
    {
        Light=key;
        Play?.Invoke(RecessCue.Bell1+key);
    }
    protected override void Step(float dt)
    {
        wait-=dt;
        if (!Showing) { if (wait<=0) Light=-1; return; }
        if (wait<=0)
        {
            Missed=false;
            if (++Beat==Length)
            {
                Showing=false;
                Light=-1;
                return;
            }
            Ring(Pattern[Beat]);
            wait+=.73f-.028f*Index;
        }
        else if (wait<.15f) Light=-1;
    }
    internal void Replay()
    {
        if (!Ready || Showing) return;
        Attempts++;
        Start(false);
    }
    internal void Echo(int key)
    {
        if (!Ready || Showing || (uint)key>=Keys) return;
        if (Pattern[Played]!=key)
        {
            Attempts++;
            Start(true);
            Play?.Invoke(RecessCue.Miss);
            return;
        }
        Ring(key);
        wait=.23f;
        if (++Played==Length) Collect(Points);
    }
}
