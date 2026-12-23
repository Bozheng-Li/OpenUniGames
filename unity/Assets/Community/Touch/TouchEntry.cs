using UnityEngine;
using static ExploreJournal;

// A single native text session belongs to its field until Done or Cancel.
internal static class TouchEntry
{
    static TouchScreenKeyboard input;
    static string owner,original;

    internal static bool Busy=>input!=null && input.status==TouchScreenKeyboard.Status.Visible;
    // Landscape keyboards may cover the original field. Mirror the live text
    // above them without opening another input session.
    internal static void Draw(ExploreJournal ui,TouchText words)
    {
        string label=owner switch
        {
            "ReaderID"=>Edition.Text.name,
            "Letter"=>words.letter,
            _=>words.invite
        };
        string line=(input.text??"").Replace('\n',' ').Replace('\r',' ');
        if(line.Length>24)
        {
            int index=line.Length-24;
            if(char.IsLowSurrogate(line[index]))index++;
            line="…"+line.Substring(index);
        }
        var area=new Rect(212,42,856,94);
        ui.Tab(area,PaperWhite);
        ui.Box(new Rect(area.x,area.y,6,area.height),Paper.Dye(Paper.Red));
        ui.Text(label,new Rect(226,53,154,72),21,Teal);
        ui.Box(new Rect(392,112,638,2),Gold);
        ui.Text(line,new Rect(394,52,644,62),24,Navy,TextAnchor.MiddleLeft);
    }

    internal static void Close()
    {
        if(input!=null)input.active=false;
        input=null;
        owner=original=null;
    }

    internal static string Field(string name,Rect area,string value,int limit,GUIStyle style,bool multiline=false,bool readOnly=false)
    {
        if(!TouchDeck.Enabled || !TouchScreenKeyboard.isSupported)
            return multiline ? GUI.TextArea(area,value,limit,style) : GUI.TextField(area,value,limit,style);
        if(owner==name && input!=null)
        {
            var status=input.status;
            value=status==TouchScreenKeyboard.Status.Canceled?original:input.text;
            if(status!=TouchScreenKeyboard.Status.Visible)Close();
        }
        GUI.Label(area,value,style);
        if(!readOnly && TouchDeck.Button(area) && !Busy)
        {
            original=value;
            owner=name;
            input=TouchScreenKeyboard.Open(value,TouchScreenKeyboardType.Default,false,multiline,false,false,"",limit);
        }
        return value;
    }
}
