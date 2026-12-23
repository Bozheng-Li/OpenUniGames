using System;
using System.IO;
using UnityEditor;
using UnityEngine;
using static UnityEngine.Mathf;
using Random=System.Random;

/// <summary>Weave the paper rolls once. The normal asset workflow preserves edits to the .mat and .png files.</summary>
public static class Stocks
{
    const string Grains=Press.Studio+"/Grains";
    const string Materials=Press.Studio+"/Resources/Stocks";
    const int S=512;

    readonly struct Grade
    {
        public readonly string name;
        public readonly float scale,tilt,grain,roughness,transmission,opacity,shine,glow,flute,fibre;
        public Grade(string name, float scale, float tilt, float fibre, float grain, float roughness,
            float transmission,float opacity=1, float shine=0, float glow=0,float flute=0)
        {
            this.name=name;
            this.scale=scale;
            this.tilt=tilt;
            this.fibre=fibre;
            this.grain=grain;
            this.roughness=roughness;
            this.transmission=transmission;
            this.opacity=opacity;
            this.shine=shine;
            this.glow=glow;
            this.flute=flute;
        }
    }

    static readonly Grade[] grades={
        new("Card",.84f,.48f,8,.128f,.94f,.04f),
        new("Origami",1.18f,.88f,5,.11f,.81f,.23f),
        new("Corrugated",.58f,1.57f,15,.19f,1f,.02f, flute:21),
        new("Kraft",.78f,1.21f,18,.205f,.99f,.04f),
        new("Cellophane",.43f,.78f,22,.055f,.57f,.74f,.33f,.3f),
        new("Frost",1.32f,.16f,3,.175f,.89f,.6f,.65f,.07f),
        new("Gold",1.17f,.07f,20,.14f,.7f,.08f,shine:.53f),
        new("Washi",.71f,2.1f,24,.215f,.88f,.41f,.83f),
        new("Torn",1.02f,1.72f,19,.235f,1,.13f),
        new("Punched",.93f,.82f,6,.165f,.96f,.06f),
        new("Stationery",.83f,.02f,11,.1f,.83f,.15f),
        new("Book",1.33f,1.4f,9,.136f,.92f,.21f),
        new("Lamplight",.9f,.68f,12,.105f,.91f,.26f,glow:1),
        new("Window",.6f,1.56f,21,.077f,.73f,.22f,shine:.23f,glow:.8f),
        new("Ripple",.64f,.05f,38,.16f,.84f,.42f,.64f,.2f),
        new("Leaf",.96f,1.29f,14,.15f,.88f,.28f),
        new("Snow",.91f,1.03f,4,.124f,1,.32f),
        new("Tracing",1.31f,.48f,13,.041f,.69f,.78f,.084f,.13f)
    };

    static void Clouds(Random rng,float[] field,int grid,float amount)
    {
        var nodes=new float[grid*grid];
        for(int i=0;i<nodes.Length;i++)nodes[i]=(float)(rng.NextDouble()-.5)*amount;
        for(int y=0;y<S;y++)
        {
            float fy=y*grid/(float)S;
            int a=(int)fy*grid,b=(a+grid)%nodes.Length;
            float v=SmoothStep(0,1,fy-(int)fy);
            for(int x=0;x<S;x++)
            {
                float fx=x*grid/(float)S;
                int i=(int)fx,j=(i+1)%grid;
                float u=SmoothStep(0,1,fx-i);
                field[y*S+x]+=Lerp(Lerp(nodes[a+i],nodes[a+j],u),Lerp(nodes[b+i],nodes[b+j],u),v);
            }
        }
    }

    static byte Value(float v) => (byte)Clamp(RoundToInt(255*v),0,255);

    static void Weave(string path,Grade spec,int seed)
    {
        var src=new Texture2D(S,S,TextureFormat.RGB24,false,true);
        var rng=new Random(seed);
        var field=new float[S*S];
        var strands=new float[S*S];
        Clouds(rng,field,8,.24f);
        Clouds(rng,field,37,.29f);
        Clouds(rng,field,132,.44f);
        for(int n=0;n<19000;n++)
        {
            float x=rng.Next(S),y=rng.Next(S),ang=spec.tilt+(float)(rng.NextDouble()-.5)*(n%6==0?PI:1.17f);
            float dx=Cos(ang),dy=Sin(ang);
            int length=3+(int)(rng.NextDouble()*spec.fibre*1.92);
            float pigment=(float)(rng.NextDouble()-.49)*.92f;
            for(int t=0;t<length;t++)
            {
                x+=dx;
                y+=dy+.079f*Sin(t*.61f);
                int i=FloorToInt(x),j=FloorToInt(y);
                float u=x-i,v=y-j,m=pigment*Min(1,Min(t,length-t)*.46f);
                int a=i&(S-1),b=(i+1)&(S-1),c=(j&(S-1))*S,d=((j+1)&(S-1))*S;
                strands[a+c]+=m*(1-u)*(1-v);
                strands[b+c]+=m*u*(1-v);
                strands[a+d]+=m*(1-u)*v;
                strands[b+d]+=m*u*v;
            }
        }
        var colors=new Color32[S*S];
        for(int k=0;k<colors.Length;k++)
        {
            float x=(k%S)/(float)S;
            float fluting=spec.flute>0?.17f*Sin(x*PI*2*spec.flute):0;
            float pulp=field[k]+fluting+(float)(rng.NextDouble()-.5)*.53f;
            colors[k]=new Color32(Value(.5f+pulp),Value(.5f+strands[k]),Value(.5f+field[k]+strands[k]*.36f),255);
        }
        src.SetPixels32(colors);
        File.WriteAllBytes(path,src.EncodeToPNG());
        UnityEngine.Object.DestroyImmediate(src);
    }

    public static Material Get(string stock)
    {
        var mat=AssetDatabase.LoadAssetAtPath<Material>($"{Materials}/{stock}.mat");
        if(!mat)throw new FileNotFoundException($"Paper roll missing: {stock}");
        return mat;
    }

    public static void Ensure(bool reprint)
    {
        Directory.CreateDirectory(Grains);
        Directory.CreateDirectory(Materials);
        for(int i=0;i<grades.Length;i++)
        {
            string path=$"{Grains}/{grades[i].name}.png";
            if(reprint||!File.Exists(path))Weave(path,grades[i],1911+37*i);
        }
        AssetDatabase.Refresh();
        foreach(var g in grades)
        {
            string path=$"{Materials}/{g.name}.mat";
            var m=AssetDatabase.LoadAssetAtPath<Material>(path);
            if(m&&!reprint)continue;
            string texturePath=$"{Grains}/{g.name}.png";
            var importer=(TextureImporter)AssetImporter.GetAtPath(texturePath);
            importer.sRGBTexture=false;
            importer.textureCompression=TextureImporterCompression.Uncompressed;
            importer.wrapMode=TextureWrapMode.Repeat;
            importer.mipmapEnabled=true;
            importer.filterMode=FilterMode.Trilinear;
            importer.anisoLevel=4;
            importer.SaveAndReimport();
            var shader=Shader.Find(g.opacity<1?"Foldbook/Veil":"Foldbook/Fibres");
            if(!shader)throw new InvalidOperationException($"Shader missing for {g.name}");
            if(ShaderUtil.ShaderHasError(shader))
            {
                foreach(var msg in ShaderUtil.GetShaderMessages(shader))
                    Debug.LogError($"Shader error {msg.file} line {msg.line}: {msg.message}");
                throw new InvalidOperationException($"Check {shader.name}");
            }
            bool create=!m;
            if(create)m=new Material(shader){name=g.name};
            else m.shader=shader;
            m.enableInstancing=true;
            m.mainTexture=AssetDatabase.LoadAssetAtPath<Texture2D>(texturePath);
            m.mainTextureScale=new Vector2(g.scale,g.scale);
            m.SetFloat("_Grain",g.grain);
            m.SetFloat("_Roughness",g.roughness);
            m.SetFloat("_Transmit",g.transmission);
            m.SetFloat("_Brass",g.shine);
            m.SetFloat("_Glow",g.glow);
            m.SetFloat("_Opacity",g.opacity);
            m.SetFloat("_Water",g.name=="Ripple"?1:0);
            m.SetFloat("_Wind",g.name=="Leaf"?1:0);
            if(create)AssetDatabase.CreateAsset(m,path);
            else EditorUtility.SetDirty(m);
        }
        AssetDatabase.SaveAssets();
    }
}
