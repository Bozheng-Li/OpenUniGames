#!/bin/bash
# Install the local development IPA on its provisioned, paired USB iPad.
set -euo pipefail
umask 077
cd "$(dirname "$0")"
if [[ ! -f OrigamiCampus-iPad.ipa ]]; then cd ../Build/iOS; fi
archive=OrigamiCampus-iPad.ipa
appID=studio.paper.origamicampus
mode=${1:---install}
case "$mode" in
    --install|--check|--launch) ;;
    *) echo "Usage: $0 [--check|--install|--launch]" >&2; exit 2 ;;
esac

fail() { echo "$1" >&2; exit 1; }
command -v jq >/dev/null || fail "This Mac needs jq."
[[ -f "$archive" && -f "$archive.sha256" ]] || fail "Keep the IPA and its checksum together."
expected=$(awk -v name="$archive" '$2 == name {print $1}' "$archive.sha256")
actual=$(shasum -a 256 "$archive" | cut -d' ' -f1)
[[ "$actual" == "$expected" ]] || fail "IPA checksum mismatch."
scratch=$(mktemp -d "${TMPDIR:-/tmp}/OrigamiCampus.XXXXXXXX")
trap 'rm -rf "$scratch"' EXIT
ditto -x -k "$archive" "$scratch"
app="$scratch/Payload/OrigamiCampus.app"
codesign --verify --deep --strict "$app"
[[ $(plutil -extract CFBundleIdentifier raw "$app/Info.plist") == "$appID" ]] || fail "Unexpected bundle ID."
build=$(plutil -extract CFBundleVersion raw "$app/Info.plist")
profile="$scratch/profile.plist"
security cms -D -i "$app/embedded.mobileprovision" > "$profile"
plutil -extract ProvisionedDevices json "$profile" -o "$scratch/devices.json"
expiry=$(/usr/libexec/PlistBuddy -c 'Print :ExpirationDate' "$profile")
echo "Verified OrigamiCampus build $build. Provisioning expires $expiry."
if [[ "$mode" == --check ]]; then exit 0; fi

device=$(xcrun devicectl list devices -q -j /dev/stdout |
    jq -r --slurpfile allowed "$scratch/devices.json" '
    [.result.devices[]
       | select(.hardwareProperties.deviceType=="iPad"
              and .connectionProperties.transportType=="wired"
              and .connectionProperties.pairingState=="paired")
       | .hardwareProperties.udid as $id
       | select($allowed[0] | index($id)) | $id]
    | if length==1 then .[0] else empty end')
[[ -n "$device" ]] || fail "Connect and unlock the provisioned iPad by USB."
processes=$(xcrun devicectl device info processes --device "$device" -q -j /dev/stdout)
if jq -e 'any(.result.runningProcesses[]; ((.executable//"") | endswith("/OrigamiCampus")))' <<<"$processes" >/dev/null; then
    fail "Save and close the game on the iPad first."
fi
xcrun devicectl device install app --device "$device" --timeout 180 --quiet "$app"
xcrun devicectl device info apps --device "$device" -q -j /dev/stdout |
    jq -e --arg id "$appID" --arg v "$build" \
      'any(.result.apps[]; .bundleIdentifier==$id and .bundleVersion==$v)' >/dev/null
echo "Installed and verified build $build on the iPad."
if [[ "$mode" == --launch ]]; then
    xcrun devicectl device process launch --device "$device" --timeout 45 --quiet "$appID"
    echo "Game launched."
fi
