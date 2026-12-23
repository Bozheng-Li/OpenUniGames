using System;
using System.Collections;
using UnityEngine;
using static Paper;
using static Campus;
using static UnityEngine.Mathf;

public partial class Letter
{
    IEnumerator TestSeal()
    {
        int before=I;
        RepairWord(0,0,0,true,false,false,false);
        if(!Mending||I!=before)throw new InvalidOperationException("Damaged card posted");
        int cap=EndStop;
        PutMark(1);
        RepairWord(0,0,0,false,false,true,false);
        if(mail.pull!=0)throw new InvalidOperationException("Crease did not rewind");
        if(I==1)
        {
            RepairWord(1,0,0,false,false,false,false);
            if(mail.pull!=0)throw new InvalidOperationException("Wrong side pressed");
        }
        for(int j=0;j<cap;j++)
        {
            RepairWord(I==1?(j%2==0?-1:1):I==2?1:0,-1,1,false,false,false,false);
            campus.ArrangeWords(Cards,SealProgress,1f/60);
            if(!campus.CheckSky())throw new InvalidOperationException("Loose strip on snow card");
            if(j==cap/2-1&&albumDirectory!=null)yield return Photo($"10-Mending{I}");
        }
        RepairWord(0,0,0,true,false,false,false);
        if(Mending||Cards!=before+1)throw new InvalidOperationException("Lost seal");
        Debug.Log($"REPAIRED card {before} with {cap} stops and undo");
    }

    void TestRise()
    {
        campus.RaisePaper(0,1);
        for(int j=0;j<170;j++)
        {
            campus.RaisePaper(1,1f/60);
            campus.CheckTowers();
        }
        if(campus.Erected<1||!campus.CheckSky())throw new InvalidOperationException("Hinges left open");
        Debug.Log("SCIENCE 6 wall runs with 52 segmented leaves, 26 couplers, 52 shutters and 52 ties aligned at 170 samples");
    }

    IEnumerator InspectInnovation()
    {
        var site=Atlas.site[9];
        Vector3 At(float x,float y=0,float z=0)=>site.At(V(x,y,z));
        yield return Study("10-Closed",At(4.643f,7.612f,-16.522f),At(-.81f,6.773f,6.184f),47);
        yield return Study("10-Damage",At(-.776f,1.628f,-5.907f),At(.041f,1.053f,.537f),41);
        for(int i=0;i<4;i++)
        {
            if(!WalkTo(Goal))yield break;
            Contact();
            if(i<=1)
            {
                if(Mending)throw new InvalidOperationException("Missing jump or sidestep");
                if(i==0)Jump();
                for(int j=0;j<14;j++)Walk(Vector3.zero,i==1,1f/60);
                Contact();
            }
            if(!Mending)throw new InvalidOperationException($"Could not grab corner {i}");
            yield return Photo($"10-Card{i}");
            yield return TestSeal();
        }
        yield return new WaitForSeconds(.633f);
        yield return Study("10-Hinge",At(-16.59f,14.627f,-.121f),At(-5.553f,9.47f,8.01f),49);
        yield return new WaitForSeconds(.684f);
        yield return Study("10-Rise",At(16.993f,13.53f,-14.253f),At(1.766f,11.241f,7.473f),48);
        yield return new WaitForSeconds(1.347f);
        TestRise();
        yield return Study("10-Skyline",At(1.562f,14.754f,-35.863f),At(0,14.36f,5.827f),46);
        yield return Study("10-High",At(-23.11f,33.761f,-29.454f),At(-.472f,12.747f,6.142f),52);
        if(!WalkTo(At(4.733f,0,-.332f)))yield break;
        yield return Study("10-South",At(-.776f,1.628f,-5.907f),At(.041f,1.053f,.537f),41);
        yield return Study("10-Back",At(16.317f,16.432f,44.613f),At(1.455f,14.767f,9.18f),54);
        if(!WalkTo(At(4.711f,0,-.249f))||!WalkTo(At(4.914f,0,2.085f)))yield break;
        for(int i=1;i>=0;i--)
        {
            float x=i==1?4.983f:-2.385f;
            var q=At(x,0,2.435f);
            if(!WalkTo(q)||!WalkTo(At(x,0,5.738f)))yield break;
            yield return Photo($"10-Entry{i}");
            var at=campus.exhibit[i].position;
            if(!WalkTo(at-site.Orient(V(0,0,1.387f))))yield break;
            if(!WindUp()||NearDevice()!=i)throw new InvalidOperationException("Device did not start");
            yield return Photo($"10-Room{i}");
            yield return Study($"10-Machine{i}",at+site.Orient(V(-1.539f,1.186f,-.738f)),at+V(0,.524f),43);
            if(!WalkTo(At(x,0,5.582f))||!WalkTo(q))yield break;
        }
        var gate=site.Entrance;
        var front=At(site.Local(gate).x,0,2.343f);
        if(!WalkTo(front)||!WalkTo(gate)||!WalkTo(site.origin+site.room))yield break;
        if(P.y<1.244f)throw new InvalidOperationException("Walked below wide stairs");
        yield return Photo("10-Landing");
        var north=At(site.Local(gate).x,0,14.343f);
        if(!WalkTo(north)||!WalkTo(front))yield break;
        if(P.y>.13f)throw new InvalidOperationException("Steps never came down");
        Debug.Log("LAB two workrooms, both exhibits and both directions through the undercroft");
    }
}
