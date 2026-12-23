using System;
using UnityEngine;
using UnityEngine.InputSystem;

// Bind these actions only while a book is open. They never change a binding
// on the player's existing action asset.
internal sealed class LibraryKeys : IDisposable
{
    readonly InputAction call,movie;
    readonly InputActionMap map = new("Library");
    internal Vector2 Motion { get; private set; }

    internal LibraryKeys(Action<string> press)
    {
        call=new InputAction("Enter library", InputActionType.Button, "<Keyboard>/l");
        call.performed+=_=>press("visit");
        call.Enable();
        movie=new InputAction("Screen library short",InputActionType.Button,"<Keyboard>/y");
        movie.performed+=_=>press("movie");
        movie.Enable();
        void Bind(string name,params string[] keys)
        {
            var action=map.AddAction(name,InputActionType.Button);
            foreach(string path in keys)
                action.AddBinding(path.StartsWith("<") ? path : "<Keyboard>/"+path);
            action.performed+=_=>press(name);
        }
        Bind("use","e","enter","<Gamepad>/buttonSouth");
        Bind("return","escape","<Gamepad>/buttonEast");
        Bind("listen","space","<Gamepad>/buttonNorth");
        Bind("back","leftArrow","<Gamepad>/leftShoulder");
        Bind("ahead","rightArrow","<Gamepad>/rightShoulder");
        Bind("next","n","<Gamepad>/buttonWest");
        Bind("free","f");
        Bind("captions","c");
        Bind("hide","h");
        Bind("sound","m");
        Bind("night","t");
        Bind("again","r");
        Bind("notes","tab","<Gamepad>/select");
        Bind("first","g");
        Bind("guide","l");
        for(int i=0;i<=5;i++) Bind(i.ToString(),i.ToString());
        var move=map.AddAction("Walk",InputActionType.Value);
        move.AddCompositeBinding("2DVector")
            .With("Up","<Keyboard>/w").With("Down","<Keyboard>/s")
            .With("Left","<Keyboard>/a").With("Right","<Keyboard>/d");
        move.AddCompositeBinding("2DVector")
            .With("Up","<Keyboard>/upArrow").With("Down","<Keyboard>/downArrow")
            .With("Left","<Keyboard>/leftArrow").With("Right","<Keyboard>/rightArrow");
        move.AddBinding("<Gamepad>/leftStick");
        move.AddBinding("<Gamepad>/dpad");
        move.performed+=ctx=>Motion=Vector2.ClampMagnitude(ctx.ReadValue<Vector2>(),1);
        move.canceled+=_=>Motion=Vector2.zero;
    }

    internal void Focus(bool active)
    {
        if(active){call.Disable();map.Enable();}
        else {map.Disable();call.Enable();}
        Motion=Vector2.zero;
    }

    public void Dispose()
    {
        call.Dispose();
        movie.Dispose();
        map.Dispose();
    }
}
