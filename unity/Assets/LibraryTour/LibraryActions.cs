using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

internal sealed partial class ReadingStage
{
    ExploreWalker reader;
    Vector3 lastPosition;
    int lastRoom = -1;

    internal void CloseReader()
    {
        if (reader==null) return;
        reader.Dispose();
        reader=null;
        lastRoom=-1;
    }

    void ShowReader(Vector3 at,int index,float leap,bool dark)
    {
        guide.root.gameObject.SetActive(false);
        if(reader==null)
        {
            // The room's walk grid supplies the floor. Do not sample campus geometry here.
            reader=new ExploreWalker(root,lens,null);
            reader.SetRoomLayer(Layer);
        }
        bool snap=index!=lastRoom;
        reader.Draw(at,leap,0,snap?Vector3.zero:at-lastPosition,dark,
            snap ? 1 : Time.unscaledDeltaTime,null,index==0?2.14f:1.58f);
        lastRoom=index;
        lastPosition=at;
    }

    internal void Explore(int index,bool dark,float t,float action,Vector3 position)
    {
        filming=false;
        Open(index);
        LightRoom(index==0?(dark?2:1):3);
        device=action;
        words=0;
        if(index>0) grid[index].gameObject.SetActive(true);
        if(entrances[index]) entrances[index].gameObject.SetActive(position.z<Threshold-.09f);
        if(index==4)
        {
            newsCopy.gameObject.SetActive(action>=0 && action<2.52f);
            if(action>=0)
            {
                float f=SmoothStep(0,1,action*1.8f);
                newsCopy.position=Vector3.Lerp(V(.58f,1.023f,5.29f),position+V(-.613f,.98f,-.281f),f);
                newsCopy.rotation=Quaternion.Euler(16-29*f,11*Sin(action*4),23-21*f);
            }
        }
        if(index==6)
        {
            terminalPage.gameObject.SetActive(action>=0);
            terminalPage.localScale=V(1,Max(.01f,SmoothStep(0,1,action*2.93f)),1);
        }
        bool hop=(index==0 || index==6) && action>=0 && action<1.68f;
        ShowReader(position,index,hop?.16f*Max(0,Sin(action*5)):0,dark);
        Move(t);
        if (index==0 && action>=0)
        {
            secondHand.localRotation=Quaternion.Euler(0,t*6+104+360*SmoothStep(0,1,action*.71f),0);
            minuteHand.localRotation=Quaternion.Euler(0,248+t*.1f+30*SmoothStep(0,1,action*.71f),0);
        }
    }

    partial void RoomAction(float t)
    {
        foreach(var rig in readers)
        {
            if (rig.leaf!=page) continue;
            float beat=t*1.243f+rig.beat;
            rig.hinge.localEulerAngles=V(19+5.5f*Sin(beat),Sin(beat*.7f)*6,Sin(beat*.44f)*3);
        }
        foreach(var book in turning)
        {
            if (book.leaf!=page) continue;
            float f=Repeat(t+book.beat,5.36f);
            float turn=SmoothStep(.05f,.91f,Clamp01((f-2.32f)*1.343f));
            book.hinge.localEulerAngles=V(0,0,5+169*turn);
        }
        if(page==1)
        {
            float a=device;
            bool visit=filming;
            float u=visit?SmoothStep(0,1,(t-26)/2.07f):1;
            float v=visit?SmoothStep(0,1,(t-28.11f)/2.5f):1;
            student.localPosition=visit && t<30.5f?V(.025f,.037f,-3.809f+2.851f*u+4.14f*v):V(5.613f,.012f,3.131f);
            student.localEulerAngles=V(0,visit?180-22*Sin(PI*u):158);
            float scan=a<0?0:SmoothStep(0,1,(a-.27f)*2.19f)*(1-SmoothStep(0,1,(a-2.351f)*2.39f));
            for(int i=0;i<wings.Count;i++)
            {
                wings[i].localEulerAngles=V(0,(i==0?-87:87)*scan);
                signals[i].localScale=Vector3.one*(scan>.2f?1:.37f);
            }
            visitingCard.gameObject.SetActive(a>=0 && a<1.14f);
            float tap=a<0?0:Sin(PI*Clamp01(a/1.14f));
            visitingCard.localPosition=Vector3.Lerp(V(.318f,1.248f,-1.196f),V(.634f,1.183f,-.48f),tap);
            visitingCard.localEulerAngles=V(36*(1-tap),-14*tap,0);
        }
        if(device<0) return;
        float arc=Sin(PI*Clamp01(device/2.19f));
        switch(page)
        {
            case 2:
                checkout.localPosition=V(1.335f,1.149f+.169f*arc,.143f+.24f*arc);
                checkout.localEulerAngles=V(7*arc,26*arc,0);
                break;
            case 4:
                copySheet.localPosition=V(5.241f,.84f,5.58f-.568f*SmoothStep(0,1,device*.736f));
                break;
            case 5:
                scienceBook.localPosition=V(.634f+.719f*arc,1.127f+.194f*arc,7.413f-.732f*arc);
                scienceBook.localEulerAngles=V(0,62*arc,10*arc);
                break;
            case 6:
                mouseHand.localPosition=V(4.929f+.143f*arc,.897f,6.967f+.041f*Sin(device*4));
                break;
        }
    }
}
