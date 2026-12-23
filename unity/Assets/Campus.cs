using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;
public sealed partial class Campus {
 public static Vector3[] Sites=>CampusAtlas.Current.centres;
 static readonly System.Lazy<string[]> cachedNames = new(() => new string[] {StoryText.Get("Campus.001"),StoryText.Get("Campus.002"),StoryText.Get("Campus.003"),StoryText.Get("Campus.004"),StoryText.Get("Campus.005"),StoryText.Get("Campus.006"),StoryText.Get("Campus.007"),StoryText.Get("Campus.008"),StoryText.Get("Campus.009"),StoryText.Get("Campus.010"),StoryText.Get("Campus.011"),StoryText.Get("Campus.012")});
 public static string[] Names => CampusServices.Landmarks ?? cachedNames.Value;
 public Crease[] bridges=new Crease[11];public Transform[] land=new Transform[11],wings=new Transform[2],faces=new Transform[4],swans=new Transform[5],bits=new Transform[11];
 readonly Transform[,] sunHeads=new Transform[3,8];
 public Transform tip,boat,clock,dust,roof,library,marker,gate,shutters,board,stamp;readonly Transform root;
 public static int End(int i)=>i==10?3:i+1;
 public Campus(Transform parent,int done){root=parent;Random.InitState(1711);CollectModels();
 var bindings=models["Bindings"];
 for(int i=0;i<rollers.Length;i++)rollers[i]=new Roller(bindings,i);
 for(int j=0;j<11;j++){
 var pos=Sites[j];var t=land[j]=Group(parent,pos.x,0,pos.z,Names[j]);
 bits[j]=Group(t);bits[j].localPosition=CampusAtlas.Current.site[j].disc+V(0,.46f);Oval(bits[j],0,0,0,.23f,.23f,Gold);Oval(bits[j],0,0,-.02f,.165f,.165f,Cream);
 bridges[j]=new Crease(bindings,CampusAtlas.Current.road[j],j<done,j);
 }
 Gate();Pyramid();Lake();Clock();School();Birds();Sunflowers();Track();Trees();Science();Books();marker=Group(root);Ring(marker,0,.59f,Gold,24);tip=Cut(marker,0,.75f,0,Red,-.22f,.25f,0,0,.22f,.25f);
 }
 static void Ring(Transform p,float y,float r,string c,int n=64){for(int i=0;i<n;i++){float a=2*PI*i/n;Box(p,r*Sin(a),y,r*Cos(a),r*6.1f/n,.022f,.049f,c).localEulerAngles=V(0,a*Rad2Deg);}}
}
