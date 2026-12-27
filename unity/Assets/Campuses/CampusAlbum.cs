using System;
using System.IO;
using UnityEngine;
using UnityEngine.InputSystem;
using static ExploreJournal;
using static UnityEngine.Mathf;
using View = CampusViews.View;

// Each photograph is a separate, profile- and campus-scoped local record. The
// walking autosave and its backup never need to re-encode a photograph.
public sealed partial class CampusVisit
{
    // The touch sky control ends at x=342 and the movement surface begins below y=198.
    static Rect CameraTag => new(TouchDeck.Enabled?360:240,161,174,36);
    static readonly Rect AlbumClose=new(1001,74,116,41);
    static readonly Rect Shutter=new(841,549,262,48), LightSwitch=new(536,549,285,48);
    static readonly Rect Picture=new(527,151,576,324);
    static Rect AlbumRow(int i) => new(173,151+i*72,317,62);
    View[] Views => sheet.directory.views;
    View CurrentView => Views[choice];
    [Serializable] sealed class AlbumCopy
    {
        public string title, review, shoot, unreadable, unsaved, walk, night, day, back, both, dark,
            light, arrived, waiting, close, takeNight, takeDay, go, seeDay, seeNight, progress, complete, tip;
    }
    AlbumCopy album;
    int[] prints;
    int lastView;
    bool showNight;
    Texture2D photograph;
    string albumError;
    int Lit => showNight?2:1;
    int PhotoCount
    {
        get
        {
            int n=0;
            foreach (var bits in prints) if (bits!=0) n++;
            return n;
        }
    }
    bool InFrame(View v) => jump<=0 && !voyage.Busy && !voyage.Riding && v.Near(Here,room);
    string PhotoSlot(View v,bool night) => LocalRecords.Prefix+"Foldbook."+sheet.name+".photo."+v.id+(night?".night":".day");

    void ReadAlbum()
    {
        if (sheet.directory?.views==null) return;
        album=JsonUtility.FromJson<AlbumCopy>(Resources.Load<TextAsset>("GdufeAlbumZh").text);
        prints=new int[Views.Length];
        for (int i=0;i<Views.Length;i++)
        {
            if (LocalRecords.HasKey(PhotoSlot(Views[i],false))) prints[i]|=1;
            if (LocalRecords.HasKey(PhotoSlot(Views[i],true))) prints[i]|=2;
        }
    }

    int NearbyView()
    {
        for (int i=0;i<Views.Length;i++) if (InFrame(Views[i])) return i;
        return -1;
    }

    void AlbumTab()
    {
        int i=NearbyView();
        string title=i<0?album.title+"  "+PhotoCount+" / "+Views.Length:
            (prints[i] & (Data.Theme.IsNight()?2:1))!=0?album.review:album.shoot;
        ui.Button((TouchDeck.Enabled?"":"O   ")+title,CameraTag,i>=0,16);
    }

    bool AlbumRequest(Keyboard k,bool click)
    {
        // A press belongs to the badge until release. The same release must never
        // select the first album row underneath it or start a walk on the map.
        if (!(k!=null && k.oKey.wasPressedThisFrame || !rig.LookMode.Enabled && ui.Hit(CameraTag)))
            return click && ui.Over(CameraTag);
        int i=NearbyView();
        Turn(Page.Album);
        OpenView(i<0?lastView:i);
        return true;
    }

    void ClearPrint()
    {
        if (photograph) Destroy(photograph);
        photograph=null;
        albumError=null;
    }

    void OpenView(int index,bool? night=null)
    {
        ClearPrint();
        lastView=choice=index;
        var view=CurrentView;
        showNight=night??(InFrame(view) || prints[choice] is 0 or 3 ? Data.Theme.IsNight() : prints[choice]==2);
        if ((prints[choice]&Lit)==0) return;
        try
        {
            var bytes=Convert.FromBase64String(LocalRecords.GetString(PhotoSlot(view,showNight)));
            photograph=new Texture2D(2,2,TextureFormat.RGB24,false);
            if (!photograph.LoadImage(bytes,true) || photograph.width!=PhotoWidth || photograph.height!=PhotoHeight)
                throw new InvalidDataException("Invalid campus photograph");
        }
        catch (Exception e) when (e is FormatException or IOException or UnauthorizedAccessException or InvalidDataException)
        {
            ClearPrint();
            prints[choice]&=~Lit;
            albumError=album.unreadable;
        }
    }

    const int PhotoWidth=1280, PhotoHeight=720;
    Texture2D Expose(View view,Vector3 spot)
    {
        // The same sight line is used in editor proofs and in the player.
        // Render the campus without the walker or any screen-space controls.
        var node=new GameObject("Campus postcard");
        var lens=node.AddComponent<Camera>();
        var old=RenderTexture.active;
        var reader=Shader.GetGlobalVector("_Reader");
        var friend=Shader.GetGlobalVector("_Friend");
        var origin=Shader.GetGlobalVector("_WalkOrigin");
        var rt=RenderTexture.GetTemporary(PhotoWidth,PhotoHeight,24,RenderTextureFormat.ARGB32,RenderTextureReadWrite.Default,2);
        Texture2D image=null;
        try
        {
            lens.CopyFrom(eye);
            lens.enabled=false;
            lens.targetTexture=rt;
            lens.aspect=PhotoWidth/(float)PhotoHeight;
            lens.orthographic=false;
            lens.fieldOfView=view.fov;
            var from=spot+Vector3.up*1.56f;
            lens.transform.SetPositionAndRotation(from,Quaternion.LookRotation(view.Subject-from));
            Shader.SetGlobalVector("_Reader",Vector4.zero);
            Shader.SetGlobalVector("_Friend",Vector4.zero);
            Shader.SetGlobalVector("_WalkOrigin",new Vector4(spot.x,spot.y+.044f,spot.z,0));
            inlays?.Approach(spot,1);
            bool visible=walker.IsVisible;
            try { walker.Visible(false); lens.Render(); }
            finally { walker.Visible(visible); }
            RenderTexture.active=rt;
            image=new Texture2D(PhotoWidth,PhotoHeight,TextureFormat.RGB24,false);
            image.ReadPixels(new Rect(0,0,PhotoWidth,PhotoHeight),0,0);
            image.Apply(false);
            return image;
        }
        catch
        {
            if (image) Destroy(image);
            throw;
        }
        finally
        {
            Shader.SetGlobalVector("_Reader",reader);
            Shader.SetGlobalVector("_Friend",friend);
            Shader.SetGlobalVector("_WalkOrigin",origin);
            RenderTexture.active=old;
            lens.targetTexture=null;
            RenderTexture.ReleaseTemporary(rt);
            Destroy(node);
        }
    }

    void TakePhoto()
    {
        var view=CurrentView;
        if (!InFrame(view) || !view.Resolve(trail,out var spot)) return;
        if (Data.Theme.IsNight()!=showNight)
        {
            Data.Theme=showNight?SkyTheme.Night:SkyTheme.Day;
            rig.Day();
            dirty=true;
        }
        trail.Cancel();
        target=null;
        ClearPrint();
        try
        {
            photograph=Expose(view,spot);
            var bytes=photograph.EncodeToJPG(91);
            if (bytes==null || bytes.Length==0) throw new InvalidDataException("Empty photograph");
            LocalRecords.SetString(PhotoSlot(view,showNight),Convert.ToBase64String(bytes));
            LocalRecords.Save();
            prints[choice]|=Lit;
            sound.Pick(true);
            dirty=true;
            Save();
        }
        catch (Exception e) when (e is UnityException or IOException or PlayerPrefsException or InvalidDataException)
        {
            ClearPrint();
            albumError=album.unsaved;
            Debug.LogWarning("Campus photo could not be saved: "+e.Message);
        }
    }

    void AlbumInput(Keyboard k)
    {
        if (ui.Hit(AlbumClose) || k!=null && (k.escapeKey.wasPressedThisFrame || k.oKey.wasPressedThisFrame))
        { Turn(Page.Walking); return; }
        int index=-1;
        if (k!=null)
        {
            if (k.upArrowKey.wasPressedThisFrame || k.wKey.wasPressedThisFrame) index=(choice+Views.Length-1)%Views.Length;
            if (k.downArrowKey.wasPressedThisFrame || k.sKey.wasPressedThisFrame) index=(choice+1)%Views.Length;
        }
        for (int i=0;i<Views.Length;i++)
            if (ui.Hit(AlbumRow(i)) || k!=null && k[(Key)((int)Key.Digit1+i)].wasPressedThisFrame) index=i;
        if (index>=0) { OpenView(index); return; }
        if (ui.Hit(LightSwitch) || k!=null && k.nKey.wasPressedThisFrame) { OpenView(choice,!showNight); return; }
        if (!ui.Hit(Shutter) && !(k!=null && (k.enterKey.wasPressedThisFrame || k.eKey.wasPressedThisFrame))) return;
        var view=CurrentView;
        if (InFrame(view))
        {
            if (photograph) Turn(Page.Walking);
            else TakePhoto();
            return;
        }
        if (!view.Walk(trail)) { albumError=W.blocked; return; }
        supper.Stop();
        target=null;
        var d=view.Subject-view.Mark;
        Data.bearing=Repeat(Atan2(d.x,d.z)*Rad2Deg,360);
        dirty=true;
        Turn(Page.Walking);
        Tell(string.Format(album.walk,view.title));
    }

    void ViewMap(View view)
    {
        // Zoom a section of the actual printed map, keeping equal scales in x and z.
        var b=sheet.border.Bounds;
        float width=Min(106,b.size.x), depth=width*Picture.height/Picture.width;
        float x=Clamp(view.Mark.x-width*.5f,b.min.x,b.max.x-width);
        float z=Clamp(view.Mark.z-depth*.5f,b.min.z,b.max.z-depth);
        ui.Box(Picture,Wheat);
        ui.Crop(Picture,sheet.Ink,new Rect((x-b.min.x)/b.size.x,(z-b.min.z)/b.size.z,width/b.size.x,depth/b.size.z));
        var pin=new Vector2(Picture.x+(view.Mark.x-x)/width*Picture.width,Picture.yMax-(view.Mark.z-z)/depth*Picture.height);
        ui.Dot(pin,13,PaperWhite); ui.Dot(pin,10,Seal); ui.Dot(pin,4,Gold);
    }

    void AlbumPage()
    {
        ui.Dim();
        ui.Tab(new Rect(133,48,1014,620),PaperWhite);
        ui.Box(new Rect(133,48,10,620),Teal);
        ui.Text(sheet.title+"   /   "+album.title,new Rect(173,70,349,52),26,Navy,TextAnchor.MiddleLeft);
        var v=CurrentView;
        string location=v.owner.title+(v.floor>0?"  ·  "+v.floor+"F":"");
        ui.Text(location,new Rect(527,73,345,44),19,Teal,TextAnchor.MiddleLeft);
        ui.Text(showNight?album.night:album.day,new Rect(892,76,85,37),17,Rust);
        ui.Button(album.back,AlbumClose,false,16);
        ui.Box(new Rect(173,130,930,2),Rule);
        for (int i=0;i<Views.Length;i++)
        {
            var r=AlbumRow(i);
            bool on=choice==i;
            ui.Box(r,on?Navy:ui.Over(r)?Wheat:Alpha(Wheat,.34f));
            ui.Box(new Rect(r.x,r.y,5,r.height),prints[i]==3?Seal:prints[i]!=0?Teal:Fawn);
            ui.Text((i+1).ToString("00"),new Rect(r.x+11,r.y,40,r.height),15,on?Gold:Rust);
            ui.Text(Views[i].title,new Rect(r.x+58,r.y,166,r.height),18,on?PaperWhite:Navy,TextAnchor.MiddleLeft);
            string mark=prints[i] switch { 3=>album.both, 2=>album.dark, 1=>album.light, _=>InFrame(Views[i])?album.arrived:album.waiting };
            ui.Text(mark,new Rect(r.xMax-94,r.y,88,r.height),14,on?Gold:Teal);
        }
        ui.Box(new Rect(Picture.x-3,Picture.y-3,Picture.width+6,Picture.height+6),Navy);
        if (photograph) ui.Box(Picture,Color.white,photograph);
        else ViewMap(v);
        CampusStampBook.Write(ui,albumError??(photograph?v.memory:v.clue),new Rect(531,484,573,27),30,17);
        string verb=InFrame(v)?photograph?album.close:showNight?album.takeNight:album.takeDay:album.go;
        ui.Button((TouchDeck.Enabled?"":"N   ")+(showNight?album.seeDay:album.seeNight),LightSwitch,false,17);
        ui.Button((TouchDeck.Enabled?"":"Enter   ")+verb,Shutter,true,17);
        ui.Box(new Rect(173,613,930,1),Rule);
        int total=0;
        foreach (int bits in prints) total+=bits==3?2:bits!=0?1:0;
        ui.Text(string.Format(album.progress,PhotoCount,Views.Length,total,Views.Length*2),new Rect(173,617,352,40),16,Teal,TextAnchor.MiddleLeft);
        ui.Text(total==Views.Length*2?album.complete:album.tip,new Rect(530,617,574,40),16,Rust,TextAnchor.MiddleRight);
    }
}
