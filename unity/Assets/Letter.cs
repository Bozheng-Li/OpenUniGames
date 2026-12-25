using System;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.InputSystem;
using static UnityEngine.Mathf;
using static Paper;
using static Campus;
public partial class Letter:MonoBehaviour {
 [Serializable] public class Mail {public long visits;public bool patching;public int adhesion;public int echoes;public int pull;public bool emboss;public bool turning;public int rolled;public float trail,lap;public bool cleaning;public int cleaned,stroke;public bool prismOpen;public int prismMark;public int edition,portFold,starboardFold;public string postmark;public int hour;public bool flowerSeal,printed,hasPartner,throughSlot;public Vector3 partner;public int[] unfinished;public int keepsakes;public int stage,part,bridges,bits,repairs,first=-1,last=-1,clock,gear,turns,moves,best;public int[] sun={1,2,3};public Vector3 pos=new(2.3f,0,-4.87f);public bool music=true;}
 Mail mail=new();int S=>mail.stage;int I=>mail.part;Vector3 P{get=>mail.pos;set=>mail.pos=value;}int Stamps=>(S>1?1:0)+(S>6?1:0)+(S>8?1:0)+(S>10?1:0);int Cards=>S==9?I:S>9?4:0;
 static readonly Vector3[] Compass={Vector3.right,Vector3.back,Vector3.left,Vector3.forward};
 public static Vector3 Cardinal(int i)=>Compass[i%4];
 static Vector3 Arc(float i,float r)=>V(Cos(i*PI/4)*r,0,Sin(i*PI/4)*r);
 static float Gap(Vector3 a,Vector3 b){a.y=b.y=0;return Vector3.Distance(a,b);}
 Campus campus;Yeye cat;Camera cam;AudioSource sounds,music;AudioClip ding,rustle;float side,jump,flash,stride,shake,notice,ride,saveTimer,foldTimer,walkTime,slip;int choice=-1,ring=-1,miss,zone,read=-1;bool map,paused,title=true,dragging,drift,replay,won;string note="";Vector2 grab;Vector3 look;Crease edit;readonly Stack<int[]> undo=new();readonly Queue<Vector3> path=new();Transform[] flakes=new Transform[90];float burst;Vector3 origin;int retries;
 static CampusAtlas Atlas=>CampusAtlas.Current;
 bool Crossing=>S>0&&S<=11&&mail.bridges<S;
 bool Tear=>Crossing&&Atlas.road[S-1].patch>mail.repairs;
 bool Rolling=>Racing&&I>=6;
 int Scraps{get{int count=0;for(int m=mail.bits;m>0;m>>=1)count+=m&1;return count-(S>3||S==3&&I>0?1:0)-(S>10||S==10&&I>0?1:0);}}
 bool Night=>S>=10&&Gap(P,Sites[10])<15.5f;
 bool NeedsDisc=>(S==3||S==10)&&I==0&&Scraps<1;
 Vector3 Goal{get{
 if(AtClock)return DialPoint(MinutePlayer);
 if(NeedPrints)return MyPrint;
 if(Crossing){var b=campus.bridges[S-1];return Tear?Atlas.road[S-1].Repair:b.start-b.axis*.6f;}
 if(NeedsDisc){float d=float.MaxValue;var target=P;for(int j=0;j<=S;j++)if((mail.bits&(1<<j))==0&&Gap(P,campus.bits[j].position)<d){d=Gap(P,campus.bits[j].position);target=campus.bits[j].position;}return target;}
 switch(S){case 0:return South+V(2.3f,0,I==0?-1.16f:4);case 1:return Sites[1]+Cardinal(I)*2.6f;case 2:return I==0?Dock:Sites[2]+V(I==1?-1.19f:I==2?1.19f:0);case 3:return Sites[3]+V(-.873f);case 4:return Sites[4]+Atlas.site[4].stop;case 5:return PigeonPoint(I);case 6:return Sites[6]+(I==1?V(.647f,0,-.419f):V(-.518f,0,(I>1?I-1:I)*2-2.54f));case 7:return NextFlag;case 8:return Atlas.Leaf(OnVeins&&sole==I?I+1:I);case 9:return Atlas.site[9].At(Atlas.motto[I]-V(0,0,.913f));case 10:return Sites[10]+V(0,0,I==0?1.2f:-1.72f);case 11:return NextEcho;default:return StopPoint(0);}
 }}
 void Awake(){if(BootCover())return;CampusServices.Arrive(gameObject.scene.name);CampusAtlas.Open(gameObject.scene.name);replay=Array.Exists(Environment.GetCommandLineArgs(),a=>a=="-foldtest");PrepareAlbum();
 font=CampusFont(36);
 PrepareType();PrepareArchive();
 cam=Group(null,0,0,0,"Book camera").gameObject.AddComponent<Camera>();cam.gameObject.AddComponent<AudioListener>();cam.clearFlags=CameraClearFlags.SolidColor;cam.nearClipPlane=.06f;cam.farClipPlane=76;ConfigureCamera(cam,29,.38f);cam.fieldOfView=47;RenderSettings.fog=true;RenderSettings.fogMode=FogMode.Linear;RenderSettings.fogStartDistance=16;RenderSettings.fogEndDistance=47;
 OpenStudio();campus=new Campus(transform,mail.bridges);floors=new Footprints();RestoreFolds();RecoverPlace();SetKeepsakes();cat=new Yeye();for(int i=0;i<flakes.Length;i++)flakes[i]=Oval(null,0,0,0,.046f+i%3*.015f,.061f,Cream);
 Soundtrack();PrepareCampusAudio();GetPreferences();won=S==12;View(1);
 BindFlyleaf();
 if(replay){title=false;StartCoroutine(Array.IndexOf(Environment.GetCommandLineArgs(),"-foldpaving")>=0?AuditPaving():Array.IndexOf(Environment.GetCommandLineArgs(),"-foldstreets")>=0?AuditStreets():Array.IndexOf(Environment.GetCommandLineArgs(),"-foldroads")>=0?AuditRoads():inspection>=0?InspectFold():PairReplay()?NetworkProof():Proof());}}
 void Save(){if(replay||ride>0||slip>0||asGuest||paired&&!box.Hosting||title&&!paired)return;WriteTravel();}
 void OnApplicationQuit()=>Save();void OnApplicationFocus(bool focused)
 {
    if(focused||paired||replay||title)return;
    modifierWithStep=false;
    Save();
    if(LensInput)PauseAtPage();
 }
 void Say(string line,bool bad=false){note=line;notice=2.36f;if(bad){shake=.28f;retries++;}Play(bad?.62f:1.17f,bad);}
 void Confetti(){burst=1;origin=P;Play(1.38f);}
 static readonly int[] Parts={2,4,4,2,2,6,4,8,5,4,3,1};
 void Next(){int stamps=Stamps;int old=S;mail.part++;if(I==Parts[S]){mail.stage++;mail.part=0;Inking(stamps);Say(Notes[old]);Confetti();if(S==12)PresentEnding();}else Play(1+I*.08f);Save();}
 void Practice(){cat?.Cue(Yeye.Pose.Bone,.63f);ring=2+(S*3+I)%5;wheelAngle=ring*45;paperSpeed=0;miss=0;foldTimer=20;notice=0;path.Clear();}
 void RingKey(int d,bool confirm){ring=(ring+d+8)%8;if(!confirm)return;if(ring!=0){Say(StoryText.Get("Letter.001"),true);if(++miss==3)Practice();return;}ring=-1;miss=0;Confetti();Say(S==2?StoryText.Get("Letter.002"):S==4?StoryText.Get("Letter.003"):S==9?"1234"[I]+StoryText.Get("Letter.004"):StoryText.Get("Letter.005"));Next();}
 void Contact(){if(NeedPrints)return;if(ride>0||slip>0)return;if(LookInside()||WindUp())return;int textIndex=SchoolText();if(textIndex>=0&&(S!=4||Crossing||Gap(P,Goal)>1.03f)){ReadMargin(textIndex);return;}if(won)return;if(Returning&&MemoryIndex!=0&&Gap(P,StopPoint(0))<2.171f){FinishReturn();return;}if(Gap(P,Goal)>1.03f){Say(S==1?StoryText.Get("Letter.006"):StoryText.Get("Letter.007"),true);return;}
 if(Tear){GripTape();return;}
 if(Crossing){edit=campus.bridges[S-1];undo.Clear();path.Clear();edit.selected=0;notice=0;return;}
 if(NeedsDisc)return;
 switch(S){case 0:if(I==0&&P.z>=-2.55f)Practice();break;
 case 1:UnsealPane();break;
 case 2:if(AtPier){PrepareBoat();break;}if(I==0){HoldBow();break;}if(I==3){ride=1;drift=false;path.Clear();Play(.83f,true);}else Practice();break;
 case 3:if(I==0)WindClock();else if(AtClock)TurnDial();else HoldDial();break;
 case 4:Lesson();break;
 case 5:break;
 case 6:TakeWheel();break;
 case 7:RollUp();break;
 case 8:if(I==4)Practice();break;
 case 9:TakeCard();break;
 case 10:if(I==0){Next();Say(StoryText.Get("Letter.008"));}else if(I==1)Practice();else choice=0;break;
 case 11:if(FinishReturn())Next();break;
 default:Practice();break;}}
 void Paste(){if(S==4)mail.first=choice;else mail.last=choice;choice=-1;if(paired&&S==4){StartPostcard(Guid.NewGuid().ToString("N"));return;}Next();}
 float Air=>JumpHeight(jump);
 static float JumpHeight(float jump)=>jump<=0?0:1.24f*(1-Pow(Max(0,Abs(jump-.38f)-.025f)/.355f,2));
 void Jump(){if(jump==0&&!Rolling&&ride<=0){jump=.76f;PaperAction(lift);}}
 void Walk(Vector3 dir,bool thin,float dt){if(jump>0){jump=Max(0,jump-dt);if(jump==0){flash=.15f;Play(1.21f,true);}}
 if(Sliding(dt))return;
 if(ride>0){if(Abs(dir.x)>.45f)drift=true;ride=Max(0,ride-dt*.61f);P=Sites[2]+V(drift?1.3f*Sin(ride*PI):0,.32f,drift?-3.63f+2.92f*Sin(ride*PI):I==0?-3*ride:3.73f*(1-ride));if(ride==0){if(drift){mail.part=0;Say(StoryText.Get("Letter.009"),true);}else Next();}return;}
 if(dir.sqrMagnitude>0)path.Clear();if(path.Count>0){dir=path.Peek()-P;dir.y=0;if(dir.magnitude<.004f){path.Dequeue();return;}thin=NearSlot(P,1.155f);
    if(won&&dir.z>.001f&&P.z>=South.z-3.447f&&P.z<South.z-2.67f&&Abs(P.x-South.x)<3.94f&&P.y<.18f&&jump<=0)Jump();
 }
 side=MoveTowards(side,thin||side>.97f&&NearSlot(P,.148f)?1:0,dt*7.5f);
 Vector3 old=P,step=dir.normalized*((Rolling?6.8f:path.Count>0?6.2f:4.6f)*dt);
 if(path.Count>0)step=Vector3.ClampMagnitude(step,dir.magnitude);
 else if(thin&&NearSlot(P,1.27f))step=GuideSlot(step);
 else step=SteadyFoot(RunBend(FollowCrest(step)));
 for(int k=0;k<2;k++){Vector3 n=P+(k==0?V(step.x):V(0,0,step.z));if(Ground(n,out var y)){n.y=y;P=n;}}
 FollowGap(dt,old);RememberWay();
 if(Gap(old,P)>.0001f){stride+=dt*13;walkTime+=dt;if(walkTime>.29f){walkTime=0;if(jump<=0)Footfall();}}else{stride=0;if(dir.sqrMagnitude>.01f&&shake<=0)shake=.2f;}
 for(int j=0;j<11;j++)if((mail.bits&(1<<j))==0&&Gap(P,campus.bits[j].position)<.91f){mail.bits|=1<<j;Say(StoryText.Get("Letter.010"));}
 if(Crossing)return;if(S==7){Race();return;}if(OnVeins){WalkLeaf();return;}float d=Gap(P,Goal);if(S==0&&I==1&&Atlas.AtSlit(P)&&side>.97f)mail.throughSlot=true;if(S==0&&I==1&&mail.throughSlot&&d<.7f||S==5&&ThroughWings(old))Next();}
 void Rotate(int d){edit.drag=0;if(edit.Preview(edit.selected,d)==edit.fold[edit.selected])return;undo.Push((int[])edit.fold.Clone());edit.Turn(d);mail.moves++;PaperAction(crease);}
 void Revert(){if(undo.Count>0){Array.Copy(undo.Pop(),edit.fold,edit.fold.Length);Play(.73f,true);}}
 void Bind(){if(!edit.Aligned()){Say(StoryText.Get("Letter.011"),true);return;}edit.bound=true;edit.Pose(1,true);edit=null;mail.bridges++;Confetti();Say(StoryText.Get("Letter.012"));Save();}
 void FoldInput(Keyboard k){if(k.escapeKey.wasPressedThisFrame){edit.drag=0;dragging=false;edit=null;return;}var m=TouchDeck.Pointer;
 if(m!=null){Vector2 at=m.position.ReadValue();if(m.leftButton.wasPressedThisFrame){float best=72*Screen.height/720f;for(int j=0;j<edit.fold.Length;j++){float d=Vector2.Distance(at,cam.WorldToScreenPoint(edit.Handle(j)));if(d<best){best=d;edit.selected=j;grab=at;dragging=true;}}}if(dragging){edit.drag=Clamp((at.y-grab.y)*720/Screen.height/76f,-2,2);if(m.leftButton.wasReleasedThisFrame){int delta=RoundToInt(edit.drag);dragging=false;Rotate(delta);}}}
 if(dragging)return;if(k.leftArrowKey.wasPressedThisFrame||k.aKey.wasPressedThisFrame)edit.selected=(edit.selected+edit.fold.Length-1)%edit.fold.Length;if(k.rightArrowKey.wasPressedThisFrame||k.dKey.wasPressedThisFrame)edit.selected=(edit.selected+1)%edit.fold.Length;
 if(k.upArrowKey.wasPressedThisFrame||k.wKey.wasPressedThisFrame)Rotate(1);if(k.downArrowKey.wasPressedThisFrame||k.sKey.wasPressedThisFrame)Rotate(-1);if(k.zKey.wasPressedThisFrame)Revert();if(k.hKey.wasPressedThisFrame){int h=edit.Hint();Say(h==0?StoryText.Get("Letter.013"):h==1?StoryText.Get("Letter.014"):StoryText.Get("Letter.015"));}if(k.eKey.wasPressedThisFrame)Bind();}
 void Update(){
 if(coverOnly){UpdateCover();return;}
 if(ReadOpening())return;
 float dt=Min(.05f,Time.deltaTime);var k=TouchDeck.Keys;if(!replay&&LensInput&&Application.isFocused)sights.Capture(k,TouchDeck.Pointer);if(box!=null)PairFrame(dt,k);else if(panel){if(k!=null&&k.escapeKey.wasPressedThisFrame)CloseRoom();}else if(!replay&&k!=null&&Application.isFocused)InputFrame(k,dt);if(!title&&(paired?box.Hosting:!paused&&!map)){notice-=dt;flash-=dt;shake-=dt;burst-=dt;if(ring>=0&&(foldTimer-=dt)<=0){ring=-1;miss=0;Say(StoryText.Get("Letter.016"),true);}if((saveTimer+=dt)>3){saveTimer=0;Save();}}View(dt);}
 void InputFrame(Keyboard k,float dt){bool e=k.eKey.wasPressedThisFrame||k.enterKey.wasPressedThisFrame,esc=k.escapeKey.wasPressedThisFrame;
 if(title){TitleInput(k,e,esc);return;}if(Patching){LayTape(k,e,esc,dt);return;}if(Mending){GuideWord(k,e,esc);return;}if(Gardening){GuideFlower(k,e,esc);return;}if(Erasing){CleanBoard(k,e,esc);return;}if(holdingDial){GuideDial(k,e,esc);return;}if(layingKeel){FoldSkiff(k,e,esc);return;}if(AlignPane){GuidePane(k,e,esc);return;}if(bookOpen){if(esc)PutAway();else if(e)TurnPage();return;}if(InspectCard(k,dt,e,esc))return;if(map){JournalInput(k);return;}if(paused){PauseInput(k);return;}if(edit!=null){FoldInput(k);return;}
 int d=(k.dKey.wasPressedThisFrame||k.rightArrowKey.wasPressedThisFrame?1:0)-(k.aKey.wasPressedThisFrame||k.leftArrowKey.wasPressedThisFrame?1:0);
 if(ring>=0){if(esc)ring=-1;else RingKey(d,e);return;}if(choice>=0){choice=(choice+3+d)%3;if(e)Paste();return;}if(esc){PauseAtPage();return;}if(k.mKey.wasPressedThisFrame&&ride<=0){UnfoldMap();return;}
 LeafKeys(k.zKey.wasPressedThisFrame,k.hKey.wasPressedThisFrame);
 if(k.spaceKey.wasPressedThisFrame)Jump();var dir=V((k.dKey.isPressed||k.rightArrowKey.isPressed?1:0)-(k.aKey.isPressed||k.leftArrowKey.isPressed?1:0),0,(k.wKey.isPressed||k.upArrowKey.isPressed?1:0)-(k.sKey.isPressed||k.downArrowKey.isPressed?1:0));
 if(TouchDeck.Enabled)dir=V(TouchDeck.Motion.x,0,TouchDeck.Motion.y);
 dir=WalkHeading(dir);bool edge=EdgeHeld(k);for(int j=0;j<3;j++)Walk(dir,edge,dt/3);if(e){path.Clear();Contact();}}
 void StartTrip(){title=false;map=won;if(map)UnfoldMap();if(dataRepaired){Say(StoryText.Get("Letter.017"));dataRepaired=false;}else Play(1.2f);}
}
