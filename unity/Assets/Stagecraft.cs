using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;
using static Campus;
public partial class Letter {
 void Soundtrack(){sounds=gameObject.AddComponent<AudioSource>();music=gameObject.AddComponent<AudioSource>();const int rate=22050;
 AudioClip Clip(string title,int samples,System.Func<float,float> fn){var data=new float[samples];for(int i=0;i<samples;i++)data[i]=fn((float)i/rate);var clip=AudioClip.Create(title,samples,1,rate,false);clip.SetData(data,0);return clip;}
 ding=Clip("Stamp",rate/2,t=>Sin(t*2*PI*554)*Exp(-10*t)*.46f);rustle=Clip("Paper",rate/5,t=>(Random.value-.5f)*Exp(-25*t)*.48f);
 int[] harmony={3,0,-2,3};int[] score={64,67,69,0,71,69,67,62,60,0,64,67,69,0,67,0,62,64,67,0,72,71,69,67,64,62,60,0,55,0,62,0};music.clip=Clip("A letter in May",12*rate,t=>{int j=(int)(t/.375f);int n=score[j];float a=t% .375f,f=440*Pow(2,(n-69)/12f),bass=110*Pow(2,harmony[j/8]/12f);return (n==0?0:(Sin(2*PI*f*a)+.2f*Sin(4*PI*f*a))*Exp(-8*a)*Min(1,a*100))+.29f*Sin(t*PI*2*bass)*Sin(PI*(t%1.5f)/1.5f);});music.loop=true;music.volume=.085f;music.Play();}
 void Play(float pitch,bool fold=false,float gain=.48f){if(replay)return;sounds.pitch=pitch;sounds.PlayOneShot(fold?rustle:ding,gain);}
 void View(float dt){var c=campus;float t=Time.time;zone=0;for(int j=0;j<11;j++){if(Gap(P,Sites[j])<Gap(P,Sites[zone]))zone=j;c.bits[j].gameObject.SetActive((mail.bits&(1<<j))==0);c.bits[j].localEulerAngles=V(0,80*Sin(t*2+j));c.bridges[j].Pose(dt);}
 bool gateOpen=S>0||I>0;c.RaiseGate(gateOpen,P,dt);c.UpdateSkylight(mail,FaceMark,P,t,dt);
 ThroughAutumn(t,dt);Workshop(t,dt);c.Swim(P,S,I,t,dt);
 c.FollowRoads(P,t,edit!=null);ShowBoat(dt);ShowFlowerTime(dt);
 c.AnimateBotanics(mail,dt,dragDial?dialPreview:-1,FieldAngle,StripAngle);
 c.Seminar(mail,P,paired?other.pos:P,dt);
 c.Pigeons(mail,P,paired?other.pos:P,t,dt);
 c.WashiBench(mail,dt);
 c.stamp.gameObject.SetActive(S==7&&!Crossing);c.stamp.position=Goal+V(0,1+.16f*Sin(6*t));c.stamp.localEulerAngles=V(0,0,Sin(4*t)*32);c.OpenRoof(S>7,dt);c.GamesHall(P,paired?other.pos:P,dt);c.ReadingRoom(P,S>10||S==10&&I>0,dt);
 var target=Goal;Ground(target,out float height);target.y=height+.09f;c.marker.position=target;c.marker.gameObject.SetActive(!title&&!won&&edit==null&&ride<=0&&!layingKeel&&!AlignPane&&!holdingDial&&!Erasing&&!Gardening&&!Mending&&!Patching&&sunTime<=Time.time&&crowd<=Time.time&&flyUp<=Time.time&&((S!=5&&S!=7&&S!=8)||Crossing));c.tip.localPosition=V(0,.64f+.11f*Sin(t*5));c.marker.localEulerAngles=V(0,0,Max(0,shake)*Sin(t*62)*29);
 
 ShowHalls(dt);FrameWalk(dt,out var view,out var offset);RaceCamera(ref view,ref offset);FoliageView(ref view,ref offset);LaboratoryView(ref view,ref offset);VisitView(ref view,ref offset);

 if(Gardening||sunTime>Time.time)FieldView(out view,out offset);
 if(Erasing){view=c.board.position+V(-.203f,1.742f,-.193f);offset=V(-.109f,.606f,-4.772f);}
 if(holdingDial||AtClock||Blooming){view=Sites[3]+V(0,.38f);offset=V(.01f,8.933f,-3.43f);}
 if(AlignPane)PaneView(out view,out offset);
 if(layingKeel){view=c.boat.position+V(0,.18f);offset=V(.04f,3.769f,-3.158f);}
 if(ring>=0)offset=V(0,7,-5);FoldingView(ref view,ref offset,dt);
 if(title){view=Sites[0]+V(-2.84f,1.25f,-1.08f);offset=V(2.42f+(lowMotion?0:.28f*Sin(t*.36f)),3.84f,-12.2f);}
 sights.Advance(dt);SettleCamera(dt,view,offset);c.MakeWay(P,cam.transform.position,dt);LightPaper(dt);MixCampus(dt);
 Vector4 Window(Vector3 pos){var q=cam.WorldToScreenPoint(pos+Vector3.up*.78f);if(SystemInfo.graphicsUVStartsAtTop)q.y=Screen.height-q.y;return new Vector4(q.x,q.y,q.z,Screen.height*Clamp(.99f/(Max(.2f,q.z)*2*Tan(cam.fieldOfView*.5f*Deg2Rad)),.076f,.38f));}
 Shader.SetGlobalVector("_Reader",edit==null&&!Erasing&&!Gardening&&!Mending&&!Patching&&!AlignPane&&!bookOpen&&openedCard<0&&!title?Window(P+Vector3.up*Air):Vector4.zero);
 Shader.SetGlobalVector("_Friend",paired&&edit==null&&!Erasing&&!Gardening&&!Mending&&!Patching&&!AlignPane&&!bookOpen&&openedCard<0&&!title?Window(other.pos):Vector4.zero);
 UpdateLetter(dt);ShowKeepsakes(t);var mine=paired&&!box.Hosting?companion:cat;if(title)Perform(mine,true,Sites[0]+V(2.23f,.032f,-4.697f),0,0,0,false);else Perform(mine,true,P,Air,side,stride,flash>0);mine.root.gameObject.SetActive(title||edit==null&&!layingKeel&&!Erasing&&!Gardening&&!Mending&&!Patching);Personalize(mine.root.gameObject.activeSelf,dt);if(paired)DrawPair();else if(thread){thread.gameObject.SetActive(false);orangePrint.gameObject.SetActive(false);jadePrint.gameObject.SetActive(false);}
 for(int i=0;i<flakes.Length;i++){var a=flakes[i];bool spray=burst>0&&i>32;float u=spray?1-burst:Repeat(t*.22f+i*.618f,1);a.gameObject.SetActive(spray||i<35||Night);a.position=(spray?origin:title?Sites[0]:P)+V(Sin(i*33)*(spray?u*3:6)+.47f*Sin(t+i),spray?.66f+8*u*(1-u):6-6*u,Cos(i*31)*(spray?u*3:6));a.rotation=Quaternion.Euler(0,Night?0:Sin(t+i)*82,t*90+i*42);a.GetComponent<MeshRenderer>().sharedMaterial=Mat(spray?i%2==0?Red:Gold:Night?Cream:zone>6?Gold:zone>3?Cream:Rose);}
 }
}
