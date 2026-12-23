using System.Collections;
using UnityEngine;
using static Paper;
using static Campus;
public partial class Letter {
 bool CheckWalk(bool ready,string name)
 {
  for(int f=0;f<2632&&path.Count>0&&ready;f++)Walk(Vector3.zero,false,1f/60);
  if(ready&&path.Count==0&&timedOut==0)return true;
  Debug.LogError($"ROUTE {name} failed {S}.{I} from {P}, next {(path.Count==0?Goal:path.Peek())}");
  Application.Quit(29);
  return false;
 }

 bool ToNote(int k,Vector3 from,bool forward)
 {
  itinerary.Clear();
  itinerary.Add(from);
  var site=Atlas.site[Stops[k]];
  if(site.margin!=null)foreach(var waypoint in site.margin)itinerary.Add(site.origin+waypoint);
  itinerary.Add(NotePoint(k));
  if(!forward)itinerary.Reverse();
  return Chart();
 }

 bool WalkTo(Vector3 dest,bool thin=false){for(int n=0;n<450;n++){Vector3 dir=dest-P;dir.y=0;if(dir.magnitude<.12f)return true;Walk(dir,thin,1f/60);}Debug.LogError($"BLOCKED {S}.{I} from {P} to {dest}");Application.Quit(2);return false;}
 IEnumerator Photo(string name){if(Application.isBatchMode)yield break;while(!UnityEngine.Rendering.SplashScreen.isFinished) yield return null;View(1);yield return new WaitForSeconds(.72f);yield return new WaitForEndOfFrame();Expose(name);}
 void ProvePane(){
  int index=I;
  SetPane(1);
  PrismControls(0,false,false,true,false);
  if(mail.prismMark!=0)throw new System.InvalidOperationException("Prism undo failed");
  PrismControls(0,true,false,false,false);
  if(I!=index||!AlignPane)throw new System.InvalidOperationException("Prism accepted a missing ridge");
  for(int k=0;k<Campus.Ridge;k++)PrismControls(1,false,false,false,false);
  for(int f=0;f<42;f++)campus.UpdateSkylight(mail,FaceMark,P,Time.time,1f/60);
  if(campus.TipError(index)>.02f)throw new System.InvalidOperationException($"Prism tip {index}");
  PrismControls(0,true,false,false,false);
  if(AlignPane)throw new System.InvalidOperationException("Prism remained in the fold view");
 }
 IEnumerator ProofBoat(){
  int original=BoatAngle(0);
  SetBow(0,original==0?1:0);UndoBow();
  if(BoatAngle(0)!=original)throw new System.InvalidOperationException("Boat undo failed");
  SetBow(0,5);SetBow(1,3);FloatSkiff();
  if(!layingKeel||ride!=0)throw new System.InvalidOperationException("Unaligned skiff launched");
  SetBow(0,4);
  if(albumDirectory!=null)yield return Photo("03-Bow");
  SetBow(1,4);
  for(int i=0;i<65;i++)ShowBoat(1f/60);
  FloatSkiff();
  if(layingKeel||ride<=0)throw new System.InvalidOperationException("Skiff stayed on shore");
  Debug.Log("SKIFF checked both scores, rejected a mismatch and restored an undo");
 }
 IEnumerator CheckField()
 {
  bool tape=PullTape;
  int original=WheelMark;
  int row=DialRow;
  SetWheel(original+1);
  AdjustField(0,0,false,false,true,false);
  if(WheelMark!=original)throw new System.InvalidOperationException("Field undo failed");
  AdjustField(0,0,true,false,false,false);
  if(!Gardening)throw new System.InvalidOperationException("Premature harvest accepted");
  if(tape)
  {
   for(int j=1;j<=Campus.Washi;j++)
   {
    SetWheel(j);
    for(int f=0;f<3;f++)
    {
     campus.AnimateBotanics(mail,1f/60);
     if(!campus.TapeJoined())throw new System.InvalidOperationException("Washi split");
    }
    if(j==11&&albumDirectory!=null)yield return Photo("07-Unroll");
   }
  }
  else
  {
   if(albumDirectory!=null)yield return Photo($"07-Dial{row}");
   for(int j=0;j<3&&WheelMark!=0;j++)AdjustField(1,0,false,false,false,false);
  }
  for(int i=0;i<61;i++)campus.AnimateBotanics(mail,1f/60);
  AdjustField(0,0,true,false,false,false);
  if(Gardening)throw new System.InvalidOperationException($"Compass stalled at {row}");
 }
 void CheckEraser()
 {
  int before=mail.cleaned;
  Brush(1);
  SlateControls(0,true,false,false,false);
  if(mail.cleaned!=before)throw new System.InvalidOperationException("Chalk undo failed");
  Brush(4);
  SlateControls(0,false,true,false,false);
  if(!Erasing)throw new System.InvalidOperationException("Unclean board accepted");
  for(int i=4;i<=Campus.Smudges;i++)Brush(i);
  SlateControls(0,false,true,false,false);
  if(S!=4||I!=1||Erasing||mail.cleaned!=Campus.ClearSlate)throw new System.InvalidOperationException("Blackboard failed");
 }
 void CheckDial()
 {
  int initial=mail.clock;
  MoveHand(initial+1);
  CommitTime(true,false);
  if(mail.clock!=initial)throw new System.InvalidOperationException("Clock undo failed");
  MoveHand(1);CommitTime(false,true);
  if(!holdingDial||S!=3)throw new System.InvalidOperationException("Clock accepted early release");
  MoveHand(2);MoveHand(3);
  CommitTime(false,true);
  if(S!=4||!AlignedTime)throw new System.InvalidOperationException("Clock did not strike");
 }
 IEnumerator Proof(){
 int combinations=0;foreach(var bridge in campus.bridges){int checks=bridge.CheckSolutions();if(checks<0){Debug.LogError("Fold preview mismatch");Application.Quit(16);yield break;}combinations+=checks;}
 Debug.Log($"LINKS {combinations} states solved");
 VerifyCourse();
 if(!CheckRig()){Debug.LogError("Camera response regression");Application.Quit(15);yield break;}
 Debug.Log("CAMERA 30/60/120 turn response and interior boundaries passed");
 for(int n=0;n<=8;n++){
  cat.Draw(P,cam.transform.rotation,1.24f*(1-n/8f),n/8f,n,false,false);
  if(!cat.CheckPose()){Debug.LogError("Paper pose failed: "+n);Application.Quit(14);yield break;}
 }
 cat.Draw(P,cam.transform.rotation,0,0,0,false,false);Debug.Log("POSE scarf joins and edge width passed");
 if(!AudioCheck()){Debug.LogError("Soundscape test failed");Application.Quit(13);yield break;}Debug.Log("AUDIO four soundscapes, gain and mute passed");yield return null;yield return null;yield return Photo("Gate");int previous=-1;for(int turn=0;turn<210&&!won;turn++){
 if(albumDirectory!=null&&!paired&&!Crossing&&S!=seenPage&&S<11)yield return Survey();
 if(S!=previous){
 if(S==4||S==7){
  for(int frame=0;frame<135;frame++)campus.AnimateBotanics(mail,1f/60);
  if(!(S==4?campus.Bloomed():campus.SunAligned())){Debug.LogError("Botanic mechanism failed at "+S);Application.Quit(8);yield break;}
  Debug.Log("BOTANICS aligned at "+S);yield return Photo(S==4?"BloomClock":"PaperSunrise");
 }
 Debug.Log($"BOOKMARK {S} at {P} stamps={Stamps} cards={Cards}");previous=S;}
 if(AlignPane){ProvePane();continue;}
 if(layingKeel){yield return ProofBoat();continue;}
 if(ring>=0){if(S==0)RingKey(0,true);while(ring>0)RingKey(-1,false);RingKey(0,true);continue;}
 if(choice>=0){if(paired){while(choice>=0||composing)yield return null;continue;}choice=S==4?1:2;Paste();if(S==11)yield return Photo("Winter");continue;}
 if(Gardening){yield return CheckField();continue;}
 if(Erasing){CheckEraser();continue;}
 if(Patching){yield return CheckPatch();continue;}
 if(Mending){yield return TestSeal();continue;}
 if(holdingDial){CheckDial();continue;}
 if(AtClock){
  float deadline=Time.realtimeSinceStartup+12;
  while(AtClock&&Time.realtimeSinceStartup<deadline)yield return null;
  if(!mail.flowerSeal||!AlignedTime){Debug.LogError("Clock cooperation stalled");Application.Quit(16);yield break;}
  Debug.Log("Shared flower postmark earned");continue;
 }
 if(paired&&AtPier&&(boarding!=0||ride>0)){
  int leg=I;float end=Time.realtimeSinceStartup+14;
  while(ride<=0&&Time.realtimeSinceStartup<end)yield return null;
  if(ride<=0){Application.Quit(14);yield break;}
  float remaining=ride;
  RowTogether(-1,0,.85f);float offset=channel;
  RowTogether(0,0,.5f);
  if(offset<=.28f||channel!=offset||ride!=remaining){Application.Quit(15);yield break;}
  Debug.Log("Single paddle drift and idle hold passed");
  while(S==2&&I==leg&&Time.realtimeSinceStartup<end)yield return null;
  if(S==2&&I==leg){Debug.LogError("Boat stalled");Application.Quit(14);yield break;}
  Debug.Log("Paired landing "+leg);continue;
 }
 if(ride>0){if(I==3){View(1);yield return Photo("SwanFold");}while(ride>0)Walk(Vector3.zero,false,1f/60);continue;}
 if(Racing){if(!ChaseFlag())yield break;continue;}
 if(S==8&&Crossing&&edit==null){yield return VerifyCanopy(true);}
 if(edit!=null){if(paired&&edit.Linked)yield return ProbeHost();if(edit.Linked){var startFolds=(int[])edit.fold.Clone();edit.selected=0;Rotate(-1);Revert();for(int j=0;j<edit.fold.Length;j++)if(edit.fold[j]!=startFolds[j]){Application.Quit(17);yield break;}if(S==11)yield return Photo("LinkedPaper");}if(S==1){Rotate(-1);Revert();yield return Photo("PaperBridge");}for(int n=0;n<16&&!edit.Aligned();n++)Rotate(edit.Hint());Bind();if(edit!=null){Debug.LogError("UNSOLVED");break;}var b=campus.bridges[S-1];View(1);if(!campus.RoadClear(S-1)){Debug.LogError("Bridge clearance "+S);Application.Quit(12);yield break;}Debug.Log("BRIDGE CLEAR "+S);if(S==2||S==8||S==10)yield return Photo("Crossing"+S);if(!WalkTo(b.start+b.axis*(b.span+.32f)))yield break;
 if(!CheckWalk(TraceGoal(true),"landing"))yield break;
 yield return null;continue;}
 if(!paired&&!Crossing&&I==0)
 {
  for(int k=0;k<4;k++)if(Stops[k]==S&&!Found(k))
  {
   var start=P;
   if(!CheckWalk(ToNote(k,start,true),"to margin"))yield break;
   View(1);
   if(nearCard!=k){Debug.LogError("Missing card "+k);Application.Quit(4);yield break;}
   OpenCard(k,false);reveal=1;View(1);if(k==0)yield return Photo("Keepsake");ShutCard(true);
   if(!CheckWalk(ToNote(k,start,false),"from margin"))yield break;
  }
 }
 if(Crossing)
 {
  if(S==10)TestRise();
  if(!CheckWalk(TraceGoal(false),"departure"))yield break;
 }
 else if(S==0&&I==0){if(!WalkTo(V(2.3f,0,-2.83f)))yield break;Jump();}
 else if(S==1){if(I==0&&!WalkTo(Sites[1]+V(2.6f,0,-3)))yield break;if(I>0&&!WalkTo(Sites[1]+(Cardinal(I)+Cardinal(I-1))*2.6f))yield break;}
 else if(S==8&&I<4&&sole!=I&&!WalkTo(Atlas.Leaf(I)))yield break;
 else if(S==10&&I==1){if(!WalkTo(Sites[10]+V(0,0,.13f)))yield break;Jump();}
 else if(S==11){if(!WalkTo(Sites[3]))yield break;View(1);Visit(0);bool north=false,gateBack=false;for(int k=0;k<9900&&path.Count>0;k++){
 Walk(Vector3.zero,false,1f/60);
 if(!north&&Gap(P,StopPoint(1))<1.275f){north=true;View(1);for(int j=0;j<4;j++){
 var face=campus.faces[j];var top=face.TransformPoint(V(0,3.16f));
 if(!face.gameObject.activeInHierarchy||Vector3.Distance(top,campus.crown.position)>.02f||Vector3.Dot(face.position-Sites[1],Cardinal(j))<1.54f){Debug.LogError("Pyramid alignment "+j);Application.Quit(5);yield break;}}
 yield return Photo("ReturnPyramid");}
 if(!gateBack&&Gap(P,Atlas.site[0].room)<.627f){gateBack=true;View(1);foreach(var glyph in campus.inscription)if(!glyph.gameObject.activeInHierarchy){Debug.LogError("Missing inscription");Application.Quit(5);yield break;}
 yield return Photo("ReturnPassage");}}
 if(!north||!gateBack||mail.echoes!=1023||timedOut>0)
 {
  Debug.LogError($"RETURN missed sights at {P} echo={mail.echoes} tower={north} gate={gateBack}");
  Application.Quit(5);yield break;
 }
 if(paired)
 {
  float waitForFriend=Time.realtimeSinceStartup+6;
  while(Gap(other.pos,StopPoint(0))>3.57f&&Time.realtimeSinceStartup<waitForFriend)yield return null;
  if(Gap(other.pos,StopPoint(0))>3.57f)throw new System.InvalidOperationException("Companion did not meet at gate");
  Debug.Log("DUET met at the restored gate");
 }
 Debug.Log("RETURN 10 restored locations on foot");Debug.Log("RETURN geometry: 4 aligned faces, 6 active glyphs");yield return Photo("ReturnGate");if(albumDirectory!=null)yield return Survey();if(path.Count>0){Debug.LogError($"RETURN {P} -> {path.Peek()}");break;}}
 if(!Crossing&&S>0&&S<11&&I==0)yield return Photo("Page"+S);int stage=S,part=I;bool thin=S==0&&I==1||S==5||S==9&&I==1;
 if(!WalkTo(Goal,thin))yield break;if(S!=stage||I!=part)continue;if(S==9&&!Crossing&&I==0){Jump();for(int j=0;j<14;j++)Walk(Vector3.zero,false,1f/60);}Contact();yield return null;
 }
 if(paired)yield break;
 if(won){
  UpdateLetter(1);
  if(!bookOpen||openingLine.text!=Lines[0][1]||closingLine.text!=Lines[1][2]||chalk.text!=openingLine.text||slipText.text!=closingLine.text){Debug.LogError("Missing lines");Application.Quit(9);yield break;}
  yield return Photo("OpenLetter");TurnPage();UpdateLetter(1);yield return Photo("SealedLetter");TurnPage();
  if(bookOpen||!map){Application.Quit(9);yield break;}
  ReadLetter();UpdateLetter(1);PutAway();Debug.Log("LETTER two custom lines, close and reopen passed");
  int trips=0;
  foreach(int destination in new[]{1,2,3,4,5,6,7,8,9,10,0,10,9,8,7,6,5,4,3,2,1,0}){
   Visit(destination);
   for(int k=0;k<2200&&path.Count>0;k++)Walk(Vector3.zero,false,1f/60);
   if(path.Count!=0||timedOut>0||Gap(P,StopPoint(destination))>.47f){Debug.LogError($"VISIT {destination} failed at {P}, remaining {path.Count}, next {(path.Count>0?path.Peek():P)}");Application.Quit(6);yield break;}
   trips++;yield return null;
  }
  Debug.Log($"RAMBLE {trips} trips");
 }
 if(won){
  var sent=JsonUtility.ToJson(new Page{book=mail,orange=Here(),jade=Here(),ring=-1,choice=-1});
  paired=true;won=false;map=false;
  ApplySharedPage(JsonUtility.FromJson<Page>(sent));UpdateLetter(1);
  ApplySharedPage(JsonUtility.FromJson<Page>(sent));
  bool pass=spread==1&&bookOpen&&companionPaw.gameObject.activeSelf&&signature.text.Contains(StoryText.Get("Journey.001"))&&openingLine.text==Lines[0][1]&&closingLine.text==Lines[1][2];
  TurnPage();UpdateLetter(1);TurnPage();ApplySharedPage(JsonUtility.FromJson<Page>(sent));
  pass&=!bookOpen&&map;ReadLetter();UpdateLetter(1);pass&=bookOpen&&spread==1;PutAway();paired=false;
  if(!pass){Debug.LogError("Shared letter regression");Application.Quit(10);yield break;}
  Debug.Log("SHARED LETTER snapshots, local close and reread passed");
 }
 var restored=JsonUtility.FromJson<Mail>(JsonUtility.ToJson(mail));if(restored.keepsakes!=15){Debug.LogError("Archive incomplete");Application.Quit(4);yield break;}Debug.Log("KEEPSAKES 4/4");Debug.Log($"FINISH {S}.{I} bridges={mail.bridges} stamps={Stamps} cards={Cards} repairs={mail.repairs} moves={mail.moves}");Application.Quit(won&&Stamps==4&&Cards==4&&mail.repairs==3?0:3);}
}
