#!/bin/bash
# Build MusePrime (shihabx01/museprime @ 07fc4c5) as an Apple Silicon DMG on your own Mac.
# Needs: Xcode Command Line Tools, Node.js 22+, Rust (rustup). macOS 14+.
set -euo pipefail

echo "== Checking tools =="
xcode-select -p >/dev/null 2>&1 || { echo "Install Xcode Command Line Tools first: xcode-select --install"; exit 1; }
command -v node >/dev/null || { echo "Install Node.js 22+ first: https://nodejs.org"; exit 1; }
command -v cargo >/dev/null || { echo "Install Rust first: https://rustup.rs"; exit 1; }
node -v; cargo --version

WORK="$HOME/Projects/museprime-mac-build-src"
mkdir -p "$HOME/Projects"
if [ -d "$WORK/.git" ]; then
  cd "$WORK" && git fetch origin && git checkout 07fc4c59404a2217ce2239d2cf151775bcc84d6b
else
  git clone https://github.com/shihabx01/museprime.git "$WORK"
  cd "$WORK" && git checkout 07fc4c59404a2217ce2239d2cf151775bcc84d6b
fi

rustup target add aarch64-apple-darwin

cat > src-tauri/tauri.macos.conf.json <<'EOF'
{
  "bundle": {
    "externalBin": ["binaries/sing-box"],
    "macOS": {
      "minimumSystemVersion": "14.0",
      "signingIdentity": "-"
    }
  }
}
EOF

npm ci
node scripts/fetch-sing-box.mjs --targets aarch64-apple-darwin
npm run tauri -- build --target aarch64-apple-darwin --bundles dmg --config src-tauri/tauri.macos.conf.json --ci

DMG=$(find src-tauri/target/aarch64-apple-darwin/release/bundle/dmg -maxdepth 1 -name '*.dmg' | head -n 1)
echo ""
echo "== Done =="
echo "DMG: $WORK/$DMG"
hdiutil verify "$DMG"
shasum -a 256 "$DMG"
open "$(dirname "$DMG")"
echo "First launch: right-click MusePrime.app -> Open (ad-hoc signed, not notarized)."
