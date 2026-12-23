using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;
using static Campus;
public partial class Letter {
 static readonly System.Lazy<string[]> cachedNotes = new(() => new string[] {StoryText.Get("Envelope.001"),StoryText.Get("Envelope.002"),StoryText.Get("Envelope.003"),StoryText.Get("Envelope.004"),StoryText.Get("Envelope.005"),StoryText.Get("Envelope.006"),StoryText.Get("Envelope.007"),StoryText.Get("Envelope.008"),StoryText.Get("Envelope.009"),"1   2   3   4",StoryText.Get("Envelope.010"),StoryText.Get("Envelope.011")});
 static string[] Notes => cachedNotes.Value;
 static readonly System.Lazy<string[][]> cachedLines = new(() => new string[][] {new[]{StoryText.Get("Envelope.012"),StoryText.Get("Envelope.013"),StoryText.Get("Envelope.014")},new[]{StoryText.Get("Envelope.015"),StoryText.Get("Envelope.016"),StoryText.Get("Envelope.017")}});
 static string[][] Lines => cachedLines.Value;
 string TaskText(){if(exhibit!=null)return exhibit.info.@object+"  ·  "+exhibit.info.label;if(NearDevice()>=0)return NearDevice()==0?StoryText.Get("Envelope.018"):StoryText.Get("Envelope.019");if(SchoolText()>=0&&(S!=4||Crossing||Gap(P,Goal)>1.03f))return StoryText.Get("Envelope.020");if(AtClock)return ClockHint();if(AtPier)return LakePrompt();if(NeedPrints)return Stamped(P,jump,MyPrint)?StoryText.Get("Envelope.021"):box.Hosting?StoryText.Get("Envelope.022"):StoryText.Get("Envelope.023");if(path.Count>0)return StoryText.Get("Envelope.024");if(Tear)return StoryText.Get("Envelope.025");if(Crossing)return StoryText.Get("Envelope.026")+Names[End(S-1)]+StoryText.Get("Envelope.027");if(NeedsDisc)return StoryText.Get("Envelope.028");if(ride>0)return StoryText.Get("Envelope.029");
 switch(S){case 0:return I==1?StoryText.Get("Envelope.030"):P.z< -2.56f?StoryText.Get("Envelope.031"):StoryText.Get("Envelope.032");case 1:return StoryText.Get("Envelope.033")+StoryText.Get("Envelope.034")[I]+StoryText.Get("Envelope.035");case 2:return new[]{StoryText.Get("Envelope.036"),StoryText.Get("Envelope.037"),StoryText.Get("Envelope.038"),StoryText.Get("Envelope.039")}[I];case 3:return I==0?StoryText.Get("Envelope.040"):StoryText.Get("Envelope.041");case 4:return I==0?StoryText.Get("Envelope.042"):StoryText.Get("Envelope.043");case 5:return StoryText.Get("Envelope.044")+I+" / 6";case 6:return I==1?StoryText.Get("Envelope.045"):StoryText.Get("Envelope.046")+"↑←↓→"[mail.sun[I>1?I-1:I]];case 7:return AtBend?StoryText.Get("Envelope.047"):Rolling?StoryText.Get("Envelope.048"):StoryText.Get("Envelope.049")+I+" / 8";case 8:return I==4?StoryText.Get("Envelope.050"):sole==I?StoryText.Get("Envelope.051"):StoryText.Get("Envelope.052")+I+" / 4";case 9:return new[]{StoryText.Get("Envelope.053"),StoryText.Get("Envelope.054"),StoryText.Get("Envelope.055"),StoryText.Get("Envelope.056")}[I];case 10:return new[]{StoryText.Get("Envelope.057"),StoryText.Get("Envelope.058"),StoryText.Get("Envelope.059")}[I];case 11:return Gap(P,StopPoint(0))<2.171f?StoryText.Get("Envelope.060"):StoryText.Get("Envelope.061")+Names[MemoryIndex]+StoryText.Get("Envelope.062");default:return StoryText.Get("Envelope.063");}}
 GUIStyle text;float scale,ox,oy;
 void Fill(float x,float y,float w,float h,string c){GUI.color=Dye(c);GUI.DrawTexture(new Rect(x,y,w,h),Texture2D.whiteTexture);GUI.color=Color.white;}
 void Write(string s,float x,float y,float w,float h,int size=20,string col=Ink){text.fontSize=size;text.normal.textColor=Dye(col);GUI.Label(new Rect(x,y,w,h),s,text);}
 Vector2 Project(Vector3 p){var a=cam.WorldToScreenPoint(p);return new Vector2((a.x-ox)/scale,(Screen.height-a.y-oy)/scale);}
 void Stroke(Vector2 a,Vector2 b,float width,string color){var prev=GUI.matrix;var diff=b-a;GUI.matrix=prev*Matrix4x4.Translate(a)*Matrix4x4.Rotate(Quaternion.Euler(0,0,Atan2(diff.y,diff.x)*Rad2Deg))*Matrix4x4.Translate(-a);Fill(a.x,a.y-width/2,diff.magnitude,width,color);GUI.matrix=prev;}
 void OnGUI(){if(studying||!font)return;ReadModifier(Event.current);text??=new GUIStyle(GUI.skin.label){font=font,alignment=TextAnchor.MiddleCenter,wordWrap=false};scale=PaperViewport.Scale;ox=PaperViewport.Offset.x;oy=PaperViewport.Offset.y;GUI.matrix=Matrix4x4.TRS(V(ox,oy),Quaternion.identity,V(scale,scale,1));
 if(bookOpen){FinaleGui();return;}if(layingKeel){BoatMarks();return;}
 if(openedCard>=0){KeepsakeGui();return;}
 if(panel){RoomGui();return;}
 if(title){TitleScreen();return;}
 if(paired&&!composing&&!readingNote&&!map&&!paused&&edit==null&&choice<0&&ring<0){Card(24,115,232,98);Write(HandHint(),24,178,232,29,16,Red);Write(box.Hosting?StoryText.Get("Envelope.064"):StoryText.Get("Envelope.065"),24,118,232,29,16,Teal);Write(string.Format(StoryText.Get("Envelope.066"), Gap(P,other.pos)),24,147,232,30,15,Brown);}
 if(paused){PauseMenu();return;}
 if(paired&&(composing||readingNote)){PostcardGui();return;}
 if(map){MapGui();return;}
 if(Patching){TapeGui();return;}if(Mending){SealGui();return;}if(Gardening){FieldGui();return;}if(Erasing){ChalkGui();return;}if(holdingDial){ClockGui();return;}if(AlignPane){PaneGui();return;}if(edit!=null){FoldGui();return;}if(choice>=0){LetterChoices();return;}
 if(ring>=0){PracticeSheet();return;}
 Hud();
 if(nearCard>=0&&!paired)
 {
    Card(470,532,340,44);
    Write(StoryText.Get("Envelope.067")+Titles[nearCard],470,532,340,44,18,Red);
 }
 }
}
