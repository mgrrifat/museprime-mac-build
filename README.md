# MusePrime macOS DMG build

Builds an Apple Silicon (arm64) `.dmg` of [shihabx01/museprime](https://github.com/shihabx01/museprime)
(pinned commit `07fc4c59404a2217ce2239d2cf151775bcc84d6b`, version 0.9.5) on a GitHub
`macos-15` runner, because upstream only publishes Windows / Android / iOS builds and
macOS is source-build only.

The workflow checks out the upstream source, fetches the darwin-arm64 `sing-box`
sidecar, builds with Tauri (`aarch64-apple-darwin`, `dmg` bundle, ad-hoc signing),
verifies the DMG with `hdiutil verify`, and publishes it as a release on this repo.

Requires macOS 14+. The app is ad-hoc signed and not notarized, so on first launch
right-click `MusePrime.app` and choose **Open**.

## Clean + redesign build

`remove-telemetry-update.py` strips telemetry recording/flushing and diagnostic
upload from the pinned upstream source before building, and repoints the
in-app updater from the developer repo to this repo, so updates install
directly from here (workflow publishes `latest.json` + `.app.tar.gz`). `redesign.py` applies the Emerald & Champagne design layer
(deep emerald + champagne gold, warm porcelain / green-black themes),
inspired by the design systems in GitHub's awesome-design lists
(Apple HIG, Radix, Primer, Carbon). Both scripts assert every edit, so the
build fails loudly if upstream code drifts.
