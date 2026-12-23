using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

internal sealed partial class ReadingStage
{
    readonly byte[] speech = Resources.Load<TextAsset>("GuideBook/Speech").bytes;
    float words;
    static float Glide(float s) => Lerp(s,SmoothStep(0,1,s),.57f);

    internal void Proof(int index)
    {
        if (index>3) { Film(new[]{27.88f,34.97f,45.23f,55.13f,78.13f}[index-4]);return; }
        Open(0);
        float t = index==2?13f:index==3?87:25;
        LightRoom(index==2?1:index==3?2:0);
        switch(index)
        {
            case 0: View(V(-1.6f,7.4f,-29.1f),V(0,5.88f,5.2f),50);break;
            case 1: View(V(-12,24.1f,-28.7f),V(-1,4.41f,4.86f),46.2f);break;
            case 2: View(V(-12.65f,8.86f,-22.5f),V(-7.32f,5.33f,4.5f),49.6f);break;
            default: View(V(-19,23.42f,-34.65f),V(-6,5.52f,4.66f),47f);break;
        }
        Cat(V(-5.8f,.06f,-4.03f),2.01f,Yeye.Pose.Joy,t);
        Move(t);
    }

    internal void Film(float t)
    {
        CloseReader();
        filming=true;
        float syllable=Clamp(t*24,0,speech.Length-2);
        int n=FloorToInt(syllable);
        words=Lerp(speech[n],speech[n+1],syllable-n)/255f;
        if (t>=26 && t<84) { InsideShot(t); return; }
        Open(0);
        LightRoom(t>=84 ? 2 : t<24 ? 1 : 0);
        bool tall=lens.aspect<1;
        if (t<8)
        {
            float u=Glide(t/8);
            if(tall)
                View(Vector3.Lerp(V(-6,3.1f,-31),V(1.2f,5.85f,-16.56f),u),
                    Vector3.Lerp(V(-3,4.36f,2.3f),V(0,4.41f,5.5f),u),Lerp(79,68,u));
            else
                View(Vector3.Lerp(V(-4.56f,3.07f,-31.5f),V(1.97f,6.51f,-22.941f),u),
                    Vector3.Lerp(V(-1.24f,5.47f,4),V(-.24f,5.09f,5.5f),u),Lerp(49.8f,48.1f,u));
            Cat(V(-5.51f+u*3.71f,.033f,-8.7f+u*2.86f),tall?2.69f-u*.56f:2.14f-u*.37f,
                t>6?Yeye.Pose.Joy:Yeye.Pose.Stroll,t*5.67f);
        }
        else if (t<11)
        {
            float u=Glide((t-8)/3);
            View(Vector3.Lerp(V(2.5f,9.41f,-8.34f),V(-.98f,7.93f,-8.66f),u),
                V(0,.47f,ClockZ),tall?82:46.5f);
            Cat(V(3.704f-u*.96f,.052f,-4.295f-u*.985f),1.154f,Yeye.Pose.Wonder,t);
        }
        else if (t<13)
        {
            float u=Glide((t-11)/2);
            if (tall)
                View(Vector3.Lerp(V(-8,6.26f,-17.7f),V(-8.72f,6.15f,-18.64f),u),
                   Vector3.Lerp(V(-4.9f,2.26f,-.74f),V(-15.33f,5.37f,1),u),83);
            else
                View(Vector3.Lerp(V(-7.72f,5.61f,-16.1f),V(-9.56f,5.41f,-16.9f),u),
                    Vector3.Lerp(V(-5.21f,2.72f,.33f),V(-11.9f,5.74f,.49f),u),55);
            Cat(V(-5.21f,.046f,-4.11f),1.8f,Yeye.Pose.Peel,t);
        }
        else if (t<16)
        {
            float u=Glide((t-13)/3);
            View(Vector3.Lerp(V(-11.83f,6.4f,-13.56f),V(-15.08f,7.96f,-9.82f),u),
                 Vector3.Lerp(V(-19.08f,7.54f,1),V(-20.1f,8.41f,1),u),tall?59:46);
            Cat(default,0,Yeye.Pose.Tilt,t);
        }
        else if(t<20)
        {
            float u=Glide((t-16)/4);
            View(Vector3.Lerp(V(6.81f,2.52f,-5.36f),V(9.66f,2.46f,-1.82f),u),
                Vector3.Lerp(V(14.31f,1.94f,4.62f),V(14.95f,1.49f,4.18f),u),tall?70:48);
            Cat(Vector3.Lerp(V(9.55f,.036f,.32f),V(11.88f,.036f,2.73f),u),
                1.26f,t>19?Yeye.Pose.Peel:Yeye.Pose.Stroll,t*8);
        }
        else if(t<24)
        {
            float u=Glide((t-20)/4);
            View(Vector3.Lerp(V(7.61f,2.7f,-1.43f),V(5.28f,2.18f,4.16f),u),
                Vector3.Lerp(V(5.11f,1.93f,9.38f),V(5,1.42f,10.19f),u),tall?75:53);
            Cat(Vector3.Lerp(V(7.03f,.041f,4.86f),V(5.08f,.121f,9.43f),u),
                1.27f,Yeye.Pose.Stroll,t*9);
        }
        else if (t<26)
        {
            float u=(t-24)*.5f;
            View(V(-1.2f+u*1.46f,6.3f,-27.8f+u*4.1f),V(0,6.12f,5),tall?83:49.5f);
            Cat(V(4.6f,0,6.41f+u*2),1.8f,Yeye.Pose.Stroll,t*6);
        }
        else
        {
            float u=SmoothStep(0,1,(t-84)/6);
            if (tall)
                View(Vector3.Lerp(V(-11.3f,12.41f,-37.3f),V(-16.9f,20.4f,-53.66f),u),
                    Vector3.Lerp(V(-5.36f,6.24f,4.4f),V(-4.5f,5.27f,4.1f),u),79);
            else
                View(Vector3.Lerp(V(-6,14.21f,-27.6f),V(-17,22.9f,-38.3f),u),
                    Vector3.Lerp(V(-1.1f,8.18f,4.4f),V(-5,7.94f,4.02f),u),50);
            Cat(V(0,.04f,-6.875f),2.45f,Yeye.Pose.Joy,t);
        }
        Move(t);
    }
    partial void InsideShot(float t);
}
