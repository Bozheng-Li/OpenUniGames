public partial class Letter
{
    bool changingPage;

    internal void CloseWanderSlip()
    {
        changingPage=false;
        enabled=true;
    }
}
