using System;
using System.IO;
using UnityEngine;
using UnityEngine.InputSystem;
using static UnityEngine.Mathf;
using Site=CampusSheet.Site;
using Random=System.Random;

// The service pack owns the venue. These optional games require no new scene
// references, network service, global student flags or existing quest records.
internal sealed partial class RecessGame
{
    internal enum Game { Tea, Boat, Echo, Bridge }
    internal enum Action { Stay, Close, Go }
    internal enum Page { Invite, Play, Break, Result }
    internal sealed class Card
    {
        internal readonly Game game;
        internal readonly string scene,site,school,name,caption,rule,tip,reward;
        internal readonly Color ink;
        internal Card(Game game,string scene,string site,string school,string name,string caption,
            string rule,string tip,string reward,string dye)
        {
            this.game=game; this.scene=scene; this.site=site; this.school=school; this.name=name;
            this.caption=caption; this.rule=rule; this.tip=tip; this.reward=reward; ink=Paper.Dye(dye);
        }
        internal RecessRound Deal(Random rng) => game switch {
            Game.Tea=>new TeaOrders(rng), Game.Boat=>new LakeRun(rng),
            Game.Echo=>new HallEcho(rng), _=>new BridgeLights(rng)
        };
    }
    internal static readonly Card[] Cards={
        new(Game.Tea,"GdufeGz","FirstMeal","广财 · 广州","榴园早茶档","五张小票，给赶早八的同学配点心。",
            "照小票选够款数，凑准总价再出餐。","每款限一份。再点一次可以撤下。","第一笼虾饺，给替你占座的那个人。","a73926"),
        new(Game.Boat,"GdufeFs","Pier","广财 · 佛山","涟湖拾灯","书岛亮灯了，划一程纸舟回去吧。",
            "点击水道切换航线，接住二十盏荷灯。","每盏加 50 分，撞到礁石扣 20 分。","涟湖的晚风，把一船倒影送回书岛。","106660"),
        new(Game.Echo,"ScutDxc","Music","华工 · 大学城","音乐厅回声","散场前，和舞台上的灯光合一次拍。",
            "先看哪几盏灯亮，再照顺序轻敲琴键。","不用跟拍。关掉声音也能玩。","你敲完最后一下，二楼传来一声回应。","794069"),
        new(Game.Bridge,"ScutGzic","CoreBridge","华工 · 广州国际","廊桥点灯","夜色落在湖面上，桥那边还暗着。",
            "点击方块旋转灯线，从左接到右。","接通一条路就好，多余的线可以留着。","最后一盏灯亮起，两岸终于连成一线。","294e8d")
    };

    [Serializable]
    internal sealed class Record
    {
        public int best,rounds;
        public bool onsite;
        bool unreadable;
        internal static Record Read(string key)
        {
            try
            {
                var raw=LocalRecords.GetString(key);
                if (string.IsNullOrEmpty(raw)) return new Record();
                var r=JsonUtility.FromJson<Record>(raw);
                if (r!=null && r.best is >=0 and <=1000 && r.rounds>=0) return r;
            }
            catch (Exception e) when (e is ArgumentException or IOException or UnauthorizedAccessException)
            { Debug.LogWarning("Recess record unavailable: "+e.Message); }
            return new Record { unreadable=true };
        }
        internal bool Post(string key,int value,bool here)
        {
            if (unreadable) return false;
            var next=new Record { best=Max(best,value),rounds=rounds<int.MaxValue?rounds+1:rounds,onsite=onsite||here };
            try
            {
                LocalRecords.SetString(key,JsonUtility.ToJson(next));
                LocalRecords.Save();
                best=next.best; rounds=next.rounds; onsite=next.onsite;
                return true;
            }
            catch (PlayerPrefsException e)
            {
                Debug.LogWarning("Recess result not saved: "+e.Message);
                return false;
            }
        }
    }
    internal static string RecordKey(string campus) => LocalRecords.Prefix+"Foldbook."+campus+".Recess.1";
    internal readonly Card card;
    internal readonly Site Venue;
    internal readonly Record record;
    readonly ExploreJournal ui;
    readonly VisitSound sound;
    readonly Random random=new();
    readonly string saveKey;
    internal Page State {get;private set;}
    internal RecessRound Round {get;private set;}
    bool here,newBest,failed;
    int focus;
    float clock;
    internal static RecessGame Bind(CampusSheet sheet,ExploreJournal ui,VisitSound sound)
    {
        if (CampusDoor.Mode!=CampusMode.Explore) return null;
        var c=Array.Find(Cards,item=>item.scene==sheet.name);
        if (c==null) return null;
        var place=Array.Find(sheet.sites,item=>item.id==c.site);
        return place==null ? null : new RecessGame(c,place,ui,sound);
    }
    RecessGame(Card card,Site venue,ExploreJournal ui,VisitSound sound)
    {
        this.card=card; Venue=venue; this.ui=ui; this.sound=sound;
        saveKey=RecordKey(card.scene);
        record=Record.Read(saveKey);
        LoadArt();
    }
    static bool ShortcutPressed(Keyboard keys) => keys!=null && keys.digit8Key.wasPressedThisFrame &&
        !keys.leftAltKey.isPressed && !keys.rightAltKey.isPressed && !keys.ctrlKey.isPressed && !keys.shiftKey.isPressed;
    internal bool Requested(Keyboard keys,Mouse mouse) =>
        ShortcutPressed(keys) ||
        mouse!=null && mouse.leftButton.wasPressedThisFrame && (ui.Over(Tag) || pin.width>0 && ui.Over(pin));
    internal void Open(bool onsite)
    {
        here=onsite;
        State=Page.Invite;
        Round=null;
        clock=0;
        pin=default;
    }
    void Start()
    {
        Round=card.Deal(random);
        Round.Play=Effect;
        focus=0;
        State=Page.Play;
        sound.Fold();
        clock=0;
    }
    void Effect(RecessCue cue)
    {
        switch (cue)
        {
            case RecessCue.Press: sound.Step(true); break;
            case RecessCue.Miss: sound.Land(); break;
            case RecessCue.Good: sound.Pick(false); break;
            default: sound.Chime(cue-RecessCue.Bell1); break;
        }
    }
    internal void Pause()
    {
        if (State==Page.Play) State=Page.Break;
    }
    static bool Press(Keyboard k,Key key) => k!=null && k[key].wasPressedThisFrame;
    static bool Number(Keyboard keys,int i) => Press(keys,Key.Digit1+i);
    internal Action Input(Keyboard k,float dt)
    {
        bool back=Press(k,Key.Escape) || ShortcutPressed(k);
        bool accept=Press(k,Key.Enter) || Press(k,Key.NumpadEnter) || Press(k,Key.Space) || Press(k,Key.E);
        if (State!=Page.Break) clock+=dt;
        switch (State)
        {
            case Page.Invite:
            case Page.Result:
                if (back || ui.Hit(Close)) return Action.Close;
                if (!here && (ui.Hit(Go) || Press(k,Key.F))) return Action.Go;
                if (accept || ui.Hit(Begin)) Start();
                break;
            case Page.Break:
                if (ui.Hit(Leave) || Press(k,Key.Q)) return Action.Close;
                if (back || accept || ui.Hit(Continue)) { State=Page.Play; sound.Turn(); }
                else if (ui.Hit(Restart) || Press(k,Key.R)) Start();
                break;
            case Page.Play:
                if (back || ui.Hit(PauseTag)) { Pause(); sound.Turn(); break; }
                if (Round.Ready) Controls(k,accept);
                int old=Round.Index;
                Round.Tick(dt);
                if (Round.Index!=old) focus=0;
                if (Round.Done)
                {
                    State=Page.Result;
                    newBest=record.rounds==0 || record.best<Round.Score;
                    failed=!record.Post(saveKey,Round.Score,here);
                    sound.Pick(true);
                    clock=0;
                }
                break;
        }
        return Action.Stay;
    }

    void Controls(Keyboard k,bool accept)
    {
        int dx=(Press(k,Key.D)||Press(k,Key.RightArrow)?1:0)-(Press(k,Key.A)||Press(k,Key.LeftArrow)?1:0);
        bool help=Press(k,Key.H) || ui.Hit(Help);
        switch (Round)
        {
            case TeaOrders tea:
                if (help) { tea.Help(); return; }
                for (int i=0;i<5;i++)
                    if (Number(k,i) || ui.Hit(Dish(i))) { tea.Toggle(i); return; }
                if (accept || ui.Hit(Serve)) tea.Serve();
                break;
            case LakeRun lake:
                if (dx!=0) lake.Steer(lake.Lane+dx);
                for (int i=0;i<4;i++)
                    if (Number(k,i) || ui.Hit(Lane(i)) || ui.Held && Water.Contains(ui.Press) && Lane(i).Contains(ui.Cursor))
                        lake.Steer(i);
                break;
            case HallEcho echo:
                if (help) { echo.Replay(); return; }
                for (int i=0;i<4;i++)
                    if (Number(k,i) || Press(k,PadKeys[i]) || ui.Hit(Pad(i))) { echo.Echo(i); return; }
                break;
            case BridgeLights bridge:
                if (help) { bridge.Help(); return; }
                int dy=(Press(k,Key.S)||Press(k,Key.DownArrow)?1:0)-(Press(k,Key.W)||Press(k,Key.UpArrow)?1:0);
                int cols=bridge.Columns;
                focus=Clamp(focus/cols+dy,0,bridge.Rows-1)*cols+Clamp(focus%cols+dx,0,cols-1);
                for (int i=0;i<bridge.Size;i++)
                    if (ui.Hit(Tile(bridge,i))) { bridge.Rotate(focus=i); return; }
                if (accept) bridge.Rotate(focus);
                break;
        }
    }
}
