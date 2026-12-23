using System;
using System.Collections;
using System.IO;
using UnityEngine;
using static Paper;
using static Campus;

/// <summary>Optional photographic record of the existing journey. Run a Player with -foldtest -foldalbum Photos.</summary>
public partial class Letter
{
    string albumDirectory;
    bool studying;
    int seenPage = -1, inspection = -1;
    Vector3 eye, focus;
    float lens;
    static readonly Vector3[] Overview = {
        V(-3.4f,4.4f,-15.7f), V(8.8f,7.7f,-15.8f), V(-7,6.8f,-11),
        V(-8,8,-14), V(9,6.4f,-11), V(-7.1f,6.6f,-9), V(7,4.2f,-10),
        V(9,11,-13), V(9.7f,4.5f,-3.7f), V(-10,10,-16), V(-7.8f,6.8f,-15), V(3,4,-15)
    };
    static readonly Vector3[] Aims = {
        V(0,1.95f), V(0,3,3), V(0,.34f), V(0,2,2), V(0,1.94f,1),
        V(0,.45f), V(0,1), V(0,.84f,.73f), V(0,1.18f), V(0,3.8f,3), V(0,2.2f), V(0,1.86f)
    };

    static void ProofFailed(string issue,string trace,LogType severity)
    {
        if(severity==LogType.Exception || severity==LogType.Assert)Application.Quit(22);
    }

    void PrepareAlbum()
    {
        if(replay)Application.logMessageReceived+=ProofFailed;
        var args = Environment.GetCommandLineArgs();
        int i = Array.IndexOf(args, "-foldalbum");
        if (i < 0 || !replay || Application.isBatchMode) return;
        if (i + 1 >= args.Length || args[i+1].StartsWith("-")) throw new ArgumentException("Missing albumDirectory directory.");
        albumDirectory = Directory.CreateDirectory(args[i+1]).FullName;
        i=Array.IndexOf(args,"-foldinspect");
        if(i>=0)inspection=int.Parse(args[i+1]);
    }

    void LateUpdate()
    {
        if (!studying){LakePrint();return;}
        cam.fieldOfView = lens;
        cam.transform.position = eye;
        cam.transform.LookAt(focus);
        campus.MakeWay(P,eye,1);
        CloseView();
        Shader.SetGlobalVector("_Reader", Vector4.zero);
        Shader.SetGlobalVector("_Friend", Vector4.zero);
        LakePrint();
    }

    void Expose(string name)
    {
        var capture = ScreenCapture.CaptureScreenshotAsTexture();
        var folder = albumDirectory ?? Directory.GetParent(Application.dataPath).Parent.Parent.FullName;
        File.WriteAllBytes(Path.Combine(folder, name + ".png"), capture.EncodeToPNG());
        Destroy(capture);
    }

    IEnumerator Study(string caption, Vector3 position, Vector3 target, float angle = 47f)
    {
        float saved = cam.fieldOfView;
        eye = position;
        focus = target;
        lens = angle;
        studying = true;
        yield return null;
        yield return new WaitForEndOfFrame();
        Expose(caption);
        studying = false;
        cam.fieldOfView = saved;
        View(1);
    }

    IEnumerator Survey()
    {
        seenPage = S;
        yield return Photo($"{S+1:00}-Play");
        var anchor=Atlas.site[S==11?0:S];
        yield return Study($"{S+1:00}-Wide", anchor.At(Overview[S]), anchor.At(Aims[S]));
    }

    IEnumerator StudyBridges()
    {
        for(int j=0;j<11;j++)
        {
            mail.stage=j+1;
            mail.part=0;
            mail.bridges=j;
            mail.bits=(1<<Math.Min(j+1,11))-1;
            var r=Atlas.road[j];
            P=r.Repair;
            if(r.patch>0)
            {
                Contact();
                if(!Patching)throw new InvalidOperationException("Missing washi");
                yield return Photo($"{S:00}-Roll");
                yield return CheckPatch();
            }
            P=r.Start-r.axis*.612f;
            View(1);
            Contact();
            if(edit==null)throw new InvalidOperationException($"No binding {S}");
            yield return Photo($"{S:00}-Fold");
            int q=0;
            while(!edit.Aligned()&&q++<20)Rotate(edit.Hint());
            View(1);
            if(!edit.Connected())throw new InvalidOperationException($"Loose hinge {S}");
            yield return Photo($"{S:00}-Join");
            Bind();
            if(edit!=null||!campus.RoadClear(j))throw new InvalidOperationException($"Unbound {j}");
            if(!WalkTo(r.centre))yield break;
            yield return Photo($"{S:00}-Pass");
            if(!WalkTo(r.End+r.axis*.31f))yield break;
        }
    }

    IEnumerator Landscape()
    {
        mail=new Mail {stage=12,printed=true,bridges=11,repairs=3,first=1,last=2,bits=2047,sun=new[]{0,0,0}};
        foreach(var b in campus.bridges)
        {
            b.bound=true;
            for(int k=0;k<b.fold.Length;k++)b.fold[k]=b.pattern[k]-(k==0?0:b.pattern[k-1]);
            b.Pose(1,true);
        }
        won=true;
        map=false;
        P=StopPoint(0);
        View(1);
        yield return null;
        bool fog=RenderSettings.fog;
        RenderSettings.fog=false;
        float far=cam.farClipPlane;
        cam.farClipPlane=191;
        cam.orthographic=true;
        cam.orthographicSize=39.8f;
        yield return Study("Campus",V(7,99,28.94f),V(7,0,29));
        cam.orthographic=false;
        yield return Study("South",V(6.3f,48,-55),V(6.3f,0,29),48);
        RenderSettings.fog=fog;
        cam.farClipPlane=far;
        for(int i=0;i<Atlas.road.Length;i++)
        {
            var a=Atlas.road[i];
            int index=Math.Max(0,a.Bank-1);
            var centre=Vector3.Lerp(a.points[index],a.points[index+1],.48f);
            centre.y=.157f;
            if(Ground(centre,out var floor,true))centre.y=floor;
            P=centre;
            View(1);
            yield return Photo($"Walk{i:00}");
            var forward=(a.points[index+1]-a.points[index]).normalized;
            yield return Study($"Horizon{i:00}",centre+V(0,3.71f)-6.24f*forward,centre+V(0,1.071f)+1.36f*forward,50);
        }
    }

    // Asset inspection only. Full Proof() never uses this shortcut or its simulated save.
    IEnumerator InspectFold()
    {
        if(inspection>20)throw new ArgumentOutOfRangeException(nameof(inspection));
        int id=inspection;
        while(!UnityEngine.Rendering.SplashScreen.isFinished) yield return null;
        if(id==20)yield return StudyDesk();
        else if(id==19)yield return StudySlit();
        else if(id==18)
        {
            yield return StudyMenus();
        }
        else if(id==17)
        {
            yield return StudyMap();
        }
        else if(id==16)
        {
            yield return InspectActors();
        }
        else if(id==15)
        {
            yield return InspectRooms();
        }
        else if(id==14)
        {
            yield return InspectLens();
        }
        else if(id==13)
        {
            yield return StudyBridges();
        }
        else if(id==12)
        {
            yield return Landscape();
        }
        else if(id==0)
        {
            title=true;
            yield return Photo("Title");
            title=false;
            yield return Survey();
            if(!WalkTo(V(2.3f,0,-2.83f)))yield break;
            Jump();
            if(!WalkTo(Goal))yield break;
            for(int i=0;i<54;i++)Walk(Vector3.zero,false,1f/60);
            Contact();
            if(ring<0)throw new InvalidOperationException("Gate score unavailable");
            while(ring>0)RingKey(-1,false);
            RingKey(0,true);
            yield return new WaitForSeconds(1.01f);
            yield return Study("01-InMotion",V(-3.4f,4.4f,-15.7f),V(0,1.95f));
            yield return new WaitForSeconds(1.16f);
            yield return Study("01-Opened",V(3.6f,3.26f,-15.84f),V(0,2.49f),38);
            yield return Study("01-Ink",V(-1.51f,1.74f,-3.928f),V(-.01f,1.38f,-.354f),34);
            yield return Study("01-Back",V(.13f,2.68f,7.711f),V(.11f,2.23f),51);
            yield return Study("01-Office",V(-5.25f,1.6f,4.388f),V(-5.26f,1,2.29f),55);
            yield return Photo("01-Entry");
            if(!WalkTo(V(2.3f,0,2.9f),true))yield break;
            yield return Photo("01-Side");
        }
        else
        {
            mail.stage=id;
            mail.part=0;
            mail.bridges=Math.Min(id,11);
            mail.first=id>4?1:-1;
            mail.last=id>10?2:-1;
            mail.bits=(1<<Math.Min(id,11))-1;
            mail.repairs=id<4?0:id<6?1:id<9?2:3;
            int index=id==11?0:id;
            P=Sites[index]+Atlas.site[index].entry;
            Ground(P,out var y,true);
            P=V(P.x,y,P.z);
            for(int j=0;j<mail.bridges;j++)
            {
                var b=campus.bridges[j];
                b.bound=true;
                for(int k=0;k<b.fold.Length;k++)b.fold[k]=b.pattern[k]-(k==0?0:b.pattern[k-1]);
                b.Pose(1,true);
            }
            View(1);
            yield return Survey();
            if(id==1)
            {
                var start=Sites[1];
                yield return Study("02-Crescent",start+V(3.761f,15.342f,-40.16f),start+V(.514f,14.905f,4.118f),44);
                for(int i=0;i<4;i++)
                {
                    var corner=i==0?start+V(2.6f,0,-2.83f):start+2.6f*(Cardinal(i)+Cardinal(i-1));
                    if(!WalkTo(corner)||!WalkTo(Goal))yield break;
                    Contact();
                    if(!AlignPane)throw new InvalidOperationException("Cannot reach glass crease");
                    if(i==0)yield return Photo("02-Ridge");
                    ProvePane();
                }
                yield return new WaitForSeconds(1.4f);
                yield return Study("02-Skylight",start+V(-3.56f,2.657f,-5.183f),start+V(0,1.873f),46);
                yield return Study("02-Crossing",start+V(-4.037f,2.533f,-3.057f),start+V(-4.37f,2.368f,5.282f),51);
                if(!WalkTo(start+V(1.121f,0,3.848f))||!WalkTo(Atlas.site[1].Entrance+Vector3.forward))yield break;
                yield return Photo("02-Lobby");
            }
            if(id==9)yield return InspectInnovation();
            if(id==8)
            {
                var start=Sites[8];
                yield return Study("09-Tunnel",start+V(-6.586f,1.949f,-.227f),start+V(1.172f,1.643f,.228f),56);
                yield return Study("09-Forks",start+V(-5.472f,13.641f,-9.79f),start+V(-.173f,.526f),49);
                yield return Study("09-Copse",start+V(6.346f,1.772f,-1.269f),start+V(-1.4f,1.93f,.149f),57);
                yield return Study("09-Bough",start+V(-4.984f,4.509f,-.543f),start+V(-3.892f,5.029f,2.531f),37);
                yield return Study("09-Raked",start+V(-4.411f,.982f,-3.124f),start+V(-4.754f,.277f,-1.64f),37);
                if(!WalkTo(Atlas.Leaf(0)))yield break;
                if(sole!=0||!campus.JoinedLeaves(0))throw new InvalidOperationException("Missing base");
                for(int k=0;k<18&&slip<=0;k++)Walk(Vector3.forward,false,1f/60);
                if(slip<=0)throw new InvalidOperationException("Wrong side accepted");
                for(int k=0;k<38;k++)Walk(Vector3.zero,false,1f/60);
                if(I!=0||Gap(P,Atlas.Leaf(0))>.02f)throw new InvalidOperationException("Slipped out of the grove");
                for(int k=0;k<12;k++)Walk(Stem,false,1f/60);
                LeafKeys(true,false);
                if(slip<=0)throw new InvalidOperationException("Could not rewind");
                for(int k=0;k<36;k++)Walk(Vector3.zero,false,1f/60);
                for(int j=0;j<4;j++)
                {
                    if(!WalkTo(Atlas.Leaf(j)))yield break;
                    if(sole!=I)throw new InvalidOperationException("Leaf branch not set");
                    if(j==0)
                    {
                        for(int k=0;k<15;k++)Walk(Stem,false,1f/60);
                        yield return Photo("09-Foot");
                        yield return Study("09-Crease",start+V(-1.746f,1.87f,-4.224f),start+V(-2.271f,.664f,-.41f),37);
                    }
                    if(!WalkTo(Atlas.Leaf(j+1)))yield break;
                    if(I!=j+1)throw new InvalidOperationException("Missed a fold");
                }
                yield return Photo("09-Pressed");
                if(!campus.JoinedLeaves(4))throw new InvalidOperationException("Veins do not line up");
                Contact();
                if(ring<0)throw new InvalidOperationException("No leaf to post");
                while(ring>0)RingKey(-1,false);
                RingKey(0,true);
                if(Stamps!=3||S!=9)throw new InvalidOperationException("Autumn never arrived");
                if(!WalkTo(start+V(3.414f,0,2.179f))||!WalkTo(start+Atlas.site[8].letter))yield break;
                yield return Photo("09-Bench");
                Debug.Log("AVENUE watched a missed score, undo, four shared stems and third stamp");
            }
            if(id==7)
            {
                var start=Sites[7];
                VerifyCourse();
                var gym=Atlas.track;
                var hall=start+gym.court;
                float rail=Atlas.track.radius+4*Atlas.track.lane;
                var underpass=start+V(-rail-1.12f);
                yield return Study("08-Sport",start+V(-21.6f,35.12f,-24.28f),start+V(.01f,.31f,2.11f),48);
                if(!WalkTo(Goal))yield break;
                yield return Photo("08-Start");
                yield return Study("08-Grass",start+V(4.59f,2.007f,6.84f),start+V(.391f,1.142f,9.365f),55);
                while(S==7)
                {
                    int task=I;
                    if(!ChaseFlag())yield break;
                    if(task==1)yield return Photo("08-Bend");
                    if(task==5)yield return Photo("08-Roll");
                    if(task==7)break;
                }
                yield return new WaitForSeconds(.433f);
                yield return Study("08-Pleats",hall+V(-9.531f,18.342f,-14.639f),hall+V(.151f,6.913f,.537f),45);
                yield return VerifyCanopy(false);
                yield return Study("08-Arenas",hall+V(3.114f,12.38f,-26.236f),hall+V(6.376f,3.847f,-.571f),44);
                yield return Study("08-Seat",underpass+V(3.924f,2.091f,-4.746f),underpass+V(.15f,1.118f,-2.559f),54);
                if(!WalkTo(start+V(0,0,3.55f))||!WalkTo(start+V(-7.7f,0,.045f))||!WalkTo(underpass))yield break;
                yield return Photo("08-Under");
                if(!WalkTo(start+V(-7.35f))||!WalkTo(start+V(-7.35f,0,9.35f)))yield break;
                if(!gym.DoubleHall||gym.hallPath.Length<10)throw new InvalidOperationException("Missing dual court route");
                for(int step=0;step<gym.hallPath.Length;step++)
                {
                    if(!WalkTo(start+gym.hallPath[step]))yield break;
                    if(step==2)yield return Photo("08-Portal");
                    if(step==3)
                    {
                        yield return Photo("08-Practice");
                        if((P-hall).sqrMagnitude>.023f)throw new InvalidOperationException("Handball court level");
                        yield return Study("08-Court",hall+V(3.863f,3.739f,-4.136f),hall+V(-.287f,.781f,.591f),57);
                    }
                    if(step==5)yield return Photo("08-Connection");
                    if(step==6)
                    {
                        var wing=campus.Artwork(7).Part("PracticeCourt").position;
                        if((P-wing).sqrMagnitude>.023f)throw new InvalidOperationException("Training court level");
                        yield return Photo("08-Annex");
                        yield return Study("08-Goal",wing+V(-1.642f,2.473f,-2.362f),wing+V(2.596f,1.411f,.387f),53);
                    }
                }
                for(int step=gym.hallPath.Length-2;step>=0;step--)
                    if(!WalkTo(start+gym.hallPath[step]))yield break;
                Debug.Log("ARENAS north loop walked in both directions");
            }
            if(id==6)
            {
                var start=Sites[6];
                yield return Study("07-Verge",start+V(-3.322f,2.922f,-6.861f),start+V(-1.671f,1.498f,.084f),45);
                if(!WalkTo(start+V(.04f,0,-3.678f)))yield break;
                yield return Photo("07-Aisle");
                for(int i=0;i<4;i++)
                {
                    if(!WalkTo(Goal))yield break;
                    Contact();
                    if(!Gardening)throw new InvalidOperationException("Wheel unreachable");
                    yield return CheckField();
                }
                yield return new WaitForSeconds(.634f);
                yield return Study("07-Daybreak",start+V(-.137f,3.612f,-6.621f),start+V(.343f,2.387f,3.056f),43);
                yield return new WaitForSeconds(1.196f);
                if(!campus.SunAligned())throw new InvalidOperationException($"Sunrise {campus.SunTravel} roll {campus.TapeTravel}");
                var plant=campus.Plant(0,4).position;
                yield return Study("07-Seeds",plant+V(-.218f,.561f,-1.367f),plant+V(-.114f,.099f),39);
                yield return Study("07-Solstice",start+V(-.328f,2.911f,-5.928f),start+V(.502f,2.638f,2.131f),46);
                yield return Study("07-Field",start+V(6.45f,4.398f,-7.866f),start+V(.026f,1.631f,.212f),47);
            }
            if(id==5)
            {
                var start=Sites[5];
                yield return Study("06-Houses",start+V(-.411f,1.681f,-.781f),start+V(-3.608f,2.116f,4.722f),37);
                if(!WalkTo(Goal))yield break;
                if(I!=0)throw new InvalidOperationException("Pigeon allowed proximity alone");
                yield return Photo("06-Carrier");
                var courier=campus.Courier.position;
                yield return Study("06-Dove",courier+V(.879f,.732f,1.845f),courier+V(0,.481f,.076f),38);
                for(int frame=0;frame<16;frame++)Walk(Vector3.zero,true,1f/60);
                if(I!=1)throw new InvalidOperationException("Missed western score");
                if(!WalkTo(start,true)||!WalkTo(Goal,true))yield break;
                if(I!=1)throw new InvalidOperationException("Crossing through plaza skipped a sector");
                if(!WalkTo(start,true)||!WalkTo(PigeonPoint(0),true))yield break;
                for(int i=1;i<6;i++)
                {
                    if(!WalkTo(Goal,true))yield break;
                    if(I==i)throw new InvalidOperationException($"Arc stalled at {i} position {P} progress {mail.trail}");
                    if(i==2)
                    {
                        yield return new WaitForSeconds(.138f);
                        yield return Study("06-Flight",start+V(-2.072f,1.681f,-5.253f),start+V(.051f,.931f,-.834f),44);
                        yield return Photo("06-Follow");
                    }
                }
                if(S!=6)throw new InvalidOperationException("Missing summer frame");
                yield return new WaitForSeconds(1.218f);
                yield return Study("06-Court",start+V(1.05f,6.761f,-8.013f),start+V(0,.434f,.482f),55);
                yield return Study("06-Cornice",start+V(3.982f,3.46f,2.239f),start+V(3.607f,2.741f,5.059f),45);
            }
            if(id==4)
            {
                var start=Sites[4];
                yield return Study("05-Quad",start+V(-14.472f,14.218f,-14.264f),start+V(.787f,7.738f),53);
                yield return Study("05-Arrival",start+V(-9.027f,2.714f,-4.831f),start+V(-4.632f,2.523f,-.361f),62);
                if(!WalkTo(start+V(-5.849f,0,-.401f)))yield break;
                yield return new WaitForSeconds(.359f);
                yield return Study("05-Lift",start+V(-10.156f,12.353f,-10.966f),start+V(0,6.918f,.45f),64);
                if(!WalkTo(start+V(-4.223f,0,-.391f)))yield break;
                yield return Photo("05-Hall");
                if(!WalkTo(start+V(-1.236f,0,-.343f)))yield break;
                int primer=SchoolText();
                if(primer<0)throw new InvalidOperationException($"Cannot reach textbook from {P} to {campus.BookAt(2).position}");
                Contact();
                for(int frame=0;frame<15;frame++)
                {
                    campus.Seminar(mail,P,P,1f/60);
                    if(!campus.EdgeJoined(primer))throw new InvalidOperationException("Textbook unbound");
                }
                var open=campus.BookAt(primer).position;
                yield return Study("05-Textbook",open+V(-.699f,.837f,.596f),open+V(.04f,.173f),48);
                if(!WalkTo(start+V(0,0,-.4f))||!WalkTo(Goal))yield break;
                yield return Photo("05-Desk");
                Contact();
                if(!Erasing)throw new InvalidOperationException("Cannot reach chalk");
                yield return Photo("05-Writing");
                CheckEraser();
                Contact();
                if(choice<0)throw new InvalidOperationException("Letter not offered");
                choice=0;
                Paste();
                yield return new WaitForSeconds(1.223f);
                if(!WalkTo(start+V(-.002f,0,-.431f))||!WalkTo(start+V(-2.047f,0,-.431f)))yield break;
                yield return Study("05-Answer",start+V(-.167f,Lecture+2.115f,-2.314f),start+V(-.011f,Lecture+1.587f,2.066f),47);
                if(!WalkTo(start+V(.025f,0,-.431f)))yield break;
                yield return Study("05-Class",start+V(2.46f,Lecture+4.272f,-5.913f),start+V(-.172f,Lecture+.951f,.861f),48);
                if(!WalkTo(start+V(0,0,-2.803f))||!WalkTo(start+V(3.562f,0,-2.803f)))yield break;
                if(!WalkTo(start+V(3.564f,0,-2.124f))||!WalkTo(start+V(5.581f,0,-2.124f)))yield break;
                if(!WalkTo(start+V(5.578f,0,3.179f))||!WalkTo(start+V(1.931f,0,3.179f)))yield break;
                if(Math.Abs(P.y-Campus.Landing)>.048f)throw new InvalidOperationException("Staircase");
                yield return Photo("05-Gallery");
                if(!WalkTo(start+V(5.578f,0,3.179f))||!WalkTo(start+V(5.578f,0,-2.027f)))yield break;
                if(!WalkTo(start+V(3.576f,0,-2.124f))||!WalkTo(start+V(3.57f,0,-2.808f)))yield break;
                if(!WalkTo(start+V(0,0,-2.808f))||!WalkTo(start+V(0,0,-6.887f)))yield break;
                yield return Photo("05-Steps");
            }
            if(id==3)
            {
                var start=Sites[3];
                yield return Study("04-Forecourt",start+V(-4.703f,4.211f,-10.317f),start+V(0,2.427f,4.764f),45);
                if(!WalkTo(Goal))yield break;
                Contact();
                yield return Photo("04-Winding");
                CheckDial();
                yield return new WaitForSeconds(.701f);
                yield return Study("04-Bloom",start+V(2.539f,3.414f,-4.499f),start+V(.345f,.499f,.024f),51);
                if(!campus.Bloomed())throw new InvalidOperationException("Flower beds did not reach their stops");
                yield return Study("04-Escapement",start+V(1.237f,1.886f,-1.718f),start+V(.203f,.346f,.016f),46);
                yield return Study("04-Petals",start+V(3.64f,3.01f,-1.668f),start+V(2.264f,.592f,-.674f),49);
                yield return Study("04-Library",start+V(.027f,4.49f,-7.73f),start+V(0,3.075f,6.97f),44);
                if(!WalkTo(start+V(4.009f)))yield break;
            }
            if(id==10)
            {
                var start=Sites[10];
                var here=P;
                P=start+V(0,0,-9.1f);
                View(1);
                yield return Study("11-Evening",start+V(-2.068f,7.488f,-25.423f),start+V(0,7.044f,-1.36f),41);
                yield return Study("11-Doors",start+V(-1.17f,1.942f,-8.062f),start+V(0,1.72f,-3.2f),51);
                P=here;
                View(1);
                if(!WalkTo(Goal))yield break;
                yield return Photo("11-Reading");
                yield return Study("11-Shelves",start+V(.36f,1.853f,-2.816f),start+V(2.709f,1.253f,.831f),49);
                Contact();View(1);
                yield return Study("11-Inside",start+V(1.62f,2.412f,3.421f),start+V(0,1.197f,-.815f),68);
                if(!WalkTo(start+V(0,0,.131f)))yield break;
                Jump();if(!WalkTo(Goal))yield break;
                for(int k=0;k<58;k++)Walk(Vector3.zero,false,1f/60);
                yield return Photo("11-Snow");
                yield return Study("11-Lantern",start+V(1.733f,1.812f,-2.931f),start+V(2.88f,1.213f,-1.252f),41);
            }
            if(id==2)
            {
                var start=Sites[2];
                yield return Study("03-Stone",start+V(1.807f,1.414f,-6.301f),start+V(3.163f,.643f,-3.744f),42);
                if(!WalkTo(Goal))yield break;
                Contact();
                if(!layingKeel)throw new InvalidOperationException("Keel not held");
                yield return ProofBoat();
                while(ride>0)Walk(Vector3.zero,false,1f/60);
                yield return Photo("03-OnBoard");
                yield return Study("03-Hull",start+V(2.27f,1.613f,-4.126f),start+V(.74f,.54f,.017f),49);
                yield return Study("03-Swan",start+V(-2.64f,1.16f,-2.158f),start+V(-2.476f,.821f,.962f),45);
                mail.stage=3;mail.part=0;P=start+V(0,.26f,3.891f);View(1);
                var swan=campus.swans[0].position;
                yield return Study("03-Preen",swan+V(1.446f,1.21f,-2.914f),swan+V(0,.801f),47);
                yield return Study("03-Promenade",start+V(5.558f,3.321f,-6.372f),start+V(-1.137f,.216f,.13f),52);
            }
        }
        Debug.Log($"STUDIED {inspection}");
        Application.Quit(0);
    }
}
