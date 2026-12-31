# RigShift

Cleanly migrate your Windows workspace to a new PC — **auto-discover installed apps via `winget`, choose any drive (`C:`, `D:`, `E:`, `F:`, …) per app, transfer saves/configs over LAN with local scanning, and validate your new laptop hardware** before the return window closes.

Zero external Python dependencies. **Optional local AI Copilot** (Ollama / OpenAI-compatible). 100% local.

## Features

### 1. Apps & Migration
- **Auto-discover your installed apps** directly from `winget list` (no hardcoded list, no AI).
- **Dynamic drive support** — detects all mounted drives (`C:`, `D:`, `E:`, `F:`, …) with free space and lets you assign a custom base folder per drive and per app.
- **Safe `install-apps.ps1` generator** — always installs latest versions, supports `-DryRun`, handles already-installed exit codes cleanly, and falls back to default path if an installer rejects `--location`.
- **Host-only LAN file & save transfers** — share folders read-only from `127.0.0.1`, browse/download from the new laptop, and generate `mirror-shares.ps1` (with automatic `%USERPROFILE%` remapping).
- **Local pre-transfer scanning** — scans added shares locally using **Windows Defender** (`MpCmdRun.exe`) and **ClamAV** (`clamscan`, if installed).
- **Generic quick-pick presets** (`presets.json`) — automatically finds existing folders in `Saved Games`, `Documents\My Games`, VS Code, Git, SSH, and common dev tool configs.

### 2. New Laptop Testing
- **7 zero-install browser hardware tests:**
  - Fullscreen Dead Pixel & Backlight Bleed cycler (`White / Black / R / G / B / Gray`)
  - Live Refresh Rate (`Hz`) meter
  - Stereo Speaker test (`Left / Center / Right`)
  - Live Microphone level meter *(local only, never recorded)*
  - Webcam & privacy shutter preview *(local only)*
  - **Visual Keyboard Tester** — `Full Size (+ Numpad)` / `Compact TKL`, independent `Shift`-layer tracking, `navigator.keyboard.getLayoutMap()`, live event metadata, and `<35 ms` chatter detection
  - Trackpad / Mouse click & scroll tester
- **One-click `run-specs-check.ps1`** — dumps CPU, RAM, GPU/Hz, SSD health, Wi-Fi, Windows activation, and opens `powercfg /batteryreport`.
- **One-click `install-qa-tools.ps1`** — verified `winget` installer for `CPU-Z`, `GPU-Z`, `HWiNFO64`, `CrystalDiskInfo`, `CrystalDiskMark`, `Cinebench R23`, `OCCT`, `FurMark 2`, `Unigine`, and `AIDA64`.
- **22-item Return-Window Checklist** — Pass / Fail / N/A + notes, auto-saved in `localStorage`, exportable to Markdown (`.md`).

### 3. AI Copilot & SSH *(Optional, Host-Only)*
- **Local LLM chat box** — connects to **Ollama** (`/api/chat`) or any **OpenAI-compatible** local server (`/v1/chat/completions`, e.g., `llama.cpp`). Metadata-only by default (names, counts, sizes).
- **Approval-first typed tools** (zero arbitrary shell exposure): every action renders an **Approve & Run / Reject** card:
  - `list_dir` — folder listing with sizes and file counts (auto-skips `node_modules`/`.venv`/`Library`/`Temp`/`Obj`/`Builds`)
  - `find_hidden_acls` — detects hidden items and explicit `Everyone:(N)` deny ACEs
  - `scan_defender` — optional pre-copy **Windows Defender** gate (`MpCmdRun.exe`, enabled by default)
  - `detect_git_repos` — separates GitHub-backed repos from local-only folders and generates a one-shot **`clone-missing-repos.ps1`**
  - `test_ssh` & `copy_batch_ssh` — packs with `ZIP_STORED` (excluding build/venv bloat), transfers over `scp` with keepalive timeouts, extracts remotely, and verifies exact file counts
- **OpenSSH pairing helper** — generates a temporary ed25519 key (`~/.ssh/rigshift_temp`, leaving existing keys untouched) with ready-to-paste **Authorize**, **Delete Local Temp Key**, and **Finish & Disable SSH** commands.
- **Visual Migration Plan Table** — inspect any folder into an editable `Use / Item / Size / Flags / Destination` table with automatic **risk flagging** (`.exe`/`.msi`, crack/keygen/KMS/license keywords, locked files) and **skip-existing merge mode**.
- **Live transfer progress & cancel** — background job tracker displaying stage (`scanning` → `packing` → `transferring` → `extracting` → `done`), live **MB/s** speed, and a **Cancel** button.
- **OneDrive trap detector & exports** — checks local vs. `OneDrive` user folders (`Desktop`/`Pictures`/`Documents`), exports **`restore-env.ps1`** for cache env vars, and exports a Markdown **Migration Report**.

## Quick Start

### Option 1: Standalone `.exe` (No Python required)

Download the latest **`RigShift.exe`** from [GitHub Releases](https://github.com/AasheeshMahammad/RigShift/releases) and run it directly (or from PowerShell with flags like `--host 0.0.0.0 --no-open`).

> **About the Windows SmartScreen prompt:** Like all new unsigned open-source `.exe` builds, Windows SmartScreen displays *"Unknown publisher"* until the binary is code-signed or builds download reputation. Every release includes `SHA256SUMS.txt` so you can verify the exact hash (`Get-FileHash .\RigShift.exe -Algorithm SHA256`), or run `python rigshift.py` directly from source below with zero warnings.

### Option 2: Run from Python source

Requires **Python 3.9+** on Windows (no `pip install` needed).

```powershell
# Local only (auto-opens browser)
python rigshift.py

# Share over your local network (read-only transfers)
python rigshift.py --host 0.0.0.0 --no-open

# Custom port
python rigshift.py --port 8080
```

### Build `RigShift.exe` Yourself (Optional)

```powershell
pip install pyinstaller
pyinstaller --onefile --name RigShift --add-data "presets.json;." rigshift.py
```

Tagged releases (`v*`) also build `RigShift.exe` automatically via `.github/workflows/release.yml`.

## Security Model

- Runs strictly on Python's standard library with zero external CDN requests or telemetry.
- Adding/removing shared paths and triggering local antivirus scans are restricted to loopback (`127.0.0.1` / `::1`).
- Remote LAN clients get read-only browsing and streaming downloads only, with strict `relative_to()` path-traversal protection.
- Always stop the server with `Ctrl+C` when finished transferring.

## License

MIT
