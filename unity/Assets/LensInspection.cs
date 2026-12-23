using System.Collections;
using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;
using static Campus;

public partial class Letter
{
    static bool CheckZoom()
    {
        float reference=0;
        foreach(int frames in new[]{30,60,144})
        {
            var test=new BookLens();
            test.Roll(1);
            if(test.Zoom>=1||test.Size!=1)return false;
            for(int j=0;j<frames/2;j++)test.Advance(1f/frames);
            if(reference>0&&Abs(test.Size-reference)>.0001f)return false;
            reference=test.Size;
            test.Roll(-1);
            if(Abs(test.Zoom-1)>.001f)return false;
            test.Turn(1);
            if(test.Zoom<=1.5f)return false;
            test.Turn(1);
            if(test.Zoom>=.8f)return false;
            test.Turn(1);
            if(test.Mode!=0||Abs(test.Zoom-1)>.001f)return false;
            Vector3 lag=Vector3.zero;
            for(int j=1;j<=frames*2;j++)
                lag=Vector3.Lerp(lag,V(300f*j/frames),1-Exp(-8f/frames));
            float pixels=600-lag.x;
            Debug.Log($"RIG response {frames}Hz {pixels:F2} px");
            if(pixels<32||pixels>38)return false;
        }
        return true;
    }

    IEnumerator InspectLens()
    {
        mail.stage=12;
        mail.part=0;
        mail.repairs=3;
        mail.bridges=11;
        mail.bits=2047;
        foreach(var b in campus.bridges)
        {
            for(int i=0;i<b.fold.Length;i++)b.fold[i]=b.pattern[i]-(i==0?0:b.pattern[i-1]);
            b.bound=true;
            b.Pose(1,true);
        }
        foreach(int n in new[]{0,1,2,4,10})
        {
            P=Sites[n]+Atlas.site[n].entry;
            if(n==4||n==10)P=StopPoint(n);
            if(n==2)P=Atlas.road[1].centre;
            if(Ground(P,out float h,true))P=V(P.x,h,P.z);
            for(int i=0;i<3;i++)
            {
                View(1);
                yield return Photo($"Lens-{n:00}-{i}");
                var q=cam.WorldToViewportPoint(P+V(0,.81f));
                float d=Vector3.Distance(cam.transform.position,P);
                Debug.Log($"RIG site {n} lens {i} viewport {q} distance {d:F2}");
                if(q.z<=0||q.x is <.1f or >.9f||q.y is <.115f or >.87f)throw new System.InvalidOperationException("Cat outside camera margins");
                sights.Turn(1);
            }
        }
    }
}
