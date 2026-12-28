#if UNITY_EDITOR || CAMPUS_PLAYTEST || RECESS_CHECKS
using System;
using System.IO;

// These checks play by the public rules. Neither the original basket nor the
// cut path of a shuffled board is used by the two independent solvers.
internal static class RecessChecks
{
    internal static void Require(bool value,string message)
    {
        if (!value) throw new InvalidDataException("Recess / "+message);
    }
    internal static int Basket(TeaOrders t)
    {
        for (int mask=1;mask<32;mask++)
        {
            if (t.Required>=0 && (mask&(1<<t.Required))==0) continue;
            int count=0,total=0;
            for (int i=0;i<5;i++)
                if ((mask&(1<<i))!=0) { count++; total+=TeaOrders.Prices[i]; }
            if (count==t.Items && total==t.Amount) return mask;
        }
        return 0;
    }
    internal static int[] Route(BridgeLights b)
    {
        var answer=new int[b.Size];
        var turn=new int[b.Size];
        int best=int.MaxValue;
        void Search(int x,int y,int input,int visited,int used)
        {
            if (used>=best) return;
            if (x==b.Columns && y==b.Exit)
            {
                best=used;
                Array.Copy(turn,answer,b.Size);
                return;
            }
            if (x<0 || x>=b.Columns || y<0 || y>=b.Rows) return;
            int id=x+y*b.Columns;
            if ((visited&(1<<id))!=0) return;
            visited|=1<<id;
            int shape=b.Tiles[id];
            for (int i=0;i<4;i++)
            {
                turn[id]=i;
                if ((shape&input)!=0)
                {
                    int exit=shape-input;
                    Search(x+(exit==2?1:exit==8?-1:0),y+(exit==4?1:exit==1?-1:0),
                        exit>2?exit/4:exit*4,visited,used+i);
                }
                shape=(shape*2)%16+shape/8;
                if (shape==b.Tiles[id]) break;
            }
            turn[id]=0;
        }
        Search(0,b.Entry,8,0,0);
        Require(best>0 && best<=b.Budget,"impossible bridge or already lit");
        return answer;
    }
    static void Finish(RecessRound round,int points)
    {
        Require(round.Done && round.Score==points,"score / "+round.GetType().Name+" "+round.Score);
        round.Tick(90);
        Require(round.Done && round.Score==points,"final score changed");
    }
    internal static void Run(int seeds)
    {
        for (int seed=0;seed<seeds;seed++)
        {
            var rng=new Random(seed);
            var t=new TeaOrders(rng);
            for (int n=0;n<5;n++)
            {
                int mask=Basket(t);
                Require(t.Ready && mask!=0 && t.Index==n,"unservable order");
                for (int j=0;j<5;j++) if ((mask&(1<<j))!=0) t.Toggle(j);
                t.Serve(); t.Serve(); t.Toggle(0);
                Require(!t.Ready && t.Tray==mask,"tea double counted");
                t.Tick(1);
            }
            Finish(t,1000);
            t=new TeaOrders(rng);
            t.Serve(); t.Serve(); Require(t.Due==170,"wrong order penalty");
            t.Help(); t.Help();
            for (int j=0;j<5;j++) if ((t.Hint&(1<<j))!=0) t.Toggle(j);
            t.Serve(); Require(t.Score==100,"tea hint");

            var boat=new LakeRun(rng);
            int sounds=0;
            boat.Play=cue=>{ if (cue==RecessCue.Good) sounds++; };
            float dt=seed%3==0?.1f:seed%3==1 ? 1/30f : 1/144f;
            for (int i=0;i<36/dt && !boat.Done;i++)
            {
                if (boat.Ready) boat.Steer(boat.Lantern[boat.Passed]);
                boat.Tick(dt);
                Require(boat.Boat>=0 && boat.Boat<=3,"lane boundary");
            }
            Require(boat.Longest==20 && boat.Duration<31 && sounds==20,"boat cadence");
            Finish(boat,1000);
            boat=new LakeRun(rng);
            boat.Steer(-3); boat.Tick(60); boat.Tick(1);
            Require(boat.Done && boat.Lane==0 && boat.Score is >=0 and <1000,"missed lanterns or long frame");

            var e=new HallEcho(rng);
            for (int n=0;n<5;n++)
            {
                e.Echo(2);
                Require(e.Showing && e.Played==0,"premature echo");
                for (int j=0;e.Showing && j<100;j++) e.Tick(.1f);
                Require(!e.Showing && e.Length==n+3,"echo demonstration");
                for (int i=0;i<e.Length;i++) e.Echo(e.Pattern[i]);
                e.Tick(1);
            }
            Finish(e,1000);
            e=new HallEcho(rng);
            for (int j=0;j<70;j++) e.Tick(.1f);
            e.Echo((e.Pattern[0]+1)%4);
            Require(e.Played==0 && e.Missed && e.Showing && e.Attempts==1,"incorrect echo");
            for (int j=0;j<70;j++) e.Tick(.1f);
            e.Replay();
            for (int j=0;j<70;j++) e.Tick(.1f);
            Require(e.Guidance==e.Pattern[0],"echo assistance");

            var b=new BridgeLights(rng);
            for (int n=0;n<3;n++)
            {
                Require(b.Ready && b.Index==n && !b.Trace(),"board reset");
                var moves=Route(b);
                for (int id=0;id<b.Size;id++)
                    for (int k=0;k<moves[id];k++) b.Rotate(id);
                Require(b.Trace() && !b.Ready,"incomplete route");
                b.Tick(1);
            }
            Finish(b,1000);
            b=new BridgeLights(rng);
            for (int n=0;n<3;n++)
            {
                for (int k=0;k<10;k++) b.Rotate(rng.Next(b.Size));
                for (int j=0;j<b.Size && b.Ready;j++) b.Help();
                Require(!b.Ready && b.Trace(),"bridge assistance");
                b.Tick(1);
            }
            Require(b.Done && b.Score is >=450 and <=1000,"bridge score floor");
        }
    }
}
#endif
