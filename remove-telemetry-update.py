#!/usr/bin/env python3
"""Remove telemetry/diagnostic upload; repoint updater to the owner repo.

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

# --- Updater: repoint from developer repo to owner's build repo ---
edit("src-tauri/src/updater.rs", [
    (
        '"https://github.com/shihabx01/museprime/releases/latest/download/latest.json"',
        '"https://github.com/mgrrifat/museprime-mac-build/releases/latest/download/latest.json"',
    ),
    (
        '"https://api.github.com/repos/shihabx01/museprime/releases/latest"',
        '"https://api.github.com/repos/mgrrifat/museprime-mac-build/releases/latest"',
    ),
    (
        '"https://github.com/shihabx01/museprime/releases"',
        '"https://github.com/mgrrifat/museprime-mac-build/releases"',
    ),
])

# --- Frontend: no telemetry calls, telemetry default off (updater kept) ---
edit("src/main.ts", [
    (
        '  void invoke("record_telemetry_feature", { feature: clean }).catch(() => {});',
        "  void clean; // telemetry removed in this build",
    ),
    (
        "telemetryEnabled: state.settings.telemetryEnabled ?? true,",
        "telemetryEnabled: state.settings.telemetryEnabled ?? false,",
    ),
])

print("Telemetry removed; updater repointed to mgrrifat/museprime-mac-build.")
