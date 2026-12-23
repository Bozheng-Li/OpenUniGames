using System;
using System.Collections;
using UnityEngine;

public partial class Letter
{
    IEnumerator StudyMenus()
    {
        title=true;
        yield return Photo("01-Cover");
        FrontAction(CoverKey.Files);
        yield return Photo("02-File");
        BackToCover();
        FrontAction(CoverKey.Options);
        yield return Photo("03-Settings");
        BackToCover();
        panel=true;
        yield return Photo("04-Pair");
        panel=false;
        StartTrip();
        yield return Photo("05-Street");
        PauseAtPage();
        yield return Photo("06-Leaf");
        PlayChoice(0);
        sights.Turn(1);
        yield return Photo("07-Far");
        sights.Turn(1);
        yield return Photo("08-Close");
        sights.Turn(1);
        yield return Photo("09-Follow");
        mail.stage=1;mail.part=3;
        P=Campus.Sites[1]+Vector3.forward*2.55f;
        View(1);
        Next();
        yield return Photo("10-Stamp");
        yield return Photo("11-Peel");
        yield return Photo("12-Stuck");
    }

    IEnumerator StudyMap()
    {
        UnfoldMap();
        yield return Photo("01-Campus");
        for(int d=1;d<sheet.districts.Length;d++)
        {
            MoveSheet(d);
            yield return Photo("02-Region"+d);
            foreach(var entry in sheet.Open.items)
            {
                var printed=sheet.Point(entry.at);
                if(sheet.Touch(printed)!=entry)
                    throw new InvalidOperationException("Unselectable on current sheet "+entry.id+" "+printed);
            }
        }
        sheet.Choose(sheet["Qianjiang"],true);
        yield return Photo("03-Zoom");
        if(sheet.Touch(sheet.Point(sheet.Current.at))!=sheet.Current)throw new InvalidOperationException("Map focus");
        MoveSheet(0);
        LastSeason();
        mail.keepsakes=15;
        yield return Photo("04-All");
        LeafTo(1);
        yield return Photo("05-Bookmarks");
        LeafTo(2);
        yield return Photo("06-Letter");
        FoldMap();
        yield return Photo("07-Hud");
    }

    IEnumerator StudySlit()
    {
        var slot=Atlas.site[0];
        var seam=South+slot.room;
        seam.y=.029f;
        mail.part=1;
        P=seam-Vector3.forward*1.41f;
        for(int i=0;i<4;i++)
        {
            P=seam-Vector3.forward*(4.06f-.76f*i)+Vector3.up*.43f;
            if(!Ground(P,out float height))throw new InvalidOperationException("No sill under foot "+P);
            P=new Vector3(P.x,height,P.z);
            yield return Photo("00-Under"+i);
        }
        P=seam-Vector3.forward*1.41f;
        if(!Ground(P,out float step))throw new InvalidOperationException("Missing low step "+P);
        P=new Vector3(P.x,step,P.z);
        yield return Photo("01-Approach");
        for(int i=0;i<99;i++)Walk(Vector3.forward,false,1f/180);
        if(Atlas.AtSlit(P)||P.z<seam.z-.53f||P.z>seam.z-.34f)
            throw new InvalidOperationException("Wrong stopping distance "+P);
        yield return Photo("02-Front");
        for(int i=0;i<54&&P.z<seam.z;i++)Walk(Vector3.forward,true,1f/180);
        if(!mail.throughSlot||side<.97f)throw new InvalidOperationException("Gate still closed "+P);
        for(int i=0;i<50;i++)Walk(Vector3.zero,false,1f/180);
        if(side<.97f)throw new InvalidOperationException("Unfolded between the leaves");
        yield return Photo("03-Edge");
        sights.Turn(1);
        yield return Photo("04-Far");
        sights.Turn(1);
        yield return Photo("05-Close");
        sights.Turn(1);
        for(int i=0;i<77;i++)Walk(Vector3.forward,false,1f/180);
        if(S!=1||side>.01f)throw new InvalidOperationException("No exit "+P+" "+S+" "+side);
        yield return Photo("06-Exit");
        var from=P;
        for(int i=0;i<5;i++)
        {
            P+=Vector3.forward*.69f;
            yield return Photo("06-Exit"+i);
        }
        P=from;
        for(int i=0;i<158;i++)Walk(Vector3.back,true,1f/180);
        if(P.z>seam.z-1)throw new InvalidOperationException("Reverse stopped "+P);
        yield return Photo("07-Back");
        foreach(float drift in new[]{-.49f,.49f})
        {
            P=seam+Vector3.right*drift-Vector3.forward*1.35f;
            side=0;
            for(int i=0;i<130;i++)Walk(Vector3.forward,true,1f/180);
            if(P.z<seam.z+1||Mathf.Abs(P.x-seam.x)>.03f)
                throw new InvalidOperationException("No lateral clearance "+P);
        }
        Debug.Log("SLIT full-width block, guided edge, release on seam, reverse and both shoulders passed");
    }

    IEnumerator StudyDesk()
    {
        P=South+Atlas.site[0].stop;
        Contact();
        yield return Photo("00-Bone");
        RingKey(0,true);
        yield return Photo("01-Miss");
        while(ring>0)RingKey(-1,false);
        yield return Photo("02-Point");
        RingKey(0,true);
        if(I!=1)throw new InvalidOperationException("Practice must open the gate");
        for(int span=0;span<11;span++)
        {
            mail.stage=span+1;mail.part=0;mail.bridges=span;mail.repairs=3;
            P=Goal;
            Contact();
            if(edit==null)throw new InvalidOperationException("No fold "+span+" "+P);
            edit.selected=edit.fold.Length-1;
            yield return Photo("03-Bridge"+(span+1).ToString("00"));
            while(!edit.Aligned())Rotate(edit.Hint());
            if(span==0||span==9)yield return Photo("04-Joined"+span);
            edit=null;
        }
        mail.stage=1;mail.bridges=1;
        P=Goal;
        UnsealPane();
        yield return Photo("05-Pane");
        for(int j=0;j<Campus.Ridge;j++)PrismControls(1,false,false,false,false);
        PrismControls(0,true,false,false,false);
        if(!pressAfterTurn)throw new InvalidOperationException("No motion before press");
        yield return Photo("06-Close");
        PrismControls(0,false,false,false,false);
        if(AlignPane||I!=1)throw new InvalidOperationException("Confirmation not retained while hinge was moving");
        for(int j=1;j<4;j++)
        {
            P=Goal;
            UnsealPane();
            yield return Photo("06-Pane"+j);
            ProvePane();
        }
        mail.stage=4;mail.part=1;mail.bridges=4;
        choice=0;
        P=Atlas.site[4].Waypoint;
        yield return Photo("07-First");
        mail.stage=10;mail.part=2;mail.bridges=10;choice=2;
        P=Atlas.site[10].Waypoint;
        yield return Photo("08-Last");
    }
}
