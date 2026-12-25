using System;
using System.Collections.Generic;
using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;
using Object=UnityEngine.Object;

/// <summary>Each pose is assembled on the flat master before the coloured layers bend together.</summary>
public sealed partial class Yeye : IDisposable
{
    public enum Pose { Stroll, Wonder, Tilt, Joy, Stretch, Tie, Bone, Peel, Push, Sail, Read, Write, Hand }
    public readonly Transform root;
    readonly Transform body,card,roll,shadow,glint;
    readonly Transform face,tail,knot,mouth,lip,folder,pencil,book,thread,end,cover,page;
    readonly Vector3 headPivot=new(0,.685f,0);
    readonly Quaternion coverHome,pageHome;
    readonly float phase;
    readonly Transform[] scarf=new Transform[4];
    readonly float[] wave=new float[4];
    readonly Limb[] leftRight=new Limb[2];
    readonly MaterialPropertyBlock surface=new();
    readonly List<MeshRenderer> layers=new(15),loose=new(7);
    readonly Dictionary<Material,Material> sheets=new();
    static readonly int FromWorld=Shader.PropertyToID("_FromWorld");
    static readonly int ToWorld=Shader.PropertyToID("_ToWorld");
    static readonly int Coil=Shader.PropertyToID("_Coil");
    static readonly int Arc=Shader.PropertyToID("_Arc");
    static readonly int Cutout=Shader.PropertyToID("_Mask");

    sealed class Limb
    {
        public Transform arm,paw,ear,eye,brow;
        public Vector3 ankle,pupil,arch;
        public float lift;
    }

    int coatSkin;
    public Yeye(bool partner=false) : this(partner?1:0) { }
    internal Yeye(int skin)
    {
        coatSkin=skin;
        bool partner=skin==1;
        phase=partner?2.137f:0;
        string name=PaperCast.Cats[skin];
        root=Group(null,0,0,0,name);
        body=Group(root,0,0,0,"Spine");
        shadow=Oval(root,.118f,.053f,-.092f,.5f,.212f,Brown,true);
        glint=Box(body,0,.067f,-.124f,1.3f,.046f,.02f,Cream);
        var source=PaperCase.Read;
        card=Mount(PaperCast.Master(skin),name,body,Vector3.zero);
        var ink=Resources.Load<Shader>("CatPaper");
        if(!ink)throw new InvalidOperationException("Missing fold shader");
        surface.SetFloat(Cutout,0);
        Transform Part(string key,bool bends=true)
        {
            var joint=card.Find(name+"_"+key);
            if(!joint)throw new InvalidOperationException("Missing cat joint "+key);
            var r=joint.GetComponent<MeshRenderer>();
            r.SetPropertyBlock(surface);

            var palette=r.sharedMaterials;
            for(int k=0;k<palette.Length;k++)
            {
                var stock=palette[k];
                if(!sheets.TryGetValue(stock,out var turn))
                {
                    turn=new Material(stock){shader=ink};
                    sheets.Add(stock,turn);
                }
                palette[k]=turn;
            }
            r.sharedMaterials=palette;
            var volume=r.localBounds;
            volume.Expand(new Vector3(1.68f,3.18f,2.24f));
            r.localBounds=volume;
            (bends?layers:loose).Add(r);
            return joint;
        }

        Part("Body");
        Part("Stamp");
        var head=Part("Head");
        face=Group(card,headPivot.x,headPivot.y,headPivot.z,"Head pivot");
        void JoinHead(Transform t)
        {
            t.SetParent(face,false);
            t.localPosition-=headPivot;
        }
        JoinHead(head);
        mouth=Part("Mouth");
        lip=Part("Lip");
        JoinHead(mouth);
        JoinHead(lip);
        knot=Part("Knot");
        tail=Part("Tail",false);
        for(int i=0;i<scarf.Length;i++)scarf[i]=Part("Scarf"+i,false);
        for(int i=0;i<2;i++)
        {
            string side=i==0?"L":"R";
            var limb=leftRight[i]=new Limb
            {
                arm=Part("Arm"+side),paw=Part("Leg"+side,false),ear=Part("Ear"+side),
                eye=Part("Eye"+side),brow=Part("Brow"+side)
            };
            JoinHead(limb.ear);
            JoinHead(limb.eye);
            JoinHead(limb.brow);
            limb.ankle=limb.paw.localPosition;
            limb.pupil=limb.eye.localPosition;
            limb.arch=limb.brow.localPosition;
        }

        var tools=source.tools;
        roll=Mount(tools,(skin%2==0?"Orange":"Teal")+"Roll",body,V(0,.428f),V(0,24));
        folder=Mount(tools,"BoneFolder",leftRight[1].arm,V(-.089f,-.188f,-.022f),V(0,0,68));
        pencil=Mount(tools,"Pencil",leftRight[0].arm,V(.089f,-.188f,-.024f),V(0,0,-68));
        book=Mount(tools,"PocketBook",card,V(0,.536f,-.263f),V(-14));
        thread=Mount(tools,"Thread",leftRight[0].arm,V(.089f,-.19f,-.024f),V(0,0,-61));
        end=thread.Find("Thread_End");
        cover=book.Find("PocketBook_Cover");
        page=book.Find("PocketBook_Page");
        coverHome=cover.localRotation;
        pageHome=page.localRotation;
        foreach(var t in new[]{roll,folder,pencil,book,thread,glint})t.gameObject.SetActive(false);
    }

    // All four Blender masters share the same scored joints. Replace just the printed pieces so
    // the bridge, rope, book and existing move state continue to point to the same pivots.
    internal void WearCoat(int skin)
    {
        if(coatSkin==skin)return;
        string name=PaperCast.Cats[skin];
        var master=PaperCast.Master(skin);
        foreach(var layer in layers)Swap(layer);
        foreach(var layer in loose)Swap(layer);
        void Swap(MeshRenderer layer)
        {
            string suffix=layer.name.Substring(layer.name.IndexOf('_'));
            layer.GetComponent<MeshFilter>().sharedMesh=master.Part(name+suffix).GetComponent<MeshFilter>().sharedMesh;
        }
        root.name=name;
        coatSkin=skin;
    }

    static Transform Mount(PaperModel model,string key,Transform parent,Vector3 where,Vector3 angle=default)
    {
        var cut=Object.Instantiate(model.Part(key),parent,false);
        cut.name=key;
        cut.localPosition=where;
        cut.localRotation=Quaternion.Euler(angle);
        return cut;
    }

    public void Dispose()
    {
        foreach(var ink in sheets.Values)if(ink)Object.Destroy(ink);
        sheets.Clear();
        if(root)Object.Destroy(root.gameObject);
    }

    public Vector3 Paw=>thread.gameObject.activeInHierarchy?end.position:leftRight[0].arm.TransformPoint(V(.089f,-.19f,-.024f));
    public float Heel=>body.localPosition.y;
    public Quaternion Step=>leftRight[0].paw.localRotation;
}
