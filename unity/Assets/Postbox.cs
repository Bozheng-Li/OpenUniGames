using System;
using System.Net;
using System.Net.NetworkInformation;
using System.Net.Sockets;
using System.Text;
using System.Threading.Tasks;
using UnityEngine;

// One private two-seat room. Poll on the game thread; never block rendering on I/O.
internal sealed class Postbox : IDisposable {
    const int Limit=8192;
    readonly byte[] input=new byte[Limit];
    readonly byte[] output=new byte[Limit*4];
    int used,pending;
    TcpListener listener;
    TcpClient peer;
    Task connection;
    float deadline;
    readonly string hello;
    public string Invitation {get; private set;}="";
    public bool Hosting=>listener!=null;
    public bool Ready {get;private set;}
    public int Port=>((IPEndPoint)listener.LocalEndpoint).Port;

    static string Greeting(string code) => "OrigamiCampus/2/"+CampusServices.Scope+"/"+code;

    internal static bool Local(IPAddress ip){
        var b=ip.GetAddressBytes();
        return b.Length==4&&(b[0]==127||b[0]==10||b[0]==192&&b[1]==168||b[0]==172&&b[1]>=16&&b[1]<=31||b[0]==169&&b[1]==254);
    }
    public Postbox(int testPort=0,string testCode=null){
        bool loopbackOnly=testPort!=0;
        var address=IPAddress.Loopback;
        foreach(var device in NetworkInterface.GetAllNetworkInterfaces()){
            if(device.OperationalStatus!=OperationalStatus.Up)continue;
            foreach(var entry in device.GetIPProperties().UnicastAddresses){
                if(!Local(entry.Address)||IPAddress.IsLoopback(entry.Address))continue;
                address=entry.Address;break;
            }
            if(!IPAddress.IsLoopback(address))break;
        }
        var code=testCode??Guid.NewGuid().ToString("N").Substring(0,8);
        hello=Greeting(code);
        listener=new TcpListener(loopbackOnly?IPAddress.Loopback:IPAddress.Any,testPort);listener.Server.Ttl=1;listener.Start(2);
        Invitation=$"{address}:{Port}/{code}";
    }
    public Postbox(string invitation){
        var fields=invitation.Trim().Split(':','/');
        if(fields.Length!=3||!IPAddress.TryParse(fields[0],out var ip)||!Local(ip)||!ushort.TryParse(fields[1],out var port)||port==0||fields[2].Length!=8||!uint.TryParse(fields[2],System.Globalization.NumberStyles.HexNumber,null,out _))throw new FormatException();
        hello=Greeting(fields[2].ToLowerInvariant());
        // Keep invitations on a directly attached IPv4 network, even for private address ranges.
        peer=new TcpClient(AddressFamily.InterNetwork);
        peer.Client.Ttl=1;
        connection=peer.ConnectAsync(ip,port);deadline=Time.realtimeSinceStartup+8;
    }
    public void Send(string line){
        if(pending+Encoding.UTF8.GetByteCount(line)+1>output.Length)throw new TimeoutException();
        pending+=Encoding.UTF8.GetBytes(line,0,line.Length,output,pending);output[pending++]=10;
        Flush();
    }
    void Flush(){
        if(pending==0)return;
        int n=peer.Client.Send(output,0,pending,SocketFlags.None,out var error);
        if(error==SocketError.WouldBlock)return;
        if(error!=SocketError.Success||n<=0)throw new SocketException((int)error);
        pending-=n;Buffer.BlockCopy(output,n,output,0,pending);
    }
    public void Poll(Action<string> receive){
        float now=Time.realtimeSinceStartup;
        if(Ready&&listener!=null&&listener.Pending())listener.AcceptTcpClient().Close();
        if(peer==null){
            if(!listener.Pending())return;
            peer=listener.AcceptTcpClient();peer.Client.Ttl=1;deadline=now+5;
            if(!Local(((IPEndPoint)peer.Client.RemoteEndPoint).Address)){Drop();return;}
            peer.NoDelay=true;peer.Client.Blocking=false;
        }
        if(now>deadline)throw new TimeoutException();
        if(connection!=null){
            if(!connection.IsCompleted)return;
            connection.GetAwaiter().GetResult();connection=null;peer.NoDelay=true;peer.Client.Blocking=false;Send(hello);
        }
        Flush();
        for(int i=0;i<8&&peer.Client.Poll(0,SelectMode.SelectRead);i++){
            int n=peer.Client.Receive(input,used,Limit-used,SocketFlags.None);
            if(n==0)throw new SocketException((int)SocketError.ConnectionReset);
            used+=n;int start=0;
            for(int j=0;j<used;j++){
                if(input[j]!=10)continue;
                var line=Encoding.UTF8.GetString(input,start,j-start);start=j+1;
                if(Ready)receive(line);
                else {
                    if(line!=hello)throw new FormatException();
                    if(Hosting)Send(hello);
                    Ready=true;
                }
                deadline=now+10;
            }
            used-=start;if(used==Limit)throw new FormatException();
            Buffer.BlockCopy(input,start,input,0,used);
        }
    }
    public void Drop(){peer?.Close();peer=null;used=pending=0;Ready=false;}
    public void Dispose(){Drop();listener?.Stop();}
}
