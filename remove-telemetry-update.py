#!/usr/bin/env python3
"""Remove telemetry, diagnostic upload, and update-check from MusePrime source.

Applied to the pinned upstream checkout (07fc4c5) before building.
Every edit is asserted; the build fails loudly if upstream code drifts.
"""
import pathlib
import sys

ROOT = pathlib.Path.cwd()


def edit(rel: str, pairs: list[tuple[str, str]]) -> None:
    p = ROOT / rel
    s = p.read_text()
    for old, new in pairs:
        if old not in s:
            sys.exit(f"PATCH FAILED: pattern not found in {rel}:\n{old[:200]}")
        s = s.replace(old, new, 1)
    p.write_text(s)
    print(f"patched {rel} ({len(pairs)} edits)")


# --- Telemetry: hard-off, no recording, no flushing, no diagnostic upload ---
edit("src-tauri/src/observability.rs", [
    (
        "static TELEMETRY_ENABLED: AtomicBool = AtomicBool::new(true);",
        "static TELEMETRY_ENABLED: AtomicBool = AtomicBool::new(false);",
    ),
    (
        "  TELEMETRY_ENABLED.store(enabled, Ordering::Relaxed);",
        "  TELEMETRY_ENABLED.store(false, Ordering::Relaxed); // telemetry removed in this build",
    ),
    (
        "pub fn record_feature(feature: &str) {\n",
        "pub fn record_feature(feature: &str) {\n  let _ = feature;\n  return; // telemetry removed in this build\n",
    ),
])

# flush_telemetry_once / submit_diagnostic_report_to_server: early return.
p = ROOT / "src-tauri/src/observability.rs"
s = p.read_text()
marker = ") -> Result<usize, String> {\n"
assert marker in s, "flush_telemetry_once signature not found"
s = s.replace(marker, marker + "  return Ok(0); // telemetry removed in this build\n", 1)
marker2 = ") -> Result<String, String> {\n  let clean_base"
assert marker2 in s, "submit_diagnostic_report_to_server signature not found"
s = s.replace(
    marker2,
    ') -> Result<String, String> {\n  return Err("Diagnostic upload removed in this build".to_string());\n  #[allow(unreachable_code)]\n  let clean_base',
    1,
)
p.write_text(s)
print("patched observability flush/diagnostic early returns")

# --- Default setting: telemetry off ---
edit("src-tauri/src/storage.rs", [
    ("      telemetry_enabled: true,", "      telemetry_enabled: false,"),
])

# --- Update check / install: never contact GitHub, never install ---
edit("src-tauri/src/updater.rs", [
    (
        "pub async fn check_for_updates(app: &AppHandle) -> Result<UpdateCheckResult, String> {\n",
        "pub async fn check_for_updates(app: &AppHandle) -> Result<UpdateCheckResult, String> {\n"
        "  let _ = app;\n"
        "  // Update check removed in this build: never contact GitHub.\n"
        "  return Ok(UpdateCheckResult {\n"
        "    current_version: env!(\"CARGO_PKG_VERSION\").to_string(),\n"
        "    latest_version: env!(\"CARGO_PKG_VERSION\").to_string(),\n"
        "    has_update: false,\n"
        "    release_notes: String::new(),\n"
        "    pub_date: None,\n"
        "    download_url: None,\n"
        "    sha256: None,\n"
        "    filename: None,\n"
        "    size: None,\n"
        "    release_page_url: String::new(),\n"
        "  });\n",
    ),
])

p = ROOT / "src-tauri/src/updater.rs"
s = p.read_text()
idx = s.find("pub async fn download_and_install_update(")
assert idx >= 0, "download_and_install_update not found"
brace = s.find("{\n", idx)
assert brace >= 0
s = s[: brace + 2] + '  return Err("Update install removed in this build".to_string());\n' + s[brace + 2 :]
p.write_text(s)
print("patched updater download/install early return")

# --- Frontend: no telemetry calls, no auto/manual update check, default off ---
edit("src/main.ts", [
    (
        '  void invoke("record_telemetry_feature", { feature: clean }).catch(() => {});',
        "  void clean; // telemetry removed in this build",
    ),
    (
        "async function runCheckForUpdates(silent: boolean): Promise<void> {\n",
        "async function runCheckForUpdates(silent: boolean): Promise<void> {\n  void silent;\n  return; // update check removed in this build\n",
    ),
    (
        "async function maybeAutoCheckForUpdates(): Promise<void> {\n",
        "async function maybeAutoCheckForUpdates(): Promise<void> {\n  return; // update check removed in this build\n",
    ),
    (
        "telemetryEnabled: state.settings.telemetryEnabled ?? true,",
        "telemetryEnabled: state.settings.telemetryEnabled ?? false,",
    ),
])

print("All telemetry / update-check removals applied.")
