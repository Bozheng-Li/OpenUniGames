using System;
using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.InputSystem.EnhancedTouch;
using UnityEngine.InputSystem.LowLevel;
using UnityEngine.SceneManagement;
using FingerTouch=UnityEngine.InputSystem.EnhancedTouch.Touch;
using Phase=UnityEngine.InputSystem.TouchPhase;

// Touch input enters the same action paths as physical keys and pointer drags.
// Contacts keep their role until release. Moving across a button cannot press it.
[DefaultExecutionOrder(-22500)]
internal sealed class TouchDeck : MonoBehaviour
{
    enum Role { None, Stick, Orbit, Zoom, Button, Pointer }
    struct Contact
    {
        internal int id;
        internal Role role;
        internal Key key;
        internal Vector2 start;
        internal bool moved;
        internal float at;
    }

    static TouchDeck active;
    internal static bool Enabled=>active;
    internal static Keyboard Keys=>active?active.keys:Keyboard.current;
    internal static Mouse Pointer=>active?active.pointer:Mouse.current;
    internal static Vector2 Motion=>active?new Vector2(active.axis.x,-active.axis.y):Vector2.zero;

    readonly Contact[] contacts=new Contact[16];
    TouchText settings;
    TouchPad pad;
    Keyboard keys;
    Mouse pointer;
    ExploreJournal ui;
    TouchFrame state;
    Vector2 origin,axis,press,release,screenPoint;
    bool stick,running,tapped;
    float pinchDistance,orbitTapTime=-1;
    Vector2 orbitTapPoint;
    Rect lastScreen;
    Scene scene;
    Letter story;
    LibraryGate library;
    ExploreMode walk;
    CampusVisit visit;

    [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.BeforeSceneLoad)]
    static void Open()
    {
        if(active || !Application.isMobilePlatform && Array.IndexOf(Environment.GetCommandLineArgs(),"-touch")<0)return;
        var obj=new GameObject("Touch controls");
        DontDestroyOnLoad(obj);
        obj.AddComponent<TouchDeck>();
    }

    void Awake()
    {
        active=this;
        settings=TouchText.Load();
        pad=new TouchPad(settings);
        EnhancedTouchSupport.Enable();
        keys=InputSystem.AddDevice<Keyboard>("CampusActions");
        pointer=InputSystem.AddDevice<Mouse>("CampusPointer");
        Debug.Log("Touch actions enabled: "+Screen.width+"x"+Screen.height);
    }

    void ResetContacts()
    {
        Array.Clear(contacts,0,contacts.Length);
        axis=Vector2.zero;
        stick=tapped=running=false;
        pinchDistance=0;
        orbitTapTime=-1;
        screenPoint=new Vector2(-1000,-1000);
    }

    void ClearDevices()
    {
        ResetContacts();
        if(keys!=null && keys.added)InputState.Change(keys,new KeyboardState());
        if(pointer!=null && pointer.added)InputState.Change(pointer,new MouseState{position=screenPoint});
    }

    void OnApplicationFocus(bool focused){if(!focused)ClearDevices();}
    void OnApplicationPause(bool paused){if(paused)ClearDevices();}

    void OnDestroy()
    {
        if(active!=this)return;
        active=null;
        TouchEntry.Close();
        if(keys!=null && keys.added)InputSystem.RemoveDevice(keys);
        if(pointer!=null && pointer.added)InputSystem.RemoveDevice(pointer);
        ui?.Dispose();
        EnhancedTouchSupport.Disable();
    }

    TouchFrame Context()
    {
        var handle=SceneManager.GetActiveScene();
        if(scene!=handle)
        {
            scene=handle;
            ResetContacts();
            TouchEntry.Close();
            story=FindAnyObjectByType<Letter>();
            library=FindAnyObjectByType<LibraryGate>();
            walk=FindAnyObjectByType<ExploreMode>();
            visit=FindAnyObjectByType<CampusVisit>();
        }
        if(visit && visit.isActiveAndEnabled)return visit.TouchContext();
        if(library && library.Mode!=LibraryGate.Play.Campus)return library.TouchContext();
        if(story && story.TryGetComponent<TandemDriver>(out var tandem))
        {
            if(!tandem.Active||tandem.Frozen||tandem.State.paused||tandem.State.finished||tandem.State.waiting)return default;
            return new TouchFrame(TouchPage.Tandem,transfer:tandem.Adventure);
        }
        if(walk && walk.isActiveAndEnabled)
        {
            var explore=walk.TouchContext();
            if(explore.Moving || !story || !story.enabled)return explore;
        }
        return story && story.isActiveAndEnabled?story.TouchContext():default;
    }

    bool Has(Role role)
    {
        for(int i=0;i<contacts.Length;i++)if(contacts[i].role==role)return true;
        return false;
    }

    Contact Begin(int id,Vector2 point,Vector2 local)
    {
        var capture=new Contact{id=id,start=point,at=Time.unscaledTime};
        Key key=pad.Pick(local);
        if(key!=Key.None)
        {
            if(state.Exploring && state.Page!=TouchPage.Ride && key==Key.LeftShift)
                running=!running;
            else capture.key=key;
            capture.role=Role.Button;
            return capture;
        }
        if(state.Moving)
        {
            bool surface=local.y>198 && !PocketMap.Window.Contains(local) &&
                !PocketMap.StoryWindow.Contains(local);
            if(state.Page==TouchPage.Book) surface=local.y>192 && local.y<PaperViewport.Edges.yMax-108;
            if(surface && local.x<490 && !state.InTransit && !Has(Role.Stick))
            {
                capture.role=Role.Stick;
                origin=local;
                return capture;
            }
            if(surface && local.x>=490 && state.Sight)
            {
                if(!Has(Role.Orbit))capture.role=Role.Orbit;
                else if(!Has(Role.Zoom))capture.role=Role.Zoom;
                return capture;
            }
        }
        if(!Has(Role.Pointer))capture.role=Role.Pointer;
        return capture;
    }

    internal static Vector2 StickAxis(Vector2 delta,float radius,float deadzone)
    {
        float distance=delta.magnitude/radius;
        if(distance<=deadzone)return Vector2.zero;
        return delta.normalized*Mathf.Clamp01((distance-deadzone)/(1-deadzone));
    }

    void Update()
    {
        var next=Context();
        var safe=PaperViewport.Safe;
        if(next.Page!=state.Page || next.InTransit!=state.InTransit || lastScreen!=safe)ResetContacts();
        lastScreen=safe;
        state=next;
        pad.Arrange(state,running);
        var keyboard=new KeyboardState();
        var mouse=new MouseState();
        Vector2? eye=null,zoom=null;
        tapped=stick=false;
        axis=Vector2.zero;
        if(Application.isFocused && !TouchEntry.Busy)
        {
            var touches=FingerTouch.activeTouches;
            for(int i=0;i<touches.Count;i++)
            {
                var touch=touches[i];
                int slot=touch.finger.index;
                if(slot<0 || slot>=contacts.Length)continue;
                ref Contact capture=ref contacts[slot];
                Vector2 point=touch.screenPosition;
                Vector2 local=PaperViewport.Local(point);
                if(touch.phase==Phase.Began)capture=Begin(touch.touchId,point,local);
                if(capture.id!=touch.touchId || capture.role==Role.None)continue;
                if(touch.phase==Phase.Canceled){capture=default;continue;}
                bool ended=touch.phase==Phase.Ended;
                float travel=(point-capture.start).magnitude/PaperViewport.Scale;
                capture.moved|=travel>=settings.tapDistance;
                switch(capture.role)
                {
                    case Role.Stick:
                        if(!ended)
                        {
                            stick=true;
                            axis=StickAxis(local-origin,settings.radius,settings.deadzone);
                        }
                        break;
                    case Role.Button:
                        if(!ended && capture.key!=Key.None)keyboard.Press(capture.key);
                        break;
                    case Role.Orbit:
                        if(!ended)
                        {
                            eye=local;
                            if(capture.moved && pinchDistance==0)
                            {
                                mouse=mouse.WithButton(MouseButton.Right);
                                mouse.delta=touch.delta*settings.lookScale;
                            }
                        }
                        else if(!capture.moved && pinchDistance==0 && Time.unscaledTime-capture.at<.35f)
                        {
                            if(Time.unscaledTime-orbitTapTime<.38f && (local-orbitTapPoint).sqrMagnitude<64*64)
                            {
                                mouse=mouse.WithButton(MouseButton.Middle);
                                orbitTapTime=-1;
                            }
                            else {orbitTapTime=Time.unscaledTime;orbitTapPoint=local;}
                        }
                        break;
                    case Role.Zoom:
                        if(!ended)zoom=local;
                        break;
                    case Role.Pointer:
                        screenPoint=point;
                        mouse=mouse.WithButton(MouseButton.Left,!ended);
                        if(ended && !capture.moved)
                        {
                            press=capture.start;
                            release=point;
                            tapped=true;
                        }
                        break;
                }
                if(ended)capture=default;
            }
            if(eye.HasValue && zoom.HasValue)
            {
                float distance=Mathf.Max(28,(eye.Value-zoom.Value).magnitude);
                mouse=mouse.WithButton(MouseButton.Right,false);
                mouse.delta=Vector2.zero;
                if(pinchDistance>0)mouse.scroll=new Vector2(0,Mathf.Clamp(Mathf.Log(distance/pinchDistance)*8f,-3,3));
                pinchDistance=distance;
                orbitTapTime=-1;
            }
            else pinchDistance=0;
            if(!stick)origin=pad.Rest;
            if(axis.magnitude>.001f)
            {
                var direction=axis.normalized;
                keyboard.Set(Key.W,direction.y<-.38f);
                keyboard.Set(Key.S,direction.y>.38f);
                keyboard.Set(Key.A,direction.x<-.38f);
                keyboard.Set(Key.D,direction.x>.38f);
            }
            if(running)keyboard.Press(Key.LeftShift);
        }
        else ResetContacts();
        mouse.position=screenPoint;
        InputState.Change(keys,keyboard);
        InputState.Change(pointer,mouse);
    }

    internal static bool Button(Rect area)
    {
        if(!active)return GUI.Button(area,GUIContent.none,GUIStyle.none);
        if(!active.tapped || Event.current.type!=EventType.Repaint)return false;
        var transform=GUI.matrix.inverse;
        Vector2 InLayout(Vector2 p)=>transform.MultiplyPoint3x4(new Vector3(p.x,Screen.height-p.y,0));
        if(!area.Contains(InLayout(active.press))||!area.Contains(InLayout(active.release)))return false;
        active.tapped=false;
        return true;
    }

    void OnGUI()
    {
        if(Event.current.type!=EventType.Repaint || !Paper.font)return;
        bool typing=TouchEntry.Busy;
        if(!typing && (state.Page==TouchPage.Menu||Context().Page!=state.Page))return;
        ui??=new ExploreJournal();
        int depth=GUI.depth;
        GUI.depth=typing?-1100:-100;
        ui.Read(pointer);
        ui.Begin();
        try
        {
            if(typing)TouchEntry.Draw(ui,settings);
            else pad.Draw(ui,state,keys,origin,axis,stick);
        }
        finally {ui.End();GUI.depth=depth;}
    }
}
