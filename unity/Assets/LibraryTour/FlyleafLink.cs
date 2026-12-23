internal sealed partial class ExploreMode
{
    partial void LibraryOnFoot(ref bool allowed)
    {
        if(voyage!=null && voyage.Riding)allowed=false;
    }
}
