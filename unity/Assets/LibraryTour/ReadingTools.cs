using UnityEngine;
using static Paper;

internal sealed partial class ReadingStage
{
    Transform newsCopy,terminalPage;
    void MakeNews(Transform parent)
    {
        var page=new BookStock("Loose journal");
        for(int k=-1;k<=1;k+=2)
        {
            var cover=page.At(0,0,0,18*k);
            cover.Box(k*.196f,0,0,.387f,.483f,.029f,"fff0c8");
            cover.Box(k*.196f,.154f,-.019f,.289f,.052f,.013f,k>0?Marine:Plum);
            for(int j=0;j<6;j++)
                cover.Box(k*.196f,.068f-j*.042f,-.021f,.263f,.015f,.012f,Marine);
        }
        newsCopy=page.Print(parent);
        newsCopy.gameObject.SetActive(false);
    }

    void MakeScreen(Transform parent)
    {
        var screen=new BookStock("Catalogue in use");
        screen.Box(0,0,0,.646f,.359f,.012f,Pine);
        screen.Box(-.083f,.027f,-.011f,.14f,.164f,.015f,Cream);
        screen.Box(.083f,.027f,-.011f,.14f,.164f,.015f,Cream);
        screen.Box(0,-.118f,-.013f,.263f,.019f,.017f,Gold);
        terminalPage=screen.Print(parent);
        terminalPage.localPosition=V(4.544f,1.254f,7.209f);
        terminalPage.localEulerAngles=V(-6);
        terminalPage.gameObject.SetActive(false);
    }
}
