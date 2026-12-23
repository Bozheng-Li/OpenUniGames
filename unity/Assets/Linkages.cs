using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

public sealed partial class Crease {
    // Each pair is one-way: a later fold can always be fine-tuned on its own.
    [System.Serializable]
    public struct Link
    {
        public int driver, follower, sign;
    }
    readonly Link[] links;
    public bool Linked=>links.Length>0;
    public string Legend {
        get {
            string line="";
            foreach(var pair in links)line+=$"{pair.driver+1}→{pair.follower+1}"+(pair.sign>0?StoryText.Get("Linkages.001"):StoryText.Get("Linkages.002"))+"  ";
            return line;
        }
    }
    public float Preview(int index,float delta){
        float step=Clamp(fold[selected]+delta,-2,2)-fold[selected];
        if(index==selected)return fold[index]+step;
        foreach(var pair in links)if(pair.driver==selected&&pair.follower==index)
            return Clamp(fold[index]+pair.sign*step,-2,2);
        return fold[index];
    }
    public int CheckSolutions(){
        int[] original=(int[])fold.Clone();int choice=selected;
        int count=1;for(int i=0;i<fold.Length;i++)count*=5;
        var expected=new int[fold.Length];
        try{
            for(int key=0;key<count;key++){
                int digits=key;
                for(int j=0;j<fold.Length;j++){fold[j]=digits%5-2;digits/=5;}
                for(int n=0;n<4*fold.Length&&!Aligned();n++){
                    int step=Hint();
                    for(int j=0;j<fold.Length;j++)expected[j]=RoundToInt(Preview(j,step));
                    Turn(step);
                    for(int j=0;j<fold.Length;j++)if(expected[j]!=fold[j])return -1;
                }
                if(!Aligned())return -1;
            }
            return count;
        }finally{original.CopyTo(fold,0);selected=choice;}
    }
}
