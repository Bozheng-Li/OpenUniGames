using System;
using System.Runtime.InteropServices;
using UnityEngine;

internal static class LegacyRecords
{
    internal static bool Retired => Read(LocalRecords.Prefix+"Foldbook.Memory.1") != null ||
        Read(LocalRecords.Prefix+"Foldbook.Memory.1.previous") != null;

    internal static string Read(string key)
    {
        if (PlayerPrefs.HasKey(key))
            return PlayerPrefs.GetString(key,PlayerPrefs.GetInt(key).ToString());
#if UNITY_STANDALONE_OSX && !UNITY_EDITOR
        return MacString(key);
#else
        return null;
#endif
    }

#if UNITY_STANDALONE_OSX && !UNITY_EDITOR
    // The earlier macOS player stored strings in its own preferences domain.
    // Only read the requested key. Never modify that domain or enumerate private letters.
    const string Core = "/System/Library/Frameworks/CoreFoundation.framework/CoreFoundation";
    const uint Utf8 = 0x08000100;
    [DllImport(Core)] static extern IntPtr CFStringCreateWithCString(IntPtr allocator,string text,uint encoding);
    [DllImport(Core)] static extern IntPtr CFPreferencesCopyAppValue(IntPtr key,IntPtr app);
    [DllImport(Core)] static extern IntPtr CFGetTypeID(IntPtr obj);
    [DllImport(Core)] static extern IntPtr CFStringGetTypeID();
    [DllImport(Core)] static extern IntPtr CFNumberGetTypeID();
    [DllImport(Core)] static extern byte CFNumberGetValue(IntPtr number,IntPtr kind,out int value);
    [DllImport(Core)] static extern IntPtr CFStringGetLength(IntPtr value);
    [DllImport(Core)] static extern byte CFStringGetCString(IntPtr value,IntPtr buffer,IntPtr count,uint encoding);
    [DllImport(Core)] static extern void CFRelease(IntPtr obj);

    static string MacString(string name)
    {
        var key = CFStringCreateWithCString(IntPtr.Zero,name,Utf8);
        var app = CFStringCreateWithCString(IntPtr.Zero,"studio.xiasha.foldbook",Utf8);
        IntPtr value = IntPtr.Zero, buffer = IntPtr.Zero;
        try
        {
            value = CFPreferencesCopyAppValue(key,app);
            if (value == IntPtr.Zero) return null;
            if (CFGetTypeID(value)==CFNumberGetTypeID() && CFNumberGetValue(value,(IntPtr)3,out int number)!=0)
                return number.ToString();
            if (CFGetTypeID(value) != CFStringGetTypeID()) return null;
            int capacity = checked(CFStringGetLength(value).ToInt32()*4+1);
            buffer = Marshal.AllocHGlobal(capacity);
            return CFStringGetCString(value,buffer,(IntPtr)capacity,Utf8) == 0 ? null : Marshal.PtrToStringUTF8(buffer);
        }
        finally
        {
            if (buffer != IntPtr.Zero) Marshal.FreeHGlobal(buffer);
            if (value != IntPtr.Zero) CFRelease(value);
            CFRelease(key);
            CFRelease(app);
        }
    }
#endif
}
