#!/bin/bash
# Install the local ARM64 APK on one authorized, physical USB device.
set -euo pipefail
cd "$(dirname "$0")"
if [[ ! -f OrigamiCampus.apk ]]; then cd ../Build/Android; fi
apk=OrigamiCampus.apk
app=studio.paper.origamicampus
mode=${1:---install}
case "$mode" in
    --check|--verify|--install|--launch) ;;
    *) echo "Usage: $0 [--check|--verify|--install|--launch]" >&2; exit 2 ;;
esac
fail() { echo "$1" >&2; exit 1; }
[[ -f "$apk" && -f "$apk.sha256" ]] || fail "Keep the APK and its checksum together."
expected=$(awk -v name="$apk" '$2 == name {print $1}' "$apk.sha256")
actual=$(shasum -a 256 "$apk" | cut -d' ' -f1)
[[ "$actual" == "$expected" ]] || fail "APK checksum mismatch."
echo "Local APK verified."
if [[ "$mode" == --check ]]; then exit 0; fi

export PATH="$PATH:$HOME/Library/Android/sdk/platform-tools:$HOME/.local/bin"
command -v adb >/dev/null || fail "This Mac needs Android platform-tools."
phone() { adb -d "$@"; }
[[ "$(phone get-state)" == device ]] || fail "Connect one authorized USB Android device."
[[ "$(phone shell getprop ro.kernel.qemu | tr -d '\r')" != 1 ]] || fail "Use a physical device."
[[ "$(phone shell getprop ro.product.cpu.abilist)" == *arm64-v8a* ]] || fail "ARM64 is required."

matches() {
    local installed digest
    installed=$(phone shell pm path "$app" | tr -d '\r' | sed -n 's/^package:\(.*\/base\.apk\)$/\1/p') || return 1
    [[ "$installed" == /data/app/*/"$app"-*/base.apk || "$installed" == /data/app/"$app"-*/base.apk ]] || return 1
    [[ "$installed" =~ ^[a-zA-Z0-9_./+=~-]+$ ]] || return 1
    digest=$(phone shell sha256sum "$installed" | cut -d' ' -f1) || return 1
    [[ "$digest" == "$expected" ]]
}
running() { phone shell pidof "$app" >/dev/null; }
if matches; then
    echo "Installed APK matches. No reinstall needed."
elif [[ "$mode" == --verify ]]; then
    fail "Matching APK not found. Nothing changed."
else
    if running; then fail "Save and close the game on the device before upgrading."; fi
    phone install -r "$apk"
    matches || fail "Installed APK could not be verified."
    echo "Installed and verified."
fi
if [[ "$mode" == --launch ]] && ! running; then
    phone shell am start -W -n "$app/com.unity3d.player.UnityPlayerGameActivity"
fi
