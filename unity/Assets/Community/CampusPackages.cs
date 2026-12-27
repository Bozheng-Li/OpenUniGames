using System;
using System.IO;
using System.Threading;
using System.Threading.Tasks;
using UnityEngine;
using UnityEngine.Networking;
using Entry=CampusDelivery.FileEntry;

// At most the current scene and a verified destination are mounted during a handoff.
internal static class CampusPackages
{
    static CampusDelivery delivery;
    static AssetBundle current, next;
    static string active, pending, source;
    static int timeout;
    static string Cache => Path.Combine(LocalRecords.Root,"Services",CampusDelivery.DirectoryName);
    internal static string Error {get;private set;}
    internal static bool Busy => cancellation!=null;
    internal static float Progress {get;private set;}
    static CancellationTokenSource cancellation;
    static MenuText T=>MenuText.Text;
    static bool IsWebGL => Application.platform==RuntimePlatform.WebGLPlayer;
    [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.AfterSceneLoad)]
    static void BootWebDelivery()
    {
        if(IsWebGL && delivery==null) Configure(CampusCatalog.Stock);
    }
    static string Cached(Entry entry)=>Path.Combine(Cache,entry.Name);
    internal static Entry Package(string scene)=>delivery==null?null:Array.Find(delivery.files,x=>x.scene==scene);
    internal static bool Ready(string scene)=>scene==active||scene==pending||Package(scene)==null && Application.CanStreamedLevelBeLoaded(scene);
    internal static bool Installed(Entry file)=>file!=null && (IsWebGL ? file.scene==active||file.scene==pending : File.Exists(Cached(file)));
    internal static bool Local => !IsWebGL && string.IsNullOrEmpty(source);
    internal static void Configure(CampusServices.Catalog stock)
    {
        if(delivery!=null)return;
        timeout=stock.installTimeout;
        if(timeout<=0)throw new InvalidDataException("Missing campus request timeout");
        source=Environment.GetEnvironmentVariable("CAMPUS_PACK_URL")??stock.deliveryUrl;
        delivery=new CampusDelivery{files=Array.Empty<Entry>()};
        if(Application.isEditor || Application.isMobilePlatform)return;
        if(IsWebGL){ _=ConfigureWebDeliveryAsync(); return; }
        var path=Path.Combine(Application.streamingAssetsPath,CampusDelivery.Index);
        if(!File.Exists(path))return;
        try { delivery=ParseDelivery(File.ReadAllText(path)); }
        catch(Exception ex) when(ex is IOException or InvalidDataException or UnauthorizedAccessException or ArgumentException)
        { Debug.LogWarning("Cannot read the campus delivery index: "+ex.Message); }
    }
    static CampusDelivery ParseDelivery(string json)
    {
        var index=JsonUtility.FromJson<CampusDelivery>(json);
        if(index?.files==null || !Array.TrueForAll(index.files,e=>e!=null&&CampusDoor.Scenes.Contains(e.scene)&&
            e.length>0 && System.Text.RegularExpressions.Regex.IsMatch(e.digest??"",@"\A[a-f0-9]{64}\z")))
            throw new InvalidDataException("Invalid build index");
        return index;
    }
    static async Task ConfigureWebDeliveryAsync()
    {
        string baseUrl=Application.streamingAssetsPath;
        if(string.IsNullOrEmpty(baseUrl))return;
        string indexUrl=baseUrl.TrimEnd('/')+"/"+CampusDelivery.Index;
        if(!Uri.TryCreate(indexUrl,UriKind.Absolute,out var uri)||!AllowedSource(uri))return;
        try
        {
            using var request=UnityWebRequest.Get(uri.AbsoluteUri);
            request.timeout=timeout;
            var op=request.SendWebRequest();
            while(!op.isDone)await Task.Yield();
            if(request.result!=UnityWebRequest.Result.Success)
            {
                Debug.LogWarning("Cannot fetch web campus delivery index: "+request.responseCode);
                return;
            }
            delivery=ParseDelivery(request.downloadHandler.text);
            Debug.Log("CAMPUS web delivery index loaded ("+delivery.files.Length+" packs)");
        }
        catch(Exception ex) when(ex is IOException or InvalidDataException or ArgumentException)
        { Debug.LogWarning("Cannot read web campus delivery index: "+ex.Message); }
    }
    internal static void Cancel()
    {
        cancellation?.Cancel();
        if(next)next.Unload(true);
        next=null;
        pending=Error=null;
    }
    internal static void Arrived(string scene)
    {
        if(scene!=active)
        {
            if(current)current.Unload(true);
            current=null;
            active=null;
            if(scene==pending){current=next;next=null;active=scene;pending=null;}
        }
        Cancel();
    }
    internal static void Remove(Entry entry)
    {
        if(IsWebGL || Busy || entry==null || entry.scene==active)return;
        Cancel();
        try { File.Delete(Cached(entry)); }
        catch(Exception e) when(e is IOException or UnauthorizedAccessException)
        { Error=T.deliveryFailed; Debug.LogWarning(e.Message); }
    }
    static async Task<bool> Verified(string path,Entry entry,CancellationToken token)
    {
        return await Task.Run(()=>File.Exists(path)&&new FileInfo(path).Length==entry.length &&
            CampusDelivery.Digest(path)==entry.digest,token);
    }
    static bool AllowedSource(Uri uri)
    {
#if CAMPUS_PLAYTEST
        if(uri.IsLoopback&&uri.Scheme==Uri.UriSchemeHttp)return true;
#endif
        if(IsWebGL && uri.IsLoopback && uri.Scheme==Uri.UriSchemeHttp)return true;
        return uri.Scheme==Uri.UriSchemeHttps;
    }
    static Uri WebPackUri(Entry entry)
    {
        Uri uri;
        if(!string.IsNullOrEmpty(source))
        {
            if(!Uri.TryCreate(source.TrimEnd('/')+"/",UriKind.Absolute,out var remote))
                throw new InvalidDataException("Expected HTTPS pack directory");
            uri=new Uri(remote,entry.Name);
        }
        else
        {
            string streaming=Application.streamingAssetsPath;
            if(string.IsNullOrEmpty(streaming) || !Uri.TryCreate(streaming.TrimEnd('/')+"/",UriKind.Absolute,out var baseUri))
                throw new InvalidDataException("Unavailable web pack base URL");
            uri=new Uri(baseUri,"../"+CampusDelivery.DirectoryName+"/"+entry.Name);
        }
        if(!AllowedSource(uri)||uri.Query.Length>0||uri.Fragment.Length>0||uri.UserInfo.Length>0)
            throw new InvalidDataException("Expected HTTPS pack directory");
        return uri;
    }
    static async Task<byte[]> DownloadWebBytes(Entry entry,CancellationToken token)
    {
        var uri=WebPackUri(entry);
        using var request=UnityWebRequest.Get(uri.AbsoluteUri);
        request.timeout=timeout;
        var operation=request.SendWebRequest();
        while(!operation.isDone)
        {
            if(token.IsCancellationRequested || request.downloadedBytes>(ulong)entry.length)
            {
                request.Abort();
                token.ThrowIfCancellationRequested();
                throw new InvalidDataException("Package too large");
            }
            Progress=.85f*(entry.length>0?Math.Min(1f,(float)request.downloadedBytes/entry.length):request.downloadProgress);
            await Task.Yield();
        }
        if(request.result!=UnityWebRequest.Result.Success)
            throw new IOException("Campus request failed: "+request.responseCode);
        return request.downloadHandler.data;
    }
    static async Task Transfer(Entry entry,string temp,CancellationToken token)
    {
        if(Local)
        {
            var baseDir=Directory.GetParent(Application.dataPath);
            if(Application.platform==RuntimePlatform.OSXPlayer)baseDir=baseDir.Parent;
            var path=Path.Combine(baseDir.FullName,CampusDelivery.DirectoryName,entry.Name);
            if(!File.Exists(path))throw new FileNotFoundException("No matching offline campus file",entry.Name);
            await Task.Run(async ()=>{
                using var input=File.OpenRead(path);
                if(input.Length!=entry.length)throw new InvalidDataException("Incomplete local package");
                using var output=File.Create(temp);
                await input.CopyToAsync(output,81920,token);
            },token);
            return;
        }
        if(!Uri.TryCreate(source.TrimEnd('/')+"/",UriKind.Absolute,out var uri)||!AllowedSource(uri)||
            uri.Query.Length>0||uri.Fragment.Length>0||uri.UserInfo.Length>0)throw new InvalidDataException("Expected HTTPS pack directory");
        using var request=new UnityWebRequest(new Uri(uri,entry.Name).AbsoluteUri,UnityWebRequest.kHttpVerbGET);
        request.downloadHandler=new DownloadHandlerFile(temp){removeFileOnAbort=true};
        request.timeout=timeout;
        var operation=request.SendWebRequest();
        while(!operation.isDone)
        {
            if(token.IsCancellationRequested || request.downloadedBytes>(ulong)entry.length)
            {
                request.Abort();
                token.ThrowIfCancellationRequested();
                throw new InvalidDataException("Package too large");
            }
            Progress=.85f*request.downloadedBytes/entry.length;
            await Task.Yield();
        }
        if(request.result!=UnityWebRequest.Result.Success)throw new IOException("Campus request failed: "+request.responseCode);
    }
    internal static async Task Prepare(Entry entry)
    {
        if(Busy||entry==null||Ready(entry.scene))return;
        Cancel();
        using var sourceToken=cancellation=new CancellationTokenSource();
        var token=sourceToken.Token;
        Progress=0;
        string path=Cached(entry), temp=path+"."+Guid.NewGuid().ToString("N")+".part";
        AssetBundle opened=null;
        try
        {
            if(IsWebGL)
            {
                var bytes=await DownloadWebBytes(entry,token);
                Progress=.86f;
                if(bytes==null || bytes.LongLength!=entry.length || CampusDelivery.Digest(bytes)!=entry.digest)
                    throw new InvalidDataException("Campus checksum mismatch");
                token.ThrowIfCancellationRequested();
                Progress=.94f;
                var memOp=AssetBundle.LoadFromMemoryAsync(bytes);
                while(!memOp.isDone)await Task.Yield();
                opened=memOp.assetBundle;
            }
            else
            {
                Directory.CreateDirectory(Cache);
                if(!await Verified(path,entry,token))
                {
                    token.ThrowIfCancellationRequested();
                    await Transfer(entry,temp,token);
                    Progress=.86f;
                    if(!await Verified(temp,entry,token))throw new InvalidDataException("Campus checksum mismatch");
                    token.ThrowIfCancellationRequested();
                    if(File.Exists(path))File.Replace(temp,path,null);
                    else File.Move(temp,path);
                }
                token.ThrowIfCancellationRequested();
                Progress=.94f;
                var operation=AssetBundle.LoadFromFileAsync(path);
                while(!operation.isDone)await Task.Yield();
                opened=operation.assetBundle;
            }
            token.ThrowIfCancellationRequested();
            string[] paths=opened?opened.GetAllScenePaths():null;
            if(paths?.Length!=1 || paths[0]!="Assets/Scenes/"+entry.scene+".unity")
                throw new InvalidDataException("Unexpected campus scene");
            next=opened;
            pending=entry.scene;
            opened=null;
            Progress=1;
            Debug.Log("CAMPUS mounted "+entry.scene);
        }
        catch(OperationCanceledException){ Debug.Log("Campus install cancelled"); }
        catch(Exception e)
        {
            Error=e is FileNotFoundException?T.deliveryMissing:T.deliveryFailed;
            Debug.LogWarning("Campus installation failed for "+entry.scene+": "+e.Message);
        }
        finally
        {
            cancellation=null;
            if(opened)opened.Unload(true);
            try { if(File.Exists(temp))File.Delete(temp); }
            catch(Exception e) when(e is IOException or UnauthorizedAccessException){Debug.LogWarning(e.Message);}
        }
    }
}
