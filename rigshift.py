#!/usr/bin/env python3
"""
RigShift — Standalone Windows Migration & New Laptop QA Toolkit
Zero external Python dependencies. Zero AI or API keys required. 100% local.

Usage:
  python rigshift.py
  python rigshift.py --port 8080
  python rigshift.py --host 0.0.0.0 --no-open
  python rigshift.py --host 0.0.0.0 --share "Configs=C:/Users/You/.vscode"
"""

import argparse
import json
import mimetypes
import os
import pathlib
import re
import shutil
import socket
import string
import subprocess
import sys
import threading
import urllib.parse
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HTML = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>RigShift — Windows Migration & New Laptop QA</title>
<style>
  :root {
    --bg: #0f172a;
    --surface: #1e293b;
    --surface2: #273549;
    --border: #334155;
    --text: #e2e8f0;
    --muted: #94a3b8;
    --accent: #38bdf8;
    --accent-hover: #0ea5e9;
    --ok: #34d399;
    --warn: #fbbf24;
    --manual: #c084fc;
    --danger: #f87171;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    background: var(--bg);
    color: var(--text);
    line-height: 1.45;
  }
  header {
    padding: 20px 24px 14px;
    border-bottom: 1px solid var(--border);
    background: linear-gradient(180deg, #162238 0%, var(--bg) 100%);
  }
  header h1 { margin: 0 0 6px; font-size: 20px; }
  header p { margin: 0; color: var(--muted); font-size: 13px; }
  main { max-width: 1220px; margin: 0 auto; padding: 18px 24px 48px; }
  .panel {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 14px 16px;
    margin-bottom: 16px;
  }
  .controls-grid {
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
    align-items: flex-end;
  }
  .field { display: flex; flex-direction: column; gap: 4px; }
  .field label { font-size: 11px; color: var(--muted); text-transform: uppercase; letter-spacing: 0.04em; }
  input[type="text"], select {
    background: var(--bg);
    color: var(--text);
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 7px 9px;
    font-size: 13px;
  }
  input[type="text"]:focus, select:focus { outline: 1px solid var(--accent); border-color: var(--accent); }
  .btn-row { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 12px; align-items: center; }
  button {
    background: var(--surface2);
    color: var(--text);
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 7px 12px;
    font-size: 12.5px;
    cursor: pointer;
  }
  button:hover { border-color: var(--accent); }
  button.primary {
    background: var(--accent);
    color: #061423;
    border-color: var(--accent);
    font-weight: 600;
  }
  button.primary:hover { background: var(--accent-hover); }
  .tabs { display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 12px; }
  .tab {
    padding: 5px 11px;
    border-radius: 999px;
    font-size: 12px;
    background: var(--surface);
    border: 1px solid var(--border);
    color: var(--muted);
    cursor: pointer;
  }
  .tab.active { background: var(--accent); color: #061423; border-color: var(--accent); font-weight: 600; }
  .table-wrap { overflow-x: auto; }
  table { width: 100%; border-collapse: collapse; font-size: 13px; }
  th {
    text-align: left;
    padding: 9px 10px;
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    color: var(--muted);
    border-bottom: 1px solid var(--border);
  }
  td { padding: 8px 10px; border-bottom: 1px solid rgba(51,65,85,0.55); vertical-align: middle; }
  tr:hover td { background: rgba(56,189,248,0.04); }
  tr.disabled td { opacity: 0.52; }
  .name-cell strong { display: block; font-size: 13px; }
  .name-cell small { color: var(--muted); font-size: 11.5px; }
  .badge {
    display: inline-block;
    padding: 2px 7px;
    border-radius: 999px;
    font-size: 11px;
    font-weight: 500;
    white-space: nowrap;
  }
  .b-ok { background: rgba(52,211,153,0.14); color: var(--ok); }
  .b-warn { background: rgba(251,191,36,0.14); color: var(--warn); }
  .b-manual { background: rgba(192,132,252,0.15); color: var(--manual); }
  .path-input { width: 280px; max-width: 100%; font-family: ui-monospace, SFMono-Regular, Consolas, monospace; font-size: 12px; }
  .summary-bar {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
    margin-bottom: 10px;
    font-size: 13px;
  }
  .count { color: var(--accent); font-weight: 600; }
  textarea {
    width: 100%;
    height: 360px;
    background: #0b1220;
    color: #dbeafe;
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 12px;
    font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
    font-size: 12px;
    line-height: 1.5;
    resize: vertical;
  }
  .note {
    font-size: 12px;
    color: var(--muted);
    margin-top: 8px;
  }
  .note code { color: var(--text); background: var(--bg); padding: 1px 5px; border-radius: 4px; }
  .check-inline { display: inline-flex; align-items: center; gap: 6px; font-size: 12.5px; color: var(--text); cursor: pointer; }
  .toast {
    display: inline-block;
    margin-left: 8px;
    color: var(--ok);
    font-size: 12px;
    opacity: 0;
    transition: opacity 0.2s;
  }
  .toast.show { opacity: 1; }
  .warn-box {
    border-left: 3px solid var(--danger);
    background: rgba(248,113,113,0.08);
    padding: 8px 12px;
    font-size: 12px;
    color: #fecaca;
    border-radius: 0 6px 6px 0;
    margin-bottom: 14px;
  }
  .nav-tabs { display: flex; gap: 8px; margin-top: 14px; flex-wrap: wrap; }
  .nav-tab {
    padding: 8px 16px;
    border-radius: 8px;
    font-size: 13px;
    font-weight: 600;
    background: var(--surface);
    border: 1px solid var(--border);
    color: var(--muted);
    cursor: pointer;
  }
  .nav-tab.active { background: var(--accent); color: #061423; border-color: var(--accent); }
  .qa-prog { height: 8px; background: var(--bg); border: 1px solid var(--border); border-radius: 999px; overflow: hidden; margin-top: 8px; display: flex; }
  .qa-prog-pass { background: var(--ok); height: 100%; }
  .qa-prog-fail { background: var(--danger); height: 100%; }
  .qa-prog-na { background: var(--muted); height: 100%; opacity: 0.45; }
  .qa-btn { padding: 3px 8px; font-size: 11.5px; border-radius: 5px; }
  .qa-btn.pass.active { background: rgba(52,211,153,0.22); border-color: var(--ok); color: var(--ok); font-weight: 600; }
  .qa-btn.fail.active { background: rgba(248,113,113,0.22); border-color: var(--danger); color: var(--danger); font-weight: 600; }
  .qa-btn.na.active { background: rgba(148,163,184,0.2); border-color: var(--muted); color: var(--text); }
  .qa-note { width: 220px; max-width: 100%; padding: 4px 7px; font-size: 12px; }
  .qa-group-title { font-size: 12px; font-weight: 700; color: var(--accent); text-transform: uppercase; letter-spacing: 0.04em; margin: 14px 0 6px; }
  .kb-wrap { overflow-x: auto; padding: 10px; background: var(--bg); border: 1px solid var(--border); border-radius: 8px; outline: none; }
  .kb-wrap:focus { border-color: var(--accent); }
  .kb-row { display: flex; gap: 4px; margin-bottom: 4px; min-width: 680px; }
  .kb-key {
    flex: 1;
    min-width: 30px;
    height: 32px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 5px;
    font-size: 11px;
    color: var(--muted);
    user-select: none;
    transition: background 0.08s, border-color 0.08s, color 0.08s;
  }
  .kb-key.w15 { flex: 1.5; }
  .kb-key.w18 { flex: 1.8; }
  .kb-key.w22 { flex: 2.2; }
  .kb-key.w6 { flex: 5.5; }
  .kb-key { flex-direction: column; line-height: 1.05; }
  .kb-key .sub { font-size: 8.5px; opacity: 0.55; color: var(--muted); }
  .kb-key .sub.ok { opacity: 1; color: var(--ok); font-weight: 700; }
  .kb-key .main-lbl { color: var(--muted); }
  .kb-key .main-lbl.ok { color: var(--ok); font-weight: 600; }
  .kb-grid-full { display: flex; gap: 12px; min-width: 880px; }
  .kb-main-block { flex: 1; min-width: 660px; }
  .kb-numpad { width: 170px; display: grid; grid-template-columns: repeat(4, 1fr); gap: 4px; align-content: start; }
  .kb-numpad .kb-key { min-width: 0; }
  .kb-span-r2 { grid-row: span 2; height: 68px; }
  .kb-span-c2 { grid-column: span 2; }
  .kb-key.partial { background: rgba(52,211,153,0.08); border-color: rgba(52,211,153,0.55); }
  .kb-key.tested { background: rgba(52,211,153,0.18); border-color: var(--ok); color: var(--ok); }
  .kb-key.chatter { background: rgba(251,191,36,0.22); border-color: var(--warn); color: var(--warn); }
  .kb-key.down { background: var(--accent); border-color: var(--accent); color: #061423; font-weight: 700; }
  .kb-key.down .sub, .kb-key.down .main-lbl { color: #061423; opacity: 1; }
</style>
</head>
<body>
<header>
  <h1>RigShift</h1>
  <p>Auto-discover your installed <code>winget</code> apps, pick <strong>any drive</strong> per app, transfer saves/configs safely over LAN with local scanning, and validate your new laptop hardware.</p>
  <div class="nav-tabs">
    <button type="button" class="nav-tab active" id="navMigrate" onclick="switchTopTab('migrate')">Apps &amp; Migration</button>
    <button type="button" class="nav-tab" id="navQA" onclick="switchTopTab('qa')">New Laptop Testing</button>
    <button type="button" class="nav-tab" id="navCopilot" onclick="switchTopTab('copilot')">AI Copilot &amp; SSH</button>
  </div>
</header>

<main>
<div id="viewMigrate">
  <div class="warn-box">
    RigShift installs <strong>fresh latest versions</strong> via <code>winget</code> &mdash; never copy old program binaries across PCs. Use <strong>Discover Installed Apps</strong> below to load the apps on <em>this</em> machine (100% local, zero AI).
  </div>

  <div class="panel">
    <div class="controls-grid">
      <div id="dynamicDriveBases" style="display:flex;flex-wrap:wrap;gap:10px;align-items:flex-end">
        <div class="field">
          <label for="baseC">Default C: folder</label>
          <input id="baseC" type="text" value="C:\\Program Files" style="width:170px">
        </div>
        <div class="field">
          <label for="baseD">Default D: folder</label>
          <input id="baseD" type="text" value="D:\\Programs" style="width:170px">
        </div>
      </div>
      <div class="field" style="flex:1; min-width:180px">
        <label for="search">Search apps</label>
        <input id="search" type="text" placeholder="Filter by name, category, note, or winget ID...">
      </div>
      <div class="field">
        <label for="filterSel">Status</label>
        <select id="filterSel">
          <option value="all">All</option>
          <option value="selected">Selected only</option>
          <option value="unselected">Unselected only</option>
        </select>
      </div>
      <div class="field">
        <label for="filterMethod">Method</label>
        <select id="filterMethod">
          <option value="all">All</option>
          <option value="yes">winget (custom path)</option>
          <option value="fixed">winget (fixed path)</option>
          <option value="manual">Manual URL</option>
        </select>
      </div>
      <div class="field">
        <label for="filterDrive">Drive</label>
        <select id="filterDrive">
          <option value="all">All</option>
          <option value="default">Default</option>
          <option value="C">C:</option>
          <option value="D">D:</option>
          <option value="custom">Custom</option>
        </select>
      </div>
    </div>
    <div class="btn-row">
      <button class="primary" onclick="discoverApps()" id="discoverBtn">Discover Installed Apps</button>
      <button onclick="selectFiltered(true)">Select Filtered (<span id="visCountBtn">0</span>)</button>
      <button onclick="selectFiltered(false)">Deselect Filtered</button>
      <button onclick="invertFiltered()">Invert Filtered</button>
      <span style="color:var(--border)">|</span>
      <button onclick="applyDriveFiltered('default')">Filtered &rarr; Default</button>
      <button onclick="applyDriveFiltered('C')">Filtered &rarr; C:</button>
      <button onclick="applyDriveFiltered('D')">Filtered &rarr; D:</button>
      <span style="color:var(--border)">|</span>
      <button onclick="selectPreset('recommended')">Preset: Recommended</button>
      <button onclick="applyDriveAll('old')">Match Previous Drive</button>
      <button onclick="resetFilters()">Reset Filters</button>
      <span style="margin-left:auto; font-size:12px; color:var(--muted)">Showing <strong id="visCount" style="color:var(--text)">0</strong> / <strong id="totCount" style="color:var(--text)">0</strong></span>
    </div>
  </div>

  <div class="tabs" id="tabs"></div>

  <div class="panel table-wrap">
    <table>
      <thead>
        <tr>
          <th style="width:36px">Use</th>
          <th>Application</th>
          <th>Install Method</th>
          <th style="width:118px">Drive</th>
          <th>Target Path (editable)</th>
        </tr>
      </thead>
      <tbody id="appBody"></tbody>
    </table>
  </div>

  <div class="panel" id="sharePanel" style="display:none">
    <div class="summary-bar" style="margin-bottom:8px">
      <div><strong>Shared Files, Game Saves &amp; Crucial Transfers</strong> <span id="shareSubtitle" style="color:var(--muted);font-size:12px"></span></div>
      <div style="display:flex;gap:8px;flex-wrap:wrap">
        <button type="button" onclick="scanShare('')" id="scanAllBtn" style="display:none">Scan All Shared</button>
        <button type="button" onclick="downloadMirrorScript()" id="mirrorBtn" style="display:none" class="primary">Download mirror-shares.ps1</button>
        <button type="button" onclick="loadShares()">Refresh</button>
      </div>
    </div>
    <div id="scanResultBox" style="display:none;margin-bottom:10px;padding:10px;background:#0b1220;border:1px solid var(--border);border-radius:8px;font-size:12px;white-space:pre-wrap;font-family:ui-monospace,monospace"></div>
    <div id="shareHostControls" style="display:none;margin-bottom:10px;padding:10px;background:var(--bg);border:1px solid var(--border);border-radius:8px">
      <div id="presetArea" style="margin-bottom:10px"></div>
      <div class="controls-grid" style="align-items:flex-end">
        <div class="field">
          <label for="shareLabel">Custom label</label>
          <input id="shareLabel" type="text" placeholder="e.g. Projects" style="width:140px">
        </div>
        <div class="field" style="flex:1;min-width:240px">
          <label for="sharePath">Custom host folder or file path (read-only)</label>
          <input id="sharePath" type="text" placeholder="e.g. D:\\Files or %USERPROFILE%\\.vscode">
        </div>
        <button type="button" class="primary" onclick="addShare()">Add Custom Share</button>
      </div>
      <div id="shareMsg" style="font-size:12px;margin-top:6px;color:var(--muted);display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:8px">
        <span>Only visible on this hosting machine (<code>127.0.0.1</code>). Other LAN devices can only browse, download, or mirror what you check here.</span>
        <label class="check-inline" style="color:var(--text)"><input type="checkbox" id="optAutoScan" checked> Auto-scan on add (Defender + ClamAV if installed)</label>
      </div>
    </div>
    <div id="mirrorOpts" style="display:none;margin-bottom:8px;font-size:12px;color:var(--muted)">
      <label class="check-inline"><input type="checkbox" id="optRemapUser" checked> Map old user profile path (e.g. <code>C:\\Users\\YourName</code>) to new laptop's <code>$env:USERPROFILE</code></label>
      &nbsp;&middot;&nbsp; Run preview: <code>powershell -ExecutionPolicy Bypass -File .\\mirror-shares.ps1 -DryRun</code>
    </div>
    <div id="shareBody" style="font-size:13px"></div>
  </div>

  <div class="panel">
    <div class="summary-bar">
      <div>Selected: <span class="count" id="selCount">0</span> apps (<span id="wingetCount">0</span> via <code>winget</code>, <span id="manualCount">0</span> manual links)</div>
      <div style="display:flex; flex-wrap:wrap; gap:12px; align-items:center">
        <label class="check-inline"><input type="checkbox" id="optFallback" checked> Auto-retry without <code>--location</code> if installer rejects custom path</label>
        <label class="check-inline"><input type="checkbox" id="optUpgrade"> Upgrade if already installed</label>
      </div>
    </div>
    <textarea id="output" readonly spellcheck="false"></textarea>
    <div class="btn-row">
      <button class="primary" onclick="downloadScript()">Download install-apps.ps1</button>
      <button onclick="copyScript()">Copy Script</button>
      <span style="color:var(--border)">|</span>
      <button onclick="downloadHtml()">Download HTML</button>
      <button onclick="copyHtml()">Copy HTML</button>
      <a id="dlPyLink" href="/download/rigshift.py" download="rigshift.py" style="text-decoration:none"><button type="button">Download Server (.py)</button></a>
      <span style="color:var(--border)">|</span>
      <button onclick="exportConfig()">Save Choices (.json)</button>
      <button onclick="document.getElementById('importFile').click()">Load Choices (.json)</button>
      <input type="file" id="importFile" accept=".json" style="display:none" onchange="importConfig(event)">
      <span class="toast" id="toast">Copied!</span>
    </div>
    <p class="note">
      Run on the new laptop in PowerShell (as Administrator for <code>C:\\Program Files</code> or <code>D:\\Programs</code>):<br>
      Preview safely first: <code>powershell -ExecutionPolicy Bypass -File .\\install-apps.ps1 -DryRun</code><br>
      Install for real: <code>powershell -ExecutionPolicy Bypass -File .\\install-apps.ps1</code>
    </p>
  </div>
</div><!-- /viewMigrate -->

<div id="viewQA" style="display:none">
  <div class="panel">
    <div class="summary-bar" style="margin-bottom:8px">
      <div><strong>1. Interactive Browser Hardware Tests</strong> <span style="color:var(--muted);font-size:12px">(runs right here, zero installs)</span></div>
    </div>
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(290px,1fr));gap:12px">
      <!-- Dead Pixel / Backlight Bleed -->
      <div style="background:var(--bg);border:1px solid var(--border);border-radius:8px;padding:12px">
        <strong style="font-size:13px">Display &amp; Dead Pixel Test</strong>
        <p class="note" style="margin:4px 0 8px">Cycles fullscreen White &rarr; Black &rarr; Red &rarr; Green &rarr; Blue &rarr; Gray. Click or press Arrow keys to switch, <code>Esc</code> to exit.</p>
        <button type="button" class="primary" onclick="startPixelTest()">Start Fullscreen Test</button>
      </div>

      <!-- Refresh Rate -->
      <div style="background:var(--bg);border:1px solid var(--border);border-radius:8px;padding:12px">
        <strong style="font-size:13px">Refresh Rate (Hz) Meter</strong>
        <p class="note" style="margin:4px 0 8px">Measures actual browser frame pacing (e.g. 60 vs 120 / 144 / 240 Hz).</p>
        <div style="display:flex;align-items:center;gap:10px">
          <button type="button" id="hzBtn" onclick="toggleHzTest()">Start Hz Test</button>
          <strong id="hzOut" style="font-size:18px;color:var(--accent)">&mdash; Hz</strong>
        </div>
      </div>

      <!-- Audio Stereo -->
      <div style="background:var(--bg);border:1px solid var(--border);border-radius:8px;padding:12px">
        <strong style="font-size:13px">Speakers (L / R Stereo)</strong>
        <p class="note" style="margin:4px 0 8px">Plays a clean 440 Hz tone isolated to each ear/speaker.</p>
        <div style="display:flex;gap:6px;flex-wrap:wrap">
          <button type="button" onclick="playTone(-1)">Left</button>
          <button type="button" onclick="playTone(0)">Center</button>
          <button type="button" onclick="playTone(1)">Right</button>
        </div>
      </div>

      <!-- Mic Test -->
      <div style="background:var(--bg);border:1px solid var(--border);border-radius:8px;padding:12px">
        <strong style="font-size:13px">Microphone Level Test</strong>
        <p class="note" style="margin:4px 0 8px">Live local volume bar (never recorded or sent anywhere).</p>
        <div style="display:flex;align-items:center;gap:8px">
          <button type="button" id="micBtn" onclick="toggleMicTest()">Start Mic</button>
          <div style="flex:1;height:12px;background:var(--surface);border:1px solid var(--border);border-radius:999px;overflow:hidden">
            <div id="micBar" style="height:100%;width:0%;background:var(--ok);transition:width 0.05s"></div>
          </div>
        </div>
      </div>

      <!-- Webcam Test -->
      <div style="background:var(--bg);border:1px solid var(--border);border-radius:8px;padding:12px">
        <strong style="font-size:13px">Webcam &amp; Shutter Test</strong>
        <p class="note" style="margin:4px 0 8px">Live local preview to verify camera clarity &amp; privacy shutter.</p>
        <button type="button" id="camBtn" onclick="toggleCamTest()">Start Camera</button>
        <video id="camVideo" autoplay playsinline muted style="display:none;width:100%;margin-top:8px;border-radius:6px;border:1px solid var(--border)"></video>
      </div>

      <!-- Keyboard Test -->
      <div style="background:var(--bg);border:1px solid var(--border);border-radius:8px;padding:12px">
        <strong style="font-size:13px">Keyboard Key &amp; Chatter Test</strong>
        <p class="note" style="margin:4px 0 8px">Click box below and press any keys. Flags double-fire &lt;35 ms.</p>
        <input type="text" id="keyTestBox" readonly placeholder="Click here &amp; press keys..." style="width:100%;margin-bottom:6px">
        <div id="keyTestOut" style="font-size:12px;color:var(--muted)">Tested: 0 unique keys</div>
      </div>

      <!-- Trackpad / Mouse Test -->
      <div style="background:var(--bg);border:1px solid var(--border);border-radius:8px;padding:12px">
        <strong style="font-size:13px">Trackpad / Mouse Test</strong>
        <p class="note" style="margin:4px 0 8px">Test Left / Middle / Right clicks and scroll inside this pad.</p>
        <div id="mousePad" tabindex="0" style="height:56px;background:var(--surface);border:1px dashed var(--border);border-radius:6px;display:flex;align-items:center;justify-content:center;font-size:12px;color:var(--muted);user-select:none;cursor:crosshair">Click or scroll here</div>
        <div id="mouseOut" style="font-size:11.5px;color:var(--muted);margin-top:5px">Waiting for input...</div>
      </div>
    </div>

    <div style="margin-top:12px">
      <div class="summary-bar" style="margin-bottom:6px">
        <div><strong style="font-size:13px">Visual Keyboard Layout</strong> <span id="kbLegend" style="font-size:12px;color:var(--muted)">&middot; <span style="color:var(--accent)">Blue</span> = held &middot; <span style="color:var(--ok)">Green</span> = OK &middot; <span style="color:var(--warn)">Yellow</span> = double-fire (&lt;35ms)</span></div>
        <div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap">
          <select id="kbLayoutSel" onchange="renderVisualKb()">
            <option value="full">Full Size (+ Numpad)</option>
            <option value="tkl">Compact / TKL</option>
          </select>
          <button type="button" onclick="resetVisualKb()">Reset Keys</button>
        </div>
      </div>
      <div id="kbVisual" class="kb-wrap" tabindex="0"></div>
      <div id="kbMeta" style="font-size:12px;color:var(--muted);margin-top:6px;font-family:ui-monospace,monospace">Key metadata: press any key &hellip;</div>
    </div>
  </div>

  <div class="panel">
    <div class="summary-bar" style="margin-bottom:6px">
      <div><strong>2. One-Click Hardware &amp; Battery Spec Check</strong></div>
      <div style="display:flex;gap:8px;flex-wrap:wrap">
        <button type="button" class="primary" onclick="downloadSpecsScript()">Download run-specs-check.ps1</button>
        <button type="button" onclick="copySpecsScript()">Copy Script</button>
      </div>
    </div>
    <p class="note" style="margin:0">Saves <code>laptop-specs-report.txt</code> (CPU, RAM sticks/speed, GPU/display Hz, SSD health, Wi-Fi, Windows activation) and opens <code>powercfg /batteryreport</code> (design vs full charge capacity).</p>
  </div>

  <div class="panel">
    <div class="summary-bar" style="margin-bottom:8px">
      <div><strong>3. QA, Monitoring &amp; Benchmark Tools</strong> (<span class="count" id="qaToolCount">0</span> selected, all verified in <code>winget</code>)</div>
      <div style="display:flex;gap:6px;flex-wrap:wrap">
        <button type="button" onclick="setQaToolsPreset('rec')">Recommended</button>
        <button type="button" onclick="setQaToolsPreset('all')">Select All</button>
        <button type="button" onclick="setQaToolsPreset('none')">Clear</button>
        <button type="button" onclick="setQaToolsPreset('default')">All &rarr; Default</button>
        <button type="button" onclick="setQaToolsPreset('C')">All &rarr; C:</button>
        <button type="button" onclick="setQaToolsPreset('D')">All &rarr; D:</button>
      </div>
    </div>
    <div class="table-wrap">
      <table>
        <thead>
          <tr>
            <th style="width:36px">Use</th>
            <th>Tool</th>
            <th style="width:118px">Drive</th>
            <th>Target Path</th>
          </tr>
        </thead>
        <tbody id="qaToolsBody"></tbody>
      </table>
    </div>
    <textarea id="qaScriptOut" readonly spellcheck="false" style="height:210px;margin-top:12px"></textarea>
    <div class="btn-row">
      <button type="button" class="primary" onclick="downloadQaScript()">Download install-qa-tools.ps1</button>
      <button type="button" onclick="copyQaScript()">Copy QA Script</button>
    </div>
  </div>

  <div class="panel">
    <div class="summary-bar" style="margin-bottom:4px">
      <div><strong>4. Return-Window Validation Checklist</strong> &mdash; <span id="qaProgressText" style="color:var(--muted);font-size:12px"></span></div>
      <div style="display:flex;gap:8px;flex-wrap:wrap">
        <button type="button" class="primary" onclick="exportQaReport()">Export Report (.md)</button>
        <button type="button" onclick="resetQaChecklist()">Reset Checklist</button>
      </div>
    </div>
    <div class="qa-prog">
      <div id="qaBarPass" class="qa-prog-pass" style="width:0%"></div>
      <div id="qaBarFail" class="qa-prog-fail" style="width:0%"></div>
      <div id="qaBarNa" class="qa-prog-na" style="width:0%"></div>
    </div>
    <div id="qaChecklistHost" style="margin-top:8px"></div>
    <p class="note">Progress &amp; notes save automatically in your browser (<code>localStorage</code>). Export to Markdown for warranty/return proof.</p>
    <div style="margin-top:12px;padding:10px 12px;background:var(--bg);border:1px solid var(--border);border-left:3px solid var(--accent);border-radius:0 8px 8px 0;font-size:12px;color:var(--muted)">
      <strong style="color:var(--text)">Extra physical/manual checks software can't automate:</strong>
      <ul style="margin:6px 0 0;padding-left:18px;line-height:1.55">
        <li>Physical body: dents, scratches, loose screws, desk wobble, screen coating marks, serial matches box &amp; invoice.</li>
        <li>Plug something into every port (USB-C PD charging, HDMI/external display, fast SSD speed).</li>
        <li>Run a 15&ndash;20 min heavy load on charger &mdash; listen for fan rattle/grinding or excessive coil whine; check WASD/chassis heat.</li>
        <li>Test <code>Fn</code> combos (brightness, volume, keyboard backlight, airplane mode, mute LEDs) &amp; fingerprint/Windows Hello IR cam.</li>
        <li>Leave closed on battery overnight once to verify no abnormal sleep drain or waking up hot.</li>
        <li>Register warranty date against invoice while the return window is still open.</li>
      </ul>
    </div>
  </div>
</div><!-- /viewQA -->
<div id="viewCopilot" style="display:none">
  <div class="warn-box">
    <strong>Local-First AI Migration Copilot (Host-Only):</strong> Connects only to your <strong>local LLM</strong> (Ollama / llama.cpp / OpenAI-compatible). Every tool call and file copy requires your explicit <strong>Approve &amp; Run</strong> click &mdash; zero arbitrary shell exposure, zero cloud data leak.
  </div>

  <div class="panel">
    <div class="summary-bar" style="margin-bottom:10px">
      <div><strong>1. Local LLM Endpoint</strong> <span style="color:var(--muted);font-size:12px">&middot; Metadata-only by default (names, sizes, counts)</span></div>
      <label class="check-inline"><input type="checkbox" id="cpDefenderGate" checked> Pre-copy Windows Defender scan (recommended)</label>
    </div>
    <div class="controls-grid" style="align-items:flex-end">
      <div class="field">
        <label for="cpProvider">Provider</label>
        <select id="cpProvider">
          <option value="ollama">Ollama (/api/chat)</option>
          <option value="openai">OpenAI-compatible (/v1/chat/completions)</option>
        </select>
      </div>
      <div class="field" style="flex:1;min-width:220px">
        <label for="cpEndpoint">Local URL</label>
        <input id="cpEndpoint" type="text" value="http://127.0.0.1:11434" placeholder="http://127.0.0.1:11434">
      </div>
      <div class="field" style="min-width:190px">
        <label for="cpModel">Model</label>
        <input id="cpModel" type="text" list="cpModelList" placeholder="e.g. llama3.1, qwen2.5-coder">
        <datalist id="cpModelList"></datalist>
      </div>
      <button type="button" onclick="cpLoadModels()">Load Models</button>
    </div>
    <div id="cpModelStatus" style="font-size:12px;color:var(--muted);margin-top:6px"></div>
  </div>

  <div class="panel">
    <div class="summary-bar" style="margin-bottom:8px">
      <div><strong>2. OpenSSH Pairing &amp; Remote Target</strong> <span id="cpSshBadge" style="font-size:12px;color:var(--muted)"></span></div>
      <button type="button" onclick="cpToggleSshBox()" id="cpSshToggleBtn">Hide / Show</button>
    </div>
    <div id="cpSshBox">
      <div class="controls-grid" style="align-items:flex-end">
        <div class="field" style="min-width:240px;flex:1">
          <label for="cpRemote">New PC SSH target (<code>user@ip</code>)</label>
          <input id="cpRemote" type="text" placeholder="e.g. username@192.168.1.50">
        </div>
        <button type="button" onclick="cpGenSshKey()">Generate Temp Key</button>
        <button type="button" class="primary" onclick="cpTestSsh()">Test SSH</button>
        <button type="button" onclick="cpCleanupSshKey()">Delete Local Temp Key</button>
      </div>
      <div id="cpSshOut" style="display:none;margin-top:8px;padding:10px;background:#0b1220;border:1px solid var(--border);border-radius:8px;font-size:12px;white-space:pre-wrap;font-family:ui-monospace,monospace"></div>
    </div>
  </div>

  <div class="panel">
    <div class="summary-bar" style="margin-bottom:8px">
      <div><strong>3. Migration Chat &amp; Tool Approvals</strong></div>
      <div style="display:flex;gap:6px;flex-wrap:wrap">
        <button type="button" onclick="cpQuickTool('list_dir')">Inspect Folder</button>
        <button type="button" onclick="cpQuickTool('find_hidden_acls')">Hidden / Locks</button>
        <button type="button" onclick="cpRunNoPathTool('detect_traps')">Check OneDrive Traps</button>
        <button type="button" onclick="cpQuickTool('risk_audit')">Risk Audit</button>
        <button type="button" onclick="cpQuickTool('detect_git_repos')">Scan Git Repos</button>
        <button type="button" onclick="cpQuickTool('scan_defender')">Defender Scan</button>
        <button type="button" onclick="window.location='/api/copilot/export-env'">Export Env Script</button>
        <button type="button" onclick="cpExportReport()">Export Report (.md)</button>
        <button type="button" onclick="cpClearChat()">Clear Chat</button>
      </div>
    </div>
    <div id="cpQuickPathRow" class="controls-grid" style="margin-bottom:8px;align-items:flex-end">
      <div class="field" style="flex:1;min-width:260px">
        <label for="cpTargetPath">Target folder / file path (for quick tools &amp; plan)</label>
        <input id="cpTargetPath" type="text" placeholder="e.g. D:\\Projects or C:\\Users\\You\\Desktop">
      </div>
      <div class="field" style="flex:1;min-width:240px">
        <label for="cpDestPath">Remote destination base path</label>
        <input id="cpDestPath" type="text" placeholder="e.g. D:\\Projects\\Other">
      </div>
      <button type="button" onclick="cpBuildPlan()">Build Plan Table</button>
      <button type="button" class="primary" onclick="cpQueueCopy()">Copy With Progress</button>
    </div>
    <div id="cpJobBar" style="display:none;margin-bottom:10px;padding:10px;border:1px solid var(--accent);border-radius:8px;background:#0b1220">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:6px">
        <span id="cpJobStage" style="font-size:12.5px;font-weight:600">Starting...</span>
        <button type="button" id="cpJobCancelBtn" onclick="cpCancelJob()">Cancel</button>
      </div>
      <div style="height:10px;background:var(--surface);border:1px solid var(--border);border-radius:999px;overflow:hidden">
        <div id="cpJobFill" style="height:100%;width:0%;background:var(--ok);transition:width 0.25s"></div>
      </div>
      <div id="cpJobMeta" style="font-size:11.5px;color:var(--muted);margin-top:5px"></div>
    </div>
    <div id="cpPlanWrap" style="display:none;margin-bottom:10px;border:1px solid var(--border);border-radius:8px;padding:10px;background:var(--bg)">
      <div class="summary-bar" style="margin-bottom:6px">
        <div><strong style="font-size:13px">Visual Migration Plan</strong> <span id="cpPlanNote" style="color:var(--muted);font-size:12px"></span></div>
        <div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap">
          <label class="check-inline"><input type="checkbox" id="cpSkipExisting" checked> Skip existing files (merge mode)</label>
          <button type="button" class="primary" onclick="cpRunPlanBatch()">Copy Approved Rows</button>
        </div>
      </div>
      <div style="overflow-x:auto">
        <table>
          <thead><tr><th style="width:36px">Use</th><th>Item</th><th>Size / Files</th><th>Flags</th><th>Remote Destination (editable)</th></tr></thead>
          <tbody id="cpPlanBody"></tbody>
        </table>
      </div>
    </div>
    <div id="cpChatLog" style="min-height:220px;max-height:420px;overflow-y:auto;padding:10px;background:var(--bg);border:1px solid var(--border);border-radius:8px;margin-bottom:10px;font-size:13px"></div>
    <div style="display:flex;gap:8px">
      <input id="cpChatInput" type="text" placeholder="Ask your local LLM to plan a folder migration, check hidden files, scan git repos..." style="flex:1" onkeydown="if(event.key==='Enter'){cpSendChat();}">
      <button type="button" class="primary" id="cpSendBtn" onclick="cpSendChat()">Send</button>
    </div>
    <div id="cpGeneratedArea" style="display:none;margin-top:10px"></div>
  </div>
  <div class="panel" id="cpLocalCfgPanel" style="display:none">
    <div class="summary-bar" style="margin-bottom:6px">
      <div><strong>Loaded Local Config</strong> <span style="color:var(--ok);font-size:12px">&middot; rigshift.local.json (gitignored)</span></div>
    </div>
    <div id="cpLocalCfgBody" style="font-size:12px;line-height:1.7;color:var(--muted)"></div>
  </div>
</div>

</main>

<script>
// Only latest versions — no pinned old version numbers.
// locSupport: 'yes' = usually respects --location, 'fixed' = often ignores --location (installer chooses), 'manual' = download link only.
const APPS = [
  // Development & Build Tools
  { id: 'Git.Git', name: 'Git', cat: 'Dev & Build', folder: 'Git', prevDrive: 'D', rec: true, locSupport: 'yes', note: 'Version control' },
  { id: 'Microsoft.VisualStudioCode', name: 'Visual Studio Code', cat: 'Dev & Build', folder: 'Microsoft VS Code', prevDrive: 'D', rec: true, locSupport: 'yes', note: 'Code editor (sync settings via account)' },
  { id: 'CoreyButler.NVMforWindows', name: 'NVM for Windows (Node.js)', cat: 'Dev & Build', folder: 'nvm', prevDrive: 'D', rec: true, locSupport: 'yes', note: 'Also installs Node.js LTS via nvm', post: 'nvm' },
  { id: 'Python.Python.3.14', name: 'Python 3.14 (Latest)', cat: 'Dev & Build', folder: 'Python314', prevDrive: 'C', rec: true, locSupport: 'yes', note: 'Verified winget (includes pip & launcher)' },
  { id: 'Oracle.JDK.21', name: 'Java JDK 21', cat: 'Dev & Build', folder: 'Java\\\\jdk-21', prevDrive: 'C', rec: false, locSupport: 'fixed', note: 'Or switch to latest Eclipse Temurin if preferred' },
  { id: 'manual-maven', name: 'Apache Maven', cat: 'Dev & Build', folder: 'Maven', prevDrive: 'D', rec: false, locSupport: 'manual', url: 'https://maven.apache.org/download.cgi', note: 'Not in winget — official zip archive' },
  { id: 'Microsoft.DotNet.SDK.10', name: '.NET SDK 10', cat: 'Dev & Build', folder: 'dotnet', prevDrive: 'C', rec: false, locSupport: 'fixed', note: 'Microsoft .NET SDK' },
  { id: 'Unity.UnityHub', name: 'Unity Hub', cat: 'Dev & Build', folder: 'Unity\\\\Unity Hub', prevDrive: 'D', rec: false, locSupport: 'yes', note: 'Install latest Unity Editor from inside Hub' },
  { id: 'GodotEngine.GodotEngine', name: 'Godot Engine', cat: 'Dev & Build', folder: 'Godot', prevDrive: 'D', rec: false, locSupport: 'yes', note: 'Verified winget Open-source game engine' },
  { id: 'Notepad++.Notepad++', name: 'Notepad++', cat: 'Dev & Build', folder: 'Notepad++', prevDrive: 'D', rec: true, locSupport: 'yes', note: 'Fast text editor' },
  { id: 'ArduinoSA.IDE.stable', name: 'Arduino IDE', cat: 'Dev & Build', folder: 'Arduino IDE', prevDrive: 'C', rec: false, locSupport: 'yes', note: 'Microcontroller IDE' },
  { id: 'Docker.DockerDesktop', name: 'Docker Desktop', cat: 'Dev & Build', folder: 'Docker', prevDrive: 'C', rec: false, locSupport: 'yes', note: 'Containers Containers & Docker' },
  { id: 'JetBrains.IntelliJIDEA.Community', name: 'IntelliJ IDEA Community', cat: 'Dev & Build', folder: 'JetBrains\\\\IntelliJ IDEA', prevDrive: 'D', rec: false, locSupport: 'yes', note: 'Latest Community edition' },
  { id: 'MiKTeX.MiKTeX', name: 'TeX Live / MiKTeX', cat: 'Dev & Build', folder: 'MiKTeX', prevDrive: 'D', rec: false, locSupport: 'yes', note: 'Lighter LaTeX alternative to full TeX Live', url: 'https://tug.org/texlive/' },
  { id: 'Google.Antigravity', name: 'Google Antigravity', cat: 'Dev & Build', folder: 'Antigravity', prevDrive: 'C', rec: true, locSupport: 'fixed', note: 'Verified winget AI IDE' },
  { id: 'Anthropic.Claude', name: 'Claude Desktop', cat: 'Dev & Build', folder: 'Claude', prevDrive: 'C', rec: true, locSupport: 'fixed', note: 'Verified winget Claude desktop app' },
  { id: 'Anthropic.ClaudeCode', name: 'Claude Code CLI', cat: 'Dev & Build', folder: 'ClaudeCode', prevDrive: 'C', rec: true, locSupport: 'fixed', note: 'Verified winget Official Anthropic CLI' },
  { id: 'OpenAI.Codex', name: 'OpenAI Codex CLI', cat: 'Dev & Build', folder: 'Codex', prevDrive: 'C', rec: false, locSupport: 'fixed', note: 'Verified winget OpenAI Codex CLI' },
  { id: 'Chocolatey.Chocolatey', name: 'Chocolatey', cat: 'Dev & Build', folder: 'chocolatey', prevDrive: 'C', rec: false, locSupport: 'fixed', note: 'Verified winget Windows package manager' },
  { id: 'ggml.llamacpp', name: 'llama.cpp', cat: 'Dev & Build', folder: 'llama.cpp', prevDrive: 'D', rec: false, locSupport: 'yes', note: 'Verified winget Local LLM inference engine' },
  { id: 'Ollama.Ollama', name: 'Ollama', cat: 'Dev & Build', folder: 'Ollama', prevDrive: 'C', rec: false, locSupport: 'fixed', note: 'Verified winget Local LLM runner' },
  { id: 'Google.AndroidStudio', name: 'Android Studio', cat: 'Dev & Build', folder: 'Android Studio', prevDrive: 'C', rec: false, locSupport: 'yes', note: 'Verified winget Android IDE' },
  { id: 'Comfy.ComfyUI-Desktop', name: 'ComfyUI Desktop', cat: 'Dev & Build', folder: 'ComfyUI', prevDrive: 'D', rec: false, locSupport: 'yes', note: 'Verified winget Local AI node UI' },
  { id: 'manual-unity-mcp', name: 'unity-mcp-server', cat: 'Dev & Build', folder: 'Unity\\\\unity-mcp-server', prevDrive: 'D', rec: false, locSupport: 'manual', url: 'https://github.com/search?q=unity-mcp-server', note: 'Re-clone from original Git repo (never copy old folder)' },

  // Browsers & Productivity
  { id: 'Google.Chrome', name: 'Google Chrome', cat: 'Browsers & Work', folder: 'Google\\\\Chrome', prevDrive: 'C', rec: true, locSupport: 'fixed', note: 'Always installs latest' },
  { id: 'Opera.Opera', name: 'Opera', cat: 'Browsers & Work', folder: 'Opera', prevDrive: 'D', rec: false, locSupport: 'yes', note: 'Opera browser' },
  { id: 'Brave.Brave', name: 'Brave Browser', cat: 'Browsers & Work', folder: 'BraveSoftware\\\\Brave-Browser', prevDrive: 'C', rec: false, locSupport: 'fixed', note: 'Privacy browser' },
  { id: 'Google.GoogleDrive', name: 'Google Drive', cat: 'Browsers & Work', folder: 'Google\\\\Drive', prevDrive: 'C', rec: true, locSupport: 'fixed', note: 'Drive File Stream' },
  { id: 'Microsoft.Office', name: 'Microsoft 365 Apps', cat: 'Browsers & Work', folder: 'Microsoft Office', prevDrive: 'C', rec: false, locSupport: 'fixed', note: 'Requires M365 license/sign-in' },
  { id: 'Discord.Discord', name: 'Discord', cat: 'Browsers & Work', folder: 'Discord', prevDrive: 'C', rec: true, locSupport: 'fixed', note: 'User-scoped auto-updater' },
  { id: 'Zoom.Zoom', name: 'Zoom Workplace', cat: 'Browsers & Work', folder: 'Zoom', prevDrive: 'C', rec: false, locSupport: 'fixed', note: 'Video meetings' },
  { id: 'Microsoft.Teams', name: 'Microsoft Teams', cat: 'Browsers & Work', folder: 'Teams', prevDrive: 'C', rec: false, locSupport: 'fixed', note: 'New Teams client' },
  { id: 'Citrix.Workspace', name: 'Citrix Workspace', cat: 'Browsers & Work', folder: 'Citrix', prevDrive: 'C', rec: false, locSupport: 'fixed', note: 'Work/VDI only' },
  { id: '9NKSQGP7F2NH', name: 'WhatsApp Desktop', cat: 'Browsers & Work', folder: 'WhatsApp', prevDrive: 'C', rec: false, locSupport: 'fixed', note: 'Verified Microsoft Store via winget' },
  { id: 'manual-pushbullet', name: 'Pushbullet', cat: 'Browsers & Work', folder: 'Pushbullet', prevDrive: 'D', rec: false, locSupport: 'manual', url: 'https://www.pushbullet.com/apps', note: 'Official download page' },
  { id: 'manual-smartconnect', name: 'Smart Connect (Motorola)', cat: 'Browsers & Work', folder: 'Smart Connect', prevDrive: 'C', rec: false, locSupport: 'manual', url: 'https://apps.microsoft.com/search?query=Smart+Connect+Motorola', note: 'Microsoft Store' },

  // Media & Creative
  { id: 'VideoLAN.VLC', name: 'VLC media player', cat: 'Media & Audio', folder: 'VideoLAN\\\\VLC', prevDrive: 'C', rec: true, locSupport: 'yes', note: 'Media player' },
  { id: 'OBSProject.OBSStudio', name: 'OBS Studio', cat: 'Media & Audio', folder: 'obs-studio', prevDrive: 'D', rec: true, locSupport: 'yes', note: 'Screen recording & streaming' },
  { id: 'HandBrake.HandBrake', name: 'HandBrake', cat: 'Media & Audio', folder: 'HandBrake', prevDrive: 'D', rec: false, locSupport: 'yes', note: 'Video transcoder Video transcoder' },
  { id: 'BlenderFoundation.Blender', name: 'Blender', cat: 'Media & Audio', folder: 'Blender', prevDrive: 'D', rec: false, locSupport: 'yes', note: 'Verified winget 3D creation suite' },
  { id: 'Spotify.Spotify', name: 'Spotify', cat: 'Media & Audio', folder: 'Spotify', prevDrive: 'C', rec: false, locSupport: 'fixed', note: 'Verified winget Music streaming' },
  { id: '9WZDNCRFJ3TJ', name: 'Netflix', cat: 'Media & Audio', folder: 'Netflix', prevDrive: 'C', rec: false, locSupport: 'fixed', note: 'Verified Microsoft Store via winget' },
  { id: 'Stremio.Stremio.Beta', name: 'Stremio v5 (Latest)', cat: 'Media & Audio', folder: 'Stremio', prevDrive: 'C', rec: false, locSupport: 'yes', note: 'Verified winget v5 branch Stremio v5 branch' },
  { id: 'Musescore.Musescore', name: 'MuseScore (Latest)', cat: 'Media & Audio', folder: 'MuseScore', prevDrive: 'D', rec: false, locSupport: 'yes', note: 'Installs latest MuseScore (replaces v3)' },
  { id: 'manual-midieditor', name: 'MidiEditor', cat: 'Media & Audio', folder: 'MidiEditor', prevDrive: 'D', rec: false, locSupport: 'manual', url: 'https://www.midieditor.org/', note: 'Official download page' },
  { id: 'manual-synthesia', name: 'Synthesia', cat: 'Media & Audio', folder: 'Synthesia', prevDrive: 'C', rec: false, locSupport: 'manual', url: 'https://synthesiagame.com/download', note: 'Official download page' },
  { id: 'manual-flstudio', name: 'FL Studio (Image-Line)', cat: 'Media & Audio', folder: 'Image-Line', prevDrive: 'C', rec: false, locSupport: 'manual', url: 'https://www.image-line.com/fl-studio-download/', note: 'Folder existed on C: — official installer' },

  // Gaming
  { id: 'Valve.Steam', name: 'Steam', cat: 'Gaming', folder: 'Steam', prevDrive: 'C', rec: false, locSupport: 'yes', note: 'Game library can still be set on D:' },
  { id: 'EpicGames.EpicGamesLauncher', name: 'Epic Games Launcher', cat: 'Gaming', folder: 'Epic Games', prevDrive: 'C', rec: false, locSupport: 'yes', note: 'Game store & launcher' },

  // System & Utilities
  { id: 'Microsoft.PowerToys', name: 'Microsoft PowerToys', cat: 'System & Utilities', folder: 'PowerToys', prevDrive: 'C', rec: true, locSupport: 'yes', note: 'Windows productivity utilities' },
  { id: 'AntibodySoftware.WizTree', name: 'WizTree', cat: 'System & Utilities', folder: 'WizTree', prevDrive: 'D', rec: true, locSupport: 'yes', note: 'Fast disk space analyzer' },
  { id: 'RARLab.WinRAR', name: 'WinRAR', cat: 'System & Utilities', folder: 'WinRAR', prevDrive: 'C', rec: true, locSupport: 'yes', note: 'Archive manager' },
  { id: 'qBittorrent.qBittorrent', name: 'qBittorrent', cat: 'System & Utilities', folder: 'qBittorrent', prevDrive: 'D', rec: true, locSupport: 'yes', note: 'Torrent client' },
  { id: 'CrystalDewWorld.CrystalDiskInfo', name: 'CrystalDiskInfo', cat: 'System & Utilities', folder: 'CrystalDiskInfo', prevDrive: 'D', rec: true, locSupport: 'yes', note: 'SSD/HDD health monitor' },
  { id: 'CrystalDewWorld.CrystalDiskMark', name: 'CrystalDiskMark', cat: 'System & Utilities', folder: 'CrystalDiskMark', prevDrive: 'D', rec: true, locSupport: 'yes', note: 'Storage benchmark' },
  { id: 'MiniTool.PartitionWizard.Free', name: 'MiniTool Partition Wizard Free', cat: 'System & Utilities', folder: 'MiniTool Partition Wizard', prevDrive: 'D', rec: false, locSupport: 'yes', note: 'Latest version Partition manager' },
  { id: 'AOMEI.PartitionAssistant', name: 'AOMEI Partition Assistant', cat: 'System & Utilities', folder: 'AOMEI Partition Assistant', prevDrive: 'C', rec: false, locSupport: 'yes', note: 'Optional (redundant with MiniTool)' },
  { id: 'Guru3D.Afterburner', name: 'MSI Afterburner', cat: 'System & Utilities', folder: 'MSI Afterburner', prevDrive: 'D', rec: false, locSupport: 'yes', note: 'GPU monitoring/OC' },
  { id: 'XP8CLZL93F5Z4P', name: 'NVIDIA App', cat: 'System & Utilities', folder: 'NVIDIA App', prevDrive: 'C', rec: false, locSupport: 'fixed', note: 'GPU driver updates (only if new laptop has NVIDIA GPU)' },
  { id: 'Cisco.ClamAV', name: 'ClamAV', cat: 'System & Utilities', folder: 'ClamAV', prevDrive: 'C', rec: false, locSupport: 'yes', note: 'Open-source second-opinion antivirus scanner' },
  { id: 'Sandboxie.Plus', name: 'Sandboxie-Plus', cat: 'System & Utilities', folder: 'Sandboxie-Plus', prevDrive: 'C', rec: true, locSupport: 'yes', note: 'Verified winget (isolate untrusted installers/games)' },
  { id: 'Malwarebytes.Malwarebytes', name: 'Malwarebytes Free', cat: 'System & Utilities', folder: 'Malwarebytes', prevDrive: 'C', rec: true, locSupport: 'fixed', note: 'Verified winget (companion on-demand scanner; keeps Defender)' },
  { id: 'manual-bitdefender-free', name: 'Bitdefender Antivirus Free', cat: 'System & Utilities', folder: 'Bitdefender', prevDrive: 'C', rec: false, locSupport: 'manual', url: 'https://www.bitdefender.com/en-us/consumer/free-antivirus', note: 'Optional real-time AV (replaces Windows Defender)' },
  { id: 'TechPowerUp.ThrottleStop', name: 'ThrottleStop', cat: 'System & Utilities', folder: 'ThrottleStop', prevDrive: 'D', rec: false, locSupport: 'yes', note: 'CPU power/thermal tuning' },
  { id: 'Eassos.DiskGenius', name: 'DiskGenius', cat: 'System & Utilities', folder: 'DiskGenius', prevDrive: 'C', rec: false, locSupport: 'yes', note: 'Optional disk recovery/partition tool' },
  { id: 'manual-vmware', name: 'VMware Workstation Pro', cat: 'System & Utilities', folder: 'VMware', prevDrive: 'C', rec: false, locSupport: 'manual', url: 'https://www.vmware.com/products/desktop-hypervisor/workstation-and-fusion', note: 'Not in winget — official Broadcom/VMware download' },
];

const state = {};
APPS.forEach(a => {
  state[a.id] = {
    selected: !!a.rec,
    drive: a.locSupport === 'fixed' ? 'default' : (a.prevDrive || 'default'),
    path: ''
  };
});

let activeCat = 'All';
const categories = ['All', ...new Set(APPS.map(a => a.cat))];

function basePathFor(drive) {
  if (DRIVE_BASES[drive]) return DRIVE_BASES[drive].replace(/[\\\\\\/]+$/, '');
  const el = document.getElementById('base' + drive);
  if (el && el.value.trim()) return el.value.trim().replace(/[\\\\\\/]+$/, '');
  return drive ? (drive + ':\\\\Programs') : '';
}

function resolvedPath(app) {
  const s = state[app.id];
  if (s.drive === 'default') return '';
  if (s.drive === 'custom') return s.path;
  const base = basePathFor(s.drive);
  return base ? `${base}\\\\${app.folder}` : app.folder;
}

function renderTabs() {
  const el = document.getElementById('tabs');
  el.innerHTML = '';
  categories.forEach(cat => {
    const b = document.createElement('button');
    b.className = 'tab' + (cat === activeCat ? ' active' : '');
    b.textContent = cat;
    b.onclick = () => { activeCat = cat; renderTabs(); renderTable(); };
    el.appendChild(b);
  });
}

function getFilteredApps() {
  const q = document.getElementById('search').value.trim().toLowerCase();
  const fSel = document.getElementById('filterSel').value;
  const fMethod = document.getElementById('filterMethod').value;
  const fDrive = document.getElementById('filterDrive').value;

  return APPS.filter(a => {
    const s = state[a.id];
    if (activeCat !== 'All' && a.cat !== activeCat) return false;
    if (fSel === 'selected' && !s.selected) return false;
    if (fSel === 'unselected' && s.selected) return false;
    if (fMethod !== 'all' && a.locSupport !== fMethod) return false;
    if (fDrive !== 'all') {
      if (a.locSupport === 'manual') return false;
      if (s.drive !== fDrive) return false;
    }
    if (!q) return true;
    return (a.name + ' ' + a.cat + ' ' + a.id + ' ' + a.note).toLowerCase().includes(q);
  });
}

function renderTable() {
  const tbody = document.getElementById('appBody');
  tbody.innerHTML = '';
  const visible = getFilteredApps();
  document.getElementById('visCount').textContent = visible.length;
  document.getElementById('visCountBtn').textContent = visible.length;
  document.getElementById('totCount').textContent = APPS.length;

  visible.forEach(a => {
    const s = state[a.id];
    const tr = document.createElement('tr');
    if (!s.selected) tr.className = 'disabled';

    const badge = a.locSupport === 'manual'
      ? `<span class="badge b-manual">Manual URL</span>`
      : a.locSupport === 'fixed'
        ? `<span class="badge b-warn">winget &middot; fixed path</span>`
        : `<span class="badge b-ok">winget &middot; latest</span>`;

    const isManual = a.locSupport === 'manual';
    const pathVal = resolvedPath(a);
    const pathCell = isManual
      ? `<a href="${a.url}" target="_blank" rel="noopener" style="color:var(--accent);font-size:12px">${a.url}</a>`
      : `<input class="path-input" type="text" value="${escapeAttr(pathVal)}" placeholder="${s.drive === 'default' ? 'Installer default location' : ''}" ${s.drive === 'default' ? 'disabled' : ''} data-id="${a.id}" oninput="onPathInput(this)">`;

    tr.innerHTML = `
      <td><input type="checkbox" ${s.selected ? 'checked' : ''} onchange="toggleApp('${a.id}', this.checked)"></td>
      <td class="name-cell"><strong>${escapeHtml(a.name)}</strong><small>${escapeHtml(a.note)} &middot; <code>${escapeHtml(a.id)}</code></small></td>
      <td>${badge}</td>
      <td>
        ${isManual ? '<span style="color:var(--muted);font-size:12px">&mdash;</span>' : `
        <select onchange="changeDrive('${a.id}', this.value)">
          <option value="default" ${s.drive === 'default' ? 'selected' : ''}>Default</option>
          ${DETECTED_DRIVES.map(d => `<option value="${escapeAttr(d.letter)}" ${s.drive === d.letter ? 'selected' : ''}>${escapeHtml(d.letter)}: drive</option>`).join('')}
          <option value="custom" ${s.drive === 'custom' ? 'selected' : ''}>Custom</option>
        </select>`}
      </td>
      <td>${pathCell}</td>
    `;
    tbody.appendChild(tr);
  });

  generateScript();
}

function toggleApp(id, checked) {
  state[id].selected = checked;
  renderTable();
}

function changeDrive(id, drive) {
  const app = APPS.find(x => x.id === id);
  if (drive === 'custom' && !state[id].path) {
    state[id].path = resolvedPath(app) || `${basePathFor('D')}\\\\${app.folder}`;
  }
  state[id].drive = drive;
  renderTable();
}

function onPathInput(el) {
  const id = el.dataset.id;
  state[id].drive = 'custom';
  state[id].path = el.value;
  const sel = el.closest('tr').querySelector('select');
  if (sel) sel.value = 'custom';
  generateScript();
}

function selectFiltered(flag) {
  getFilteredApps().forEach(a => { state[a.id].selected = flag; });
  renderTable();
}

function invertFiltered() {
  getFilteredApps().forEach(a => { state[a.id].selected = !state[a.id].selected; });
  renderTable();
}

function applyDriveFiltered(mode) {
  getFilteredApps().forEach(a => {
    if (a.locSupport === 'manual') return;
    state[a.id].drive = mode;
  });
  renderTable();
}

function resetFilters() {
  activeCat = 'All';
  document.getElementById('search').value = '';
  document.getElementById('filterSel').value = 'all';
  document.getElementById('filterMethod').value = 'all';
  document.getElementById('filterDrive').value = 'all';
  renderTabs();
  renderTable();
}

function selectPreset(mode) {
  APPS.forEach(a => {
    if (mode === 'recommended') state[a.id].selected = !!a.rec;
    else if (mode === 'all') state[a.id].selected = true;
    else state[a.id].selected = false;
  });
  renderTable();
}

function applyDriveAll(mode) {
  APPS.forEach(a => {
    if (a.locSupport === 'manual') return;
    if (mode === 'old') {
      state[a.id].drive = a.locSupport === 'fixed' ? 'default' : (a.prevDrive || 'default');
    } else if (mode === 'default') {
      state[a.id].drive = 'default';
    } else {
      state[a.id].drive = mode;
    }
  });
  renderTable();
}

function psQuote(str) {
  return "'" + String(str).replace(/'/g, "''") + "'";
}

function generateScript() {
  const selected = APPS.filter(a => state[a.id].selected);
  const wgApps = selected.filter(a => a.locSupport !== 'manual');
  const manualApps = selected.filter(a => a.locSupport === 'manual');
  const allowFallback = document.getElementById('optFallback').checked;
  const allowUpgrade = document.getElementById('optUpgrade').checked;

  document.getElementById('selCount').textContent = selected.length;
  document.getElementById('wingetCount').textContent = wgApps.length;
  document.getElementById('manualCount').textContent = manualApps.length;

  const now = new Date().toISOString().slice(0, 10);
  const lines = [
    `<#`,
    `  Clean Laptop Migration Script (Latest Versions via winget)`,
    `  Generated: ${now}`,
    `  Selected : ${wgApps.length} winget package(s), ${manualApps.length} manual link(s)`,
    ``,
    `  Preview commands safely:`,
    `    powershell -ExecutionPolicy Bypass -File .\\\\install-apps.ps1 -DryRun`,
    ``,
    `  Run installation (Administrator recommended for custom C:/D: paths):`,
    `    powershell -ExecutionPolicy Bypass -File .\\\\install-apps.ps1`,
    `#>`,
    `param([switch]$DryRun)`,
    ``,
    `Set-StrictMode -Version Latest`,
    `$ErrorActionPreference = 'Continue'`,
    ``,
    `if (-not (Get-Command winget -ErrorAction SilentlyContinue)) {`,
    `  Write-Error "winget is not available. Install 'App Installer' from Microsoft Store first."`,
    `  exit 1`,
    `}`,
    `$wingetErrors = @{`,
    `  -1978335189 = 'Already installed (up to date)'`,
    `  -1978335212 = 'Already installed'`,
    `  -1978335216 = 'Source/network error (run: winget source update)'`,
    `  -1978335197 = 'No applicable installer for this OS/arch'`,
    `  -1978335192 = 'Cancelled or blocked by UAC'`,
    `  -1978335174 = 'Installer hash mismatch / corrupted download'`,
    `  -1978335221 = 'Requires Administrator PowerShell'`,
    `  -1978335138 = 'msstore cert mismatch (update App Installer in MS Store)'`,
    `}`,
    `if (-not $DryRun) {`,
    `  Write-Host "Updating winget source..." -ForegroundColor DarkGray`,
    `  & winget source update --name winget | Out-Null`,
    `}`,
    ``,
    `$apps = @(`
  ];

  wgApps.forEach(a => {
    const p = resolvedPath(a).trim();
    lines.push(`  @{ Name = ${psQuote(a.name)}; Id = ${psQuote(a.id)}; Location = ${psQuote(p)}; Post = ${psQuote(a.post || '')} }`);
  });

  lines.push(
    `)`,
    ``,
    `$alreadyCodes = @(-1978335189, -1978335212) # already installed / no applicable upgrade`,
    `$results = @()`,
    `foreach ($app in $apps) {`,
    `  Write-Host "\\`n=== $($app.Name) ($($app.Id)) ===" -ForegroundColor Cyan`,
    `  $src = if ($app.Id -match '\\\\.') { 'winget' } else { 'msstore' }`,
    `  $baseArgs = @('install', '--id', $app.Id, '--exact', '--source', $src, '--accept-package-agreements', '--accept-source-agreements', '--disable-interactivity')`,
    allowUpgrade
      ? `  # Allow winget to upgrade already-installed apps to latest`
      : `  $baseArgs += '--no-upgrade'`,
    `  $argsWithLoc = @($baseArgs)`,
    `  if ($app.Location) {`,
    `    if (-not $DryRun) {`,
    `      New-Item -ItemType Directory -Path $app.Location -Force -ErrorAction SilentlyContinue | Out-Null`,
    `    }`,
    `    $argsWithLoc += @('--location', $app.Location)`,
    `    Write-Host "  Target: $($app.Location)" -ForegroundColor DarkGray`,
    `  } else {`,
    `    Write-Host "  Target: Installer default" -ForegroundColor DarkGray`,
    `  }`,
    ``,
    `  if ($DryRun) {`,
    `    Write-Host ("  [DryRun] winget " + ($argsWithLoc -join ' ')) -ForegroundColor Yellow`,
    `    $results += [pscustomobject]@{ App = $app.Name; Status = 'DryRun'; Location = $(if ($app.Location) { $app.Location } else { 'default' }) }`,
    `    continue`,
    `  }`,
    ``,
    `  & winget @argsWithLoc`,
    `  $code = $LASTEXITCODE`,
    ``,
    `  if ($alreadyCodes -contains $code) {`,
    `    Write-Host "  Already installed (skipping retry)." -ForegroundColor Green`,
    `    $results += [pscustomobject]@{ App = $app.Name; Status = 'Already installed'; Location = 'existing' }`,
    `    continue`,
    `  }`,
    ``,
    allowFallback
      ? `  if ($code -ne 0 -and $app.Location) {\\n    Write-Warning "  Custom --location may not be supported. Retrying with installer default..."\\n    & winget @baseArgs\\n    $code = $LASTEXITCODE\\n    if ($alreadyCodes -contains $code) {\\n      $results += [pscustomobject]@{ App = $app.Name; Status = 'Already installed'; Location = 'existing' }\\n      continue\\n    }\\n    if ($code -eq 0) {\\n      $results += [pscustomobject]@{ App = $app.Name; Status = 'Installed (default path)'; Location = 'default' }\\n      continue\\n    }\\n  }`
      : `  # Fallback disabled`,
    ``,
    `  if ($code -eq 0) {`,
    `    $results += [pscustomobject]@{ App = $app.Name; Status = 'Installed'; Location = $(if ($app.Location) { $app.Location } else { 'default' }) }`,
    `    if ($app.Post -eq 'nvm') {`,
    `      Write-Host "  Tip: Open a NEW terminal and run: nvm install lts; nvm use lts" -ForegroundColor Green`,
    `    }`,
    `  } else {`,
    `    Write-Warning "  Failed with exit code $code"`,
    `    $results += [pscustomobject]@{ App = $app.Name; Status = "Failed ($code)"; Location = $app.Location }`,
    `  }`,
    `}`,
    ``,
    `Write-Host "\\`n=== Migration Summary ===" -ForegroundColor Green`,
    `$results | Format-Table -AutoSize`
  );

  if (manualApps.length) {
    lines.push(``, `Write-Host "\\`n=== Manual Downloads Required ===" -ForegroundColor Magenta`);
    manualApps.forEach(a => {
      lines.push(`Write-Host "  - ${a.name.replace(/"/g, '`"')}: ${a.url}"`);
    });
  }

  document.getElementById('output').value = lines.join('\\n');
}

function downloadScript() {
  const blob = new Blob([document.getElementById('output').value], { type: 'text/plain;charset=utf-8' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'install-apps.ps1';
  a.click();
  URL.revokeObjectURL(a.href);
}

function showToast(msg) {
  const t = document.getElementById('toast');
  t.textContent = msg;
  t.classList.add('show');
  setTimeout(() => t.classList.remove('show'), 1800);
}

function copyText(txt, okMsg) {
  if (navigator.clipboard && window.isSecureContext) {
    navigator.clipboard.writeText(txt).then(() => showToast(okMsg)).catch(() => fallbackCopy(txt, okMsg));
  } else {
    fallbackCopy(txt, okMsg);
  }
}

function fallbackCopy(txt, okMsg) {
  const ta = document.createElement('textarea');
  ta.value = txt;
  ta.setAttribute('readonly', '');
  ta.style.position = 'fixed';
  ta.style.top = '-9999px';
  document.body.appendChild(ta);
  ta.select();
  try {
    document.execCommand('copy');
    showToast(okMsg);
  } catch (e) {
    showToast('Copy failed — select manually');
  }
  document.body.removeChild(ta);
}

function copyScript() {
  copyText(document.getElementById('output').value, 'Script copied!');
}

function fullHtmlSource() {
  return '<!DOCTYPE html>\\n' + document.documentElement.outerHTML;
}

function downloadHtml() {
  if (location.protocol === 'http:' || location.protocol === 'https:') {
    const a = document.createElement('a');
    a.href = '/download/rigshift.html';
    a.download = 'rigshift.html';
    a.click();
    return;
  }
  const blob = new Blob([fullHtmlSource()], { type: 'text/html;charset=utf-8' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'rigshift.html';
  a.click();
  URL.revokeObjectURL(a.href);
}

function copyHtml() {
  if (location.protocol === 'http:' || location.protocol === 'https:') {
    fetch('/download/rigshift.html')
      .then(r => r.text())
      .then(t => copyText(t, 'HTML copied!'))
      .catch(() => copyText(fullHtmlSource(), 'HTML copied!'));
  } else {
    copyText(fullHtmlSource(), 'HTML copied!');
  }
}

function exportConfig() {
  const payload = {
    baseC: document.getElementById('baseC').value,
    baseD: document.getElementById('baseD').value,
    state
  };
  const blob = new Blob([JSON.stringify(payload, null, 2)], { type: 'application/json' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'migration-choices.json';
  a.click();
  URL.revokeObjectURL(a.href);
}

function importConfig(ev) {
  const file = ev.target.files[0];
  if (!file) return;
  const r = new FileReader();
  r.onload = () => {
    try {
      const data = JSON.parse(r.result);
      if (data.baseC) document.getElementById('baseC').value = data.baseC;
      if (data.baseD) document.getElementById('baseD').value = data.baseD;
      if (data.state) {
        Object.keys(data.state).forEach(k => { if (state[k]) state[k] = data.state[k]; });
      }
      renderTable();
    } catch (e) {
      alert('Invalid JSON config file.');
    }
  };
  r.readAsText(file);
  ev.target.value = '';
}

function escapeHtml(s) {
  return String(s).replace(/[&<>"']/g, c => ({ '&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;' }[c]));
}
function escapeAttr(s) { return escapeHtml(s); }

['search'].forEach(id => { const el = document.getElementById(id); if (el) el.addEventListener('input', renderTable); });
['filterSel', 'filterMethod', 'filterDrive'].forEach(id => document.getElementById(id).addEventListener('change', renderTable));
['optFallback', 'optUpgrade'].forEach(id => document.getElementById(id).addEventListener('change', generateScript));

if (location.protocol === 'file:') {
  const pyBtn = document.getElementById('dlPyLink');
  if (pyBtn) pyBtn.style.display = 'none';
}

function fmtBytes(n) {
  if (n == null) return '';
  if (n < 1024) return n + ' B';
  if (n < 1024 * 1024) return (n / 1024).toFixed(1) + ' KB';
  if (n < 1024 * 1024 * 1024) return (n / (1024 * 1024)).toFixed(1) + ' MB';
  return (n / (1024 * 1024 * 1024)).toFixed(2) + ' GB';
}

let shareIsHost = false;
let currentShares = [];
let currentHostUserHome = '';

function addShare(overrideLabel, overridePath) {
  const label = overrideLabel != null ? overrideLabel : document.getElementById('shareLabel').value.trim();
  const path = overridePath != null ? overridePath : document.getElementById('sharePath').value.trim();
  const msg = document.getElementById('shareMsg');
  if (!path) {
    msg.style.color = 'var(--warn)';
    msg.textContent = 'Enter a folder or file path first.';
    return;
  }
  fetch('/api/shares/add', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ label, path })
  })
    .then(async r => {
      const data = await r.json().catch(() => ({}));
      if (!r.ok) throw new Error(data.error || 'Could not add share');
      if (overridePath == null) {
        document.getElementById('shareLabel').value = '';
        document.getElementById('sharePath').value = '';
      }
      msg.style.color = 'var(--ok)';
      msg.textContent = `Shared "${data.label}" → ${data.path}`;
      const autoScanEl = document.getElementById('optAutoScan');
      const shouldScan = !autoScanEl || autoScanEl.checked;
      loadShares();
      if (shouldScan) scanShare(data.label);
    })
    .catch(err => {
      msg.style.color = 'var(--danger)';
      msg.textContent = err.message;
    });
}

function removeShare(label) {
  fetch('/api/shares/remove', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ label })
  }).then(() => loadShares());
}

function togglePresetShare(label, path, checked) {
  if (checked) addShare(label, path);
  else removeShare(label);
}

function renderPresets() {
  if (!shareIsHost) return;
  const area = document.getElementById('presetArea');
  fetch('/api/presets')
    .then(r => r.ok ? r.json() : null)
    .then(data => {
      if (!data || !data.presets || !data.presets.length) {
        area.innerHTML = '';
        return;
      }
      const activePaths = new Set(currentShares.map(s => (s.path || '').toLowerCase()));
      const groups = {};
      data.presets.forEach(p => {
        if (!groups[p.group]) groups[p.group] = [];
        groups[p.group].push(p);
      });
      area.innerHTML = `<div style="font-size:11px;color:var(--muted);text-transform:uppercase;letter-spacing:0.04em;margin-bottom:6px">Quick-pick existing folders (check to share read-only)</div>` +
        Object.keys(groups).map(g => `
          <div style="margin-bottom:8px">
            <div style="font-size:11.5px;color:var(--accent);font-weight:600;margin-bottom:4px">${escapeHtml(g)}</div>
            <div style="display:flex;flex-wrap:wrap;gap:6px">
              ${groups[g].map(p => {
                const isOn = activePaths.has((p.path || '').toLowerCase());
                const tag = p.sensitive ? ' <span style="color:var(--warn)">(sensitive)</span>' : '';
                return `<label class="check-inline" title="${escapeAttr(p.path)}" style="background:var(--surface);border:1px solid ${isOn ? 'var(--accent)' : 'var(--border)'};border-radius:6px;padding:4px 8px;font-size:12px">
                  <input type="checkbox" class="preset-cb" ${isOn ? 'checked' : ''} data-label="${escapeAttr(p.label)}" data-path="${escapeAttr(p.path)}">
                  ${escapeHtml(p.label)}${tag}
                </label>`;
              }).join('')}
            </div>
          </div>
        `).join('');
      area.querySelectorAll('.preset-cb').forEach(cb => {
        cb.addEventListener('change', () => {
          togglePresetShare(cb.dataset.label, cb.dataset.path, cb.checked);
        });
      });
    })
    .catch(() => {});
}

function downloadMirrorScript() {
  if (!currentShares.length) return;
  const remap = document.getElementById('optRemapUser').checked;
  const baseUrl = location.origin;
  const psLines = [
    `<#`,
    `  Mirror Shared Files & Game Saves to Same Path`,
    `  Source Server: ${baseUrl}`,
    `  Preview safely: powershell -ExecutionPolicy Bypass -File .\\\\mirror-shares.ps1 -DryRun`,
    `  Mirror for real: powershell -ExecutionPolicy Bypass -File .\\\\mirror-shares.ps1`,
    `#>`,
    `param([switch]$DryRun)`,
    ``,
    `$ErrorActionPreference = 'Stop'`,
    `$server = ${psQuote(baseUrl)}`,
    `$oldHome = ${psQuote(currentHostUserHome)}`,
    `$remapUser = $${remap ? 'true' : 'false'}`,
    ``,
    `function Resolve-DestPath([string]$orig) {`,
    `  if ($remapUser -and $oldHome -and $orig.StartsWith($oldHome, [System.StringComparison]::OrdinalIgnoreCase)) {`,
    `    return $env:USERPROFILE + $orig.Substring($oldHome.Length)`,
    `  }`,
    `  return $orig`,
    `}`,
    ``,
    `$shares = @(`
  ];
  currentShares.forEach(s => {
    psLines.push(`  @{ Label = ${psQuote(s.label)}; OrigPath = ${psQuote(s.path || '')}; Type = ${psQuote(s.type)} }`);
  });
  psLines.push(
    `)`,
    ``,
    `foreach ($s in $shares) {`,
    `  $destRoot = Resolve-DestPath $s.OrigPath`,
    `  Write-Host "\\`n=== $($s.Label) -> $destRoot ===" -ForegroundColor Cyan`,
    `  $encLabel = [System.Uri]::EscapeDataString($s.Label)`,
    `  $manifest = Invoke-RestMethod -Uri "$server/api/manifest/$encLabel"`,
    `  foreach ($f in $manifest.files) {`,
    `    if ($s.Type -eq 'file') {`,
    `      $destFile = $destRoot`,
    `      $url = "$server/files/$encLabel"`,
    `    } else {`,
    `      $relWin = $f.rel -replace '/', '\\\\'`,
    `      $destFile = Join-Path $destRoot $relWin`,
    `      $encRel = ($f.rel -split '/' | ForEach-Object { [System.Uri]::EscapeDataString($_) }) -join '/'`,
    `      $url = "$server/files/$encLabel/$encRel"`,
    `    }`,
    `    if ($DryRun) {`,
    `      Write-Host "  [DryRun] $url -> $destFile" -ForegroundColor Yellow`,
    `    } else {`,
    `      $parent = Split-Path -Parent $destFile`,
    `      if ($parent -and -not (Test-Path -LiteralPath $parent)) {`,
    `        New-Item -ItemType Directory -Path $parent -Force | Out-Null`,
    `      }`,
    `      Write-Host "  Downloading $destFile"`,
    `      Invoke-WebRequest -Uri $url -OutFile $destFile -UseBasicParsing`,
    `    }`,
    `  }`,
    `}`,
    `Write-Host "\\`nDone!" -ForegroundColor Green`
  );
  const blob = new Blob([psLines.join('\\n')], { type: 'text/plain;charset=utf-8' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'mirror-shares.ps1';
  a.click();
  URL.revokeObjectURL(a.href);
}

function scanShare(label) {
  const box = document.getElementById('scanResultBox');
  box.style.display = '';
  box.style.color = 'var(--warn)';
  box.textContent = label ? `Scanning "${label}" locally (Defender + ClamAV if installed)...` : 'Scanning all shared folders locally (Defender + ClamAV if installed)...';
  fetch('/api/scan', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ label: label || '' })
  })
    .then(async r => {
      const data = await r.json().catch(() => ({}));
      if (!r.ok) throw new Error(data.error || 'Scan failed');
      const lines = [];
      let anyThreat = false;
      (data.results || []).forEach(res => {
        if (res.status === 'THREAT') anyThreat = true;
        lines.push(`[${res.status}] ${res.scanner} — ${res.label} (${res.path})`);
        if (res.detail) lines.push('  ' + res.detail);
      });
      box.style.color = anyThreat ? 'var(--danger)' : 'var(--ok)';
      box.textContent = lines.join('\\n') || 'No shares to scan.';
    })
    .catch(err => {
      box.style.color = 'var(--danger)';
      box.textContent = 'Scan error: ' + err.message;
    });
}

function loadShares() {
  if (location.protocol !== 'http:' && location.protocol !== 'https:') return;
  const panel = document.getElementById('sharePanel');
  const body = document.getElementById('shareBody');
  const sub = document.getElementById('shareSubtitle');
  const hostBox = document.getElementById('shareHostControls');
  const mirrorBtn = document.getElementById('mirrorBtn');
  const scanAllBtn = document.getElementById('scanAllBtn');
  const mirrorOpts = document.getElementById('mirrorOpts');
  fetch('/api/shares')
    .then(r => r.ok ? r.json() : null)
    .then(data => {
      if (!data) return;
      shareIsHost = !!data.is_host;
      currentShares = data.shares || [];
      currentHostUserHome = data.user_home || '';
      panel.style.display = '';
      hostBox.style.display = shareIsHost ? '' : 'none';
      mirrorBtn.style.display = currentShares.length ? '' : 'none';
      scanAllBtn.style.display = (shareIsHost && currentShares.length) ? '' : 'none';
      mirrorOpts.style.display = currentShares.length ? '' : 'none';
      if (shareIsHost) renderPresets();
      if (!currentShares.length) {
        sub.textContent = '(none configured)';
        body.innerHTML = shareIsHost
          ? `<div class="note" style="margin:0">No folders shared yet. Check any quick-pick folder above or add a custom path to share it read-only over the network.</div>`
          : `<div class="note" style="margin:0">No folders are currently shared by the host machine.</div>`;
        return;
      }
      sub.textContent = `(${currentShares.length} shared path${currentShares.length === 1 ? '' : 's'})`;
      body.innerHTML = currentShares.map(s => {
        const scanBtn = shareIsHost
          ? ` <a href="#" class="share-scan" data-label="${escapeAttr(s.label)}" style="color:var(--ok);margin-left:10px">Scan</a>`
          : '';
        const rmBtn = shareIsHost
          ? ` <a href="#" class="share-rm" data-label="${escapeAttr(s.label)}" style="color:var(--danger);margin-left:10px">Remove</a>`
          : '';
        const origHint = s.path ? ` <div style="font-size:11px;color:var(--muted);font-family:ui-monospace,monospace">${escapeHtml(s.path)}</div>` : '';
        if (s.type === 'file') {
          return `<div style="padding:6px 0;border-bottom:1px solid rgba(51,65,85,0.45);display:flex;justify-content:space-between;align-items:center;gap:12px">
            <span>&#128196; <strong>${escapeHtml(s.label)}</strong> <small style="color:var(--muted)">(${escapeHtml(fmtBytes(s.size))})</small>${origHint}</span>
            <span><a href="/files/${encodeURIComponent(s.label)}" style="color:var(--accent)">Download</a>${scanBtn}${rmBtn}</span>
          </div>`;
        }
        return `<div style="padding:6px 0;border-bottom:1px solid rgba(51,65,85,0.45);display:flex;justify-content:space-between;align-items:center;gap:12px">
          <span>&#128193; <strong>${escapeHtml(s.label)}</strong> <small style="color:var(--muted)">(${s.items} items)</small>${origHint}</span>
          <span><a href="#" class="share-browse" data-label="${escapeAttr(s.label)}" data-rel="" style="color:var(--accent)">Browse</a>${scanBtn}${rmBtn}</span>
        </div>`;
      }).join('');
      body.querySelectorAll('.share-scan').forEach(a => {
        a.addEventListener('click', ev => { ev.preventDefault(); scanShare(a.dataset.label); });
      });
      body.querySelectorAll('.share-rm').forEach(a => {
        a.addEventListener('click', ev => { ev.preventDefault(); removeShare(a.dataset.label); });
      });
      body.querySelectorAll('.share-browse').forEach(a => {
        a.addEventListener('click', ev => { ev.preventDefault(); browseShare(a.dataset.label, a.dataset.rel); });
      });
    })
    .catch(() => {});
}

function browseShare(label, rel) {
  const body = document.getElementById('shareBody');
  const url = '/api/list/' + encodeURIComponent(label) + (rel ? '/' + rel.split('/').map(encodeURIComponent).join('/') : '');
  fetch(url)
    .then(r => r.ok ? r.json() : null)
    .then(data => {
      if (!data) { body.innerHTML = '<div style="color:var(--danger)">Could not open folder.</div>'; return; }
      const parent = rel ? rel.split('/').slice(0, -1).join('/') : '';
      let html = `<div style="margin-bottom:8px;display:flex;gap:10px;align-items:center">
        <button type="button" id="shareBackBtn">&larr; All Shares</button>
        ${rel ? `<button type="button" id="shareUpBtn" data-label="${escapeAttr(label)}" data-rel="${escapeAttr(parent)}">&uarr; Up</button>` : ''}
        <code style="color:var(--muted)">${escapeHtml(label)}${rel ? '/' + escapeHtml(rel) : ''}</code>
      </div>`;
      if (!data.entries.length) {
        html += `<div class="note">Empty folder.</div>`;
      } else {
        html += data.entries.map(e => {
          const nextRel = rel ? rel + '/' + e.name : e.name;
          if (e.is_dir) {
            return `<div style="padding:5px 0;border-bottom:1px solid rgba(51,65,85,0.4);display:flex;justify-content:space-between">
              <span>&#128193; ${escapeHtml(e.name)}</span>
              <a href="#" class="share-open" data-label="${escapeAttr(label)}" data-rel="${escapeAttr(nextRel)}" style="color:var(--accent)">Open</a>
            </div>`;
          }
          const dl = '/files/' + encodeURIComponent(label) + '/' + nextRel.split('/').map(encodeURIComponent).join('/');
          return `<div style="padding:5px 0;border-bottom:1px solid rgba(51,65,85,0.4);display:flex;justify-content:space-between;gap:12px">
            <span>&#128196; ${escapeHtml(e.name)} <small style="color:var(--muted)">(${escapeHtml(fmtBytes(e.size))})</small></span>
            <a href="${dl}" style="color:var(--accent)">Download</a>
          </div>`;
        }).join('');
      }
      body.innerHTML = html;
      const backBtn = document.getElementById('shareBackBtn');
      if (backBtn) backBtn.addEventListener('click', loadShares);
      const upBtn = document.getElementById('shareUpBtn');
      if (upBtn) upBtn.addEventListener('click', () => browseShare(upBtn.dataset.label, upBtn.dataset.rel));
      body.querySelectorAll('.share-open').forEach(a => {
        a.addEventListener('click', ev => { ev.preventDefault(); browseShare(a.dataset.label, a.dataset.rel); });
      });
    });
}


// === Dynamic Drives & Auto-Discovery (Zero AI) ===
let DETECTED_DRIVES = [
  { letter: 'C', label: 'C:', default_base: 'C:\\\\Program Files', free_gb: 0 },
  { letter: 'D', label: 'D:', default_base: 'D:\\\\Programs', free_gb: 0 },
];
const DRIVE_BASES = { C: 'C:\\\\Program Files', D: 'D:\\\\Programs' };

function loadDrives() {
  if (location.protocol !== 'http:' && location.protocol !== 'https:') return;
  fetch('/api/drives')
    .then(r => r.ok ? r.json() : null)
    .then(data => {
      if (!data || !data.drives || !data.drives.length) return;
      DETECTED_DRIVES = data.drives;
      const host = document.getElementById('dynamicDriveBases');
      if (host) {
        host.innerHTML = DETECTED_DRIVES.map(d => {
          if (!DRIVE_BASES[d.letter]) DRIVE_BASES[d.letter] = d.default_base;
          const freeTxt = d.free_gb ? ` (${d.free_gb} GB free)` : '';
          return `<div class="field">
            <label>${escapeHtml(d.letter)}: folder${escapeHtml(freeTxt)}</label>
            <input type="text" class="drv-base-input" data-letter="${escapeAttr(d.letter)}" value="${escapeAttr(DRIVE_BASES[d.letter])}" style="width:165px">
          </div>`;
        }).join('');
        host.querySelectorAll('.drv-base-input').forEach(inp => {
          inp.addEventListener('input', () => {
            DRIVE_BASES[inp.dataset.letter] = inp.value;
            renderTable();
          });
        });
      }
      const fDrive = document.getElementById('filterDrive');
      if (fDrive) {
        const cur = fDrive.value;
        fDrive.innerHTML = '<option value="all">All</option><option value="default">Default</option>' +
          DETECTED_DRIVES.map(d => `<option value="${escapeAttr(d.letter)}">${escapeHtml(d.letter)}:</option>`).join('') +
          '<option value="custom">Custom</option>';
        fDrive.value = cur || 'all';
      }
      renderTable();
    })
    .catch(() => {});
}

function discoverApps() {
  const btn = document.getElementById('discoverBtn');
  if (!btn) return;
  btn.disabled = true;
  btn.textContent = 'Scanning winget...';
  fetch('/api/discover')
    .then(async r => {
      const data = await r.json().catch(() => ({}));
      if (!r.ok) throw new Error(data.error || 'Discovery failed');
      const existing = new Set(APPS.map(a => a.id.toLowerCase()));
      let added = 0;
      (data.apps || []).forEach(d => {
        if (existing.has(d.id.toLowerCase())) return;
        const safeFolder = d.name.replace(/[<>:"/\\\\|?*]+/g, '').trim().slice(0, 40) || d.id;
        APPS.push({
          id: d.id,
          name: d.name,
          cat: 'Discovered',
          folder: safeFolder,
          prevDrive: 'default',
          rec: false,
          locSupport: 'yes',
          note: `Auto-discovered (${d.version || 'latest'})`
        });
        state[d.id] = { selected: false, drive: 'default', path: '' };
        existing.add(d.id.toLowerCase());
        added++;
      });
      if (added > 0 && !categories.includes('Discovered')) {
        categories.push('Discovered');
        activeCat = 'Discovered';
        renderTabs();
      }
      renderTable();
      showToast(`Discovered ${data.total} installed apps (${added} new added)!`);
    })
    .catch(err => showToast('Error: ' + err.message))
    .finally(() => { btn.disabled = false; btn.textContent = 'Discover Installed Apps'; });
}

renderTabs();
renderTable();
loadDrives();
loadShares();
cpLoadLocalConfig();

// === Top-level Tab Switcher ===
function switchTopTab(tab) {
  const isMigrate = tab === 'migrate';
  const isQA = tab === 'qa';
  const isCopilot = tab === 'copilot';
  document.getElementById('viewMigrate').style.display = isMigrate ? '' : 'none';
  document.getElementById('viewQA').style.display = isQA ? '' : 'none';
  document.getElementById('viewCopilot').style.display = isCopilot ? '' : 'none';
  document.getElementById('navMigrate').classList.toggle('active', isMigrate);
  document.getElementById('navQA').classList.toggle('active', isQA);
  document.getElementById('navCopilot').classList.toggle('active', isCopilot);
  if (isQA) { renderQaTools(); renderQaChecklist(); }
  if (isCopilot) { cpLoadSshStatus(); cpLoadLocalConfig(); }
}

async function cpLoadLocalConfig() {
  try {
    const res = await fetch('/api/copilot/local-config');
    if (!res.ok) return;
    const data = await res.json();
    const panel = document.getElementById('cpLocalCfgPanel');
    if (!data.loaded || !data.config) { panel.style.display = 'none'; return; }
    const cfg = data.config;
    const ssh = cfg.ssh || {};
    if (ssh.user && ssh.host && !document.getElementById('cpRemote').value) {
      document.getElementById('cpRemote').value = `${ssh.user}@${ssh.host}`;
    }
    const parts = [];
    if (ssh.auth_on_new_pc) {
      parts.push(`<div><strong>Permanent SSH (Manual, Private Wi-Fi):</strong> <button type="button" style="padding:1px 7px;font-size:11px" onclick="copyText(${JSON.stringify(ssh.auth_on_new_pc)}, 'SSH cmd copied!')">Copy</button><br><code>${cpEsc(ssh.auth_on_new_pc)}</code></div>`);
    }
    if (ssh.alias) {
      parts.push(`<div><strong>Quick connect alias:</strong> <code>ssh ${cpEsc(ssh.alias)}</code></div>`);
    }
    if (cfg.clone_script) {
      const cc = `powershell -NoProfile -ExecutionPolicy Bypass -File ${cfg.clone_script}`;
      parts.push(`<div><strong>Clone repos (${(cfg.github_repos_found || []).length}):</strong> <button type="button" style="padding:1px 7px;font-size:11px" onclick="copyText(${JSON.stringify(cc)}, 'Clone cmd copied!')">Copy</button><br><code>${cpEsc(cc)}</code></div>`);
    }
    if ((cfg.cache_env_vars || []).length) {
      parts.push(`<div><strong>Tracked cache env vars (${cfg.cache_env_vars.length}):</strong> <code>${cpEsc(cfg.cache_env_vars.join(', '))}</code></div>`);
    }
    document.getElementById('cpLocalCfgBody').innerHTML = parts.join('');
    panel.style.display = '';
  } catch (_) {}
}

// === AI Copilot & SSH (Host-Only, Approval-First) ===
let cpMessages = [];
let cpCardCounter = 0;

function cpEsc(s) {
  return String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
}
function cpAppendMsg(role, text) {
  const log = document.getElementById('cpChatLog');
  const div = document.createElement('div');
  div.style.cssText = 'margin-bottom:10px;padding:8px 10px;border-radius:8px;border:1px solid var(--border);background:' + (role === 'user' ? '#132036' : 'var(--surface)');
  const label = role === 'user' ? 'You' : (role === 'tool' ? 'Tool Output' : 'Local LLM');
  div.innerHTML = `<div style="font-size:11px;color:var(--muted);margin-bottom:4px;font-weight:600">${label}</div><div style="white-space:pre-wrap;font-family:${role==='tool'?'ui-monospace,monospace':'inherit'};font-size:${role==='tool'?'12px':'13px'}">${cpEsc(text)}</div>`;
  log.appendChild(div);
  log.scrollTop = log.scrollHeight;
}
function cpAppendApprovalCard(tool, args, summary) {
  cpCardCounter += 1;
  const id = 'cpCard_' + cpCardCounter;
  const log = document.getElementById('cpChatLog');
  const card = document.createElement('div');
  card.id = id;
  card.style.cssText = 'margin-bottom:10px;padding:10px;border-radius:8px;border:1px solid var(--accent);background:rgba(56,189,248,0.06)';
  card.innerHTML = `
    <div style="font-size:12px;font-weight:700;color:var(--accent);margin-bottom:4px">Approval Required &mdash; <code>${cpEsc(tool)}</code></div>
    <div style="font-size:12.5px;margin-bottom:6px">${cpEsc(summary)}</div>
    <pre style="margin:0 0 8px;padding:6px 8px;background:#0b1220;border:1px solid var(--border);border-radius:6px;font-size:11.5px;white-space:pre-wrap">${cpEsc(JSON.stringify(args, null, 2))}</pre>
    <div style="display:flex;gap:8px">
      <button type="button" class="primary" id="${id}_ok">Approve &amp; Run</button>
      <button type="button" id="${id}_no">Reject</button>
    </div>`;
  log.appendChild(card);
  log.scrollTop = log.scrollHeight;
  document.getElementById(id + '_ok').addEventListener('click', () => cpRunApprovedTool(id, tool, args));
  document.getElementById(id + '_no').addEventListener('click', () => {
    card.style.borderColor = 'var(--border)';
    card.style.opacity = '0.6';
    card.querySelectorAll('button').forEach(b => b.disabled = true);
    cpAppendMsg('tool', `[REJECTED] ${tool}`);
  });
}
async function cpRunApprovedTool(cardId, tool, args) {
  const card = document.getElementById(cardId);
  card.querySelectorAll('button').forEach(b => b.disabled = true);
  try {
    const res = await fetch('/api/copilot/tool', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ tool, args })
    });
    const data = await res.json();
    if (!res.ok) {
      cpAppendMsg('tool', `[ERROR] ${data.error || res.statusText}`);
      return;
    }
    const text = typeof data.output === 'string' ? data.output : JSON.stringify(data.output, null, 2);
    cpAppendMsg('tool', text);
    if (data.clone_script) {
      const area = document.getElementById('cpGeneratedArea');
      area.style.display = '';
      area.innerHTML = `<div style="padding:8px 10px;border:1px solid var(--ok);border-radius:8px;background:rgba(52,211,153,0.08);display:flex;justify-content:space-between;align-items:center;gap:8px">
        <span style="font-size:12.5px">Generated <code>clone-missing-repos.ps1</code> from scanned Git remotes.</span>
        <button type="button" class="primary" id="cpDlCloneBtn">Download clone-missing-repos.ps1</button>
      </div>`;
      document.getElementById('cpDlCloneBtn').addEventListener('click', () => {
        const blob = new Blob([data.clone_script], { type: 'text/plain;charset=utf-8' });
        const a = document.createElement('a');
        a.href = URL.createObjectURL(blob);
        a.download = 'clone-missing-repos.ps1';
        a.click();
      });
    }
    cpMessages.push({ role: 'user', content: `Tool result for ${tool}:\\n${text.slice(0, 6000)}` });
  } catch (e) {
    cpAppendMsg('tool', `[ERROR] ${e.message}`);
  }
}
function cpQuickTool(tool) {
  const path = document.getElementById('cpTargetPath').value.trim();
  if (!path) { cpAppendMsg('tool', 'Enter a Target folder / file path first.'); return; }
  const args = { path };
  cpAppendApprovalCard(tool, args, `Run ${tool} on ${path}`);
}
let cpActiveJobId = '';
let cpPlanRows = [];
let cpHistoryLog = [];

function cpRunNoPathTool(tool) {
  cpAppendApprovalCard(tool, {}, `Run ${tool} (compares local vs. OneDrive user folders)`);
}
async function cpCleanupSshKey() {
  const res = await fetch('/api/copilot/ssh-cleanup', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: '{}' });
  const data = await res.json();
  const out = document.getElementById('cpSshOut');
  out.style.display = '';
  document.getElementById('cpSshBadge').textContent = '· No temp key generated yet';
  out.textContent = `Removed local key files: ${(data.removed || []).join(', ') || 'none'}\\n\\nRemote teardown command (run on NEW PC Admin PowerShell):\\n${data.teardown_cmd}`;
}
async function cpBuildPlan() {
  const path = document.getElementById('cpTargetPath').value.trim();
  const dest_base = document.getElementById('cpDestPath').value.trim() || 'D:\\\\Migrated';
  if (!path) { cpAppendMsg('tool', 'Enter a Target folder path first.'); return; }
  const res = await fetch('/api/copilot/plan', {
    method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ path, dest_base })
  });
  const data = await res.json();
  if (!res.ok) { cpAppendMsg('tool', '[PLAN ERROR] ' + (data.error || res.statusText)); return; }
  cpPlanRows = data.rows || [];
  document.getElementById('cpPlanWrap').style.display = '';
  document.getElementById('cpPlanNote').textContent = `· ${cpPlanRows.length} items from ${data.source_root}`;
  const tbody = document.getElementById('cpPlanBody');
  tbody.innerHTML = cpPlanRows.map((r, i) => `
    <tr>
      <td><input type="checkbox" ${r.use ? 'checked' : ''} data-pidx="${i}" class="cp-plan-use"></td>
      <td>${r.is_dir ? '📁' : '📄'} ${cpEsc(r.name)}</td>
      <td style="font-size:12px;color:var(--muted)">${cpEsc(r.size)} &middot; ${r.files} files</td>
      <td style="font-size:11.5px;color:${r.flags.length ? 'var(--warn)' : 'var(--ok)'}">${r.flags.length ? cpEsc(r.flags.join(', ')) : 'clean'}</td>
      <td><input type="text" value="${cpEsc(r.dst)}" data-pdst="${i}" class="cp-plan-dst" style="width:100%"></td>
    </tr>`).join('');
}
async function cpStartJob(args) {
  const bar = document.getElementById('cpJobBar');
  bar.style.display = '';
  document.getElementById('cpJobCancelBtn').disabled = false;
  const res = await fetch('/api/copilot/job/start', {
    method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(args)
  });
  const data = await res.json();
  if (!res.ok) { cpAppendMsg('tool', '[JOB ERROR] ' + (data.error || res.statusText)); return null; }
  cpActiveJobId = data.job_id;
  return new Promise(resolve => {
    const timer = setInterval(async () => {
      try {
        const sr = await fetch('/api/copilot/job/status?job_id=' + encodeURIComponent(data.job_id));
        const st = await sr.json();
        document.getElementById('cpJobStage').textContent = st.stage || st.status;
        document.getElementById('cpJobFill').style.width = (st.percent || 0) + '%';
        document.getElementById('cpJobMeta').textContent = st.speed_mbps ? `Last speed: ${st.speed_mbps} MB/s` : '';
        if (st.done) {
          clearInterval(timer);
          document.getElementById('cpJobCancelBtn').disabled = true;
          const msg = (st.log || []).join('\\n') + (st.error ? `\\n[ERROR] ${st.error}` : '');
          cpAppendMsg('tool', msg || `[${st.status}]`);
          const fence = '`'.repeat(3);
          cpHistoryLog.push(`### ${args.src} -> ${args.dst}\\n- Status: **${st.status}**${st.speed_mbps ? ` (${st.speed_mbps} MB/s)` : ''}\\n${fence}\\n${msg}\\n${fence}`);
          resolve(st);
        }
      } catch (e) { clearInterval(timer); resolve(null); }
    }, 600);
  });
}
async function cpCancelJob() {
  if (!cpActiveJobId) return;
  await fetch('/api/copilot/job/cancel', {
    method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ job_id: cpActiveJobId })
  });
}
async function cpRunPlanBatch() {
  const remote = document.getElementById('cpRemote').value.trim();
  if (!remote) { cpAppendMsg('tool', 'Enter New PC SSH target (user@ip) first.'); return; }
  const scan = document.getElementById('cpDefenderGate').checked;
  const skipEx = document.getElementById('cpSkipExisting').checked;
  const checks = Array.from(document.querySelectorAll('.cp-plan-use'));
  const dsts = Array.from(document.querySelectorAll('.cp-plan-dst'));
  const selected = cpPlanRows.map((r, i) => ({ ...r, use: checks[i].checked, dst: dsts[i].value.trim() })).filter(r => r.use);
  if (!selected.length) { cpAppendMsg('tool', 'No rows selected.'); return; }
  cpAppendMsg('tool', `Starting batch copy for ${selected.length} approved row(s)...`);
  for (const r of selected) {
    await cpStartJob({ src: r.src, dst: r.dst, remote, scan_defender: scan, skip_existing: skipEx });
  }
}
function cpExportReport() {
  const md = `# RigShift Migration Report\\n\\nGenerated: ${new Date().toISOString()}\\n\\n` + (cpHistoryLog.length ? cpHistoryLog.join('\\n\\n') : '_No copy jobs executed in this session yet._');
  const blob = new Blob([md], { type: 'text/markdown;charset=utf-8' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'rigshift-migration-report.md';
  a.click();
}
function cpQueueCopy() {
  const src = document.getElementById('cpTargetPath').value.trim();
  const dst = document.getElementById('cpDestPath').value.trim();
  const remote = document.getElementById('cpRemote').value.trim();
  const scan = document.getElementById('cpDefenderGate').checked;
  const skipEx = document.getElementById('cpSkipExisting').checked;
  if (!src || !dst || !remote) {
    cpAppendMsg('tool', 'Fill in Target path, Remote destination path, and New PC SSH target (user@ip).');
    return;
  }
  cpStartJob({ src, dst, remote, scan_defender: scan, skip_existing: skipEx });
}
function cpClearChat() {
  cpMessages = [];
  document.getElementById('cpChatLog').innerHTML = '';
  document.getElementById('cpGeneratedArea').style.display = 'none';
}
async function cpLoadModels() {
  const provider = document.getElementById('cpProvider').value;
  const endpoint = document.getElementById('cpEndpoint').value.trim();
  const status = document.getElementById('cpModelStatus');
  status.textContent = 'Querying local endpoint...';
  try {
    const q = new URLSearchParams({ provider, endpoint });
    const res = await fetch('/api/copilot/models?' + q.toString());
    const data = await res.json();
    if (!res.ok) { status.textContent = 'Could not load models: ' + (data.error || res.statusText); return; }
    const dl = document.getElementById('cpModelList');
    dl.innerHTML = (data.models || []).map(m => `<option value="${cpEsc(m)}"></option>`).join('');
    if ((data.models || []).length && !document.getElementById('cpModel').value) {
      document.getElementById('cpModel').value = data.models[0];
    }
    status.textContent = `Found ${(data.models || []).length} model(s).`;
  } catch (e) {
    status.textContent = 'Connection error: ' + e.message;
  }
}
async function cpSendChat() {
  const input = document.getElementById('cpChatInput');
  const text = input.value.trim();
  if (!text) return;
  const provider = document.getElementById('cpProvider').value;
  const endpoint = document.getElementById('cpEndpoint').value.trim();
  const model = document.getElementById('cpModel').value.trim();
  if (!model) { cpAppendMsg('tool', 'Pick or enter a local model name first (click Load Models).'); return; }
  input.value = '';
  cpAppendMsg('user', text);
  cpMessages.push({ role: 'user', content: text });
  const btn = document.getElementById('cpSendBtn');
  btn.disabled = true; btn.textContent = 'Thinking...';
  try {
    const res = await fetch('/api/copilot/chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ provider, endpoint, model, messages: cpMessages })
    });
    const data = await res.json();
    if (!res.ok) { cpAppendMsg('tool', `[LLM ERROR] ${data.error || res.statusText}`); return; }
    const reply = data.reply || '';
    cpAppendMsg('assistant', reply);
    cpMessages.push({ role: 'assistant', content: reply });
    if (data.proposed_tool && data.proposed_tool.tool) {
      cpAppendApprovalCard(data.proposed_tool.tool, data.proposed_tool.args || {}, data.proposed_tool.reason || 'Proposed by local LLM');
    }
  } catch (e) {
    cpAppendMsg('tool', `[LLM ERROR] ${e.message}`);
  } finally {
    btn.disabled = false; btn.textContent = 'Send';
  }
}
function cpToggleSshBox() {
  const box = document.getElementById('cpSshBox');
  box.style.display = box.style.display === 'none' ? '' : 'none';
}
async function cpLoadSshStatus() {
  try {
    const res = await fetch('/api/copilot/ssh-status');
    const data = await res.json();
    if (!res.ok) return;
    document.getElementById('cpSshBadge').textContent = data.key_exists ? '· Temp key ready (~/.ssh/rigshift_temp)' : '· No temp key generated yet';
    const out = document.getElementById('cpSshOut');
    if (data.key_exists) {
      out.style.display = '';
      out.textContent = `Public Key:\\n${data.pub_key}\\n\\nAuthorize on NEW PC (Admin PowerShell):\\n${data.auth_cmd}\\n\\nFinish & Disable SSH on NEW PC (Admin PowerShell):\\n${data.teardown_cmd}`;
    }
  } catch (_) {}
}
async function cpGenSshKey() {
  const res = await fetch('/api/copilot/ssh-keygen', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: '{}' });
  const data = await res.json();
  const out = document.getElementById('cpSshOut');
  out.style.display = '';
  if (!res.ok) { out.textContent = 'Error: ' + (data.error || res.statusText); return; }
  document.getElementById('cpSshBadge').textContent = '· Temp key ready (~/.ssh/rigshift_temp)';
  out.textContent = `Public Key:\\n${data.pub_key}\\n\\nAuthorize on NEW PC (Admin PowerShell):\\n${data.auth_cmd}\\n\\nFinish & Disable SSH on NEW PC (Admin PowerShell):\\n${data.teardown_cmd}`;
}
async function cpTestSsh() {
  const remote = document.getElementById('cpRemote').value.trim();
  if (!remote) { cpAppendMsg('tool', 'Enter New PC SSH target (user@ip) first.'); return; }
  const out = document.getElementById('cpSshOut');
  out.style.display = '';
  out.textContent = 'Testing SSH connection...';
  const res = await fetch('/api/copilot/tool', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ tool: 'test_ssh', args: { remote } })
  });
  const data = await res.json();
  out.textContent = res.ok ? data.output : ('Error: ' + (data.error || res.statusText));
}

// === New Laptop QA: Verified winget Tools ===
const QA_TOOLS = [
  { id: 'CPUID.CPU-Z', name: 'CPU-Z', role: 'CPU, RAM speed/channels, motherboard, BIOS', folder: 'CPU-Z', rec: true },
  { id: 'TechPowerUp.GPU-Z', name: 'GPU-Z', role: 'GPU chip, VRAM, bus width, ROPs/TMUs', folder: 'GPU-Z', rec: true },
  { id: 'REALiX.HWiNFO', name: 'HWiNFO64', role: 'Live temps, wattage, clocks, throttling sensors', folder: 'HWiNFO', rec: true },
  { id: 'CrystalDewWorld.CrystalDiskInfo', name: 'CrystalDiskInfo', role: 'SSD health, power-on hours, total writes', folder: 'CrystalDiskInfo', rec: true },
  { id: 'CrystalDewWorld.CrystalDiskMark', name: 'CrystalDiskMark', role: 'SSD sequential & random read/write speeds', folder: 'CrystalDiskMark', rec: true },
  { id: 'Maxon.CinebenchR23', name: 'Cinebench R23', role: 'CPU single/multi-core benchmark & thermal check', folder: 'CinebenchR23', rec: true },
  { id: 'OCBase.OCCT.Personal', name: 'OCCT Personal', role: 'All-in-one CPU, GPU, RAM, VRAM stability stress test', folder: 'OCCT', rec: true },
  { id: 'Geeks3D.FurMark.2', name: 'FurMark 2', role: 'Quick GPU thermal & power stress test', folder: 'FurMark2', rec: true },
  { id: 'Unigine.SuperpositionBenchmark', name: 'Unigine Superposition', role: 'Realistic 3D GPU benchmark', folder: 'Superposition', rec: false },
  { id: 'Unigine.HeavenBenchmark', name: 'Unigine Heaven', role: 'Classic looping GPU stability benchmark', folder: 'Heaven', rec: false },
  { id: 'FinalWire.AIDA64.Extreme', name: 'AIDA64 Extreme', role: 'Deep hardware info & stress tests (trial)', folder: 'AIDA64', rec: false },
];

const qaToolState = {};
QA_TOOLS.forEach(t => { qaToolState[t.id] = { selected: t.rec, drive: 'default' }; });

function qaTargetPath(t) {
  const dr = qaToolState[t.id].drive;
  if (dr === 'default') return '';
  return basePathFor(dr) + '\\\\' + t.folder;
}

function renderQaTools() {
  const tbody = document.getElementById('qaToolsBody');
  if (!tbody) return;
  tbody.innerHTML = '';
  QA_TOOLS.forEach(t => {
    const s = qaToolState[t.id];
    const tr = document.createElement('tr');
    if (!s.selected) tr.className = 'disabled';
    const pathText = qaTargetPath(t) || 'Installer default';
    tr.innerHTML = `
      <td><input type="checkbox" ${s.selected ? 'checked' : ''} data-id="${t.id}" class="qa-tool-cb"></td>
      <td class="name-cell"><strong>${escapeHtml(t.name)}</strong><small>${escapeHtml(t.role)} &middot; <code>${escapeHtml(t.id)}</code></small></td>
      <td>
        <select data-id="${t.id}" class="qa-tool-drive">
          <option value="default" ${s.drive === 'default' ? 'selected' : ''}>Default</option>
          <option value="C" ${s.drive === 'C' ? 'selected' : ''}>C: drive</option>
          <option value="D" ${s.drive === 'D' ? 'selected' : ''}>D: drive</option>
        </select>
      </td>
      <td><code style="font-size:11.5px;color:var(--muted)">${escapeHtml(pathText)}</code></td>
    `;
    tbody.appendChild(tr);
  });
  tbody.querySelectorAll('.qa-tool-cb').forEach(cb => {
    cb.addEventListener('change', () => { qaToolState[cb.dataset.id].selected = cb.checked; renderQaTools(); });
  });
  tbody.querySelectorAll('.qa-tool-drive').forEach(sel => {
    sel.addEventListener('change', () => { qaToolState[sel.dataset.id].drive = sel.value; renderQaTools(); });
  });
  generateQaScript();
}

function setQaToolsPreset(mode) {
  QA_TOOLS.forEach(t => {
    if (mode === 'rec') qaToolState[t.id].selected = t.rec;
    else if (mode === 'all') qaToolState[t.id].selected = true;
    else if (mode === 'none') qaToolState[t.id].selected = false;
    else if (mode === 'D' || mode === 'C' || mode === 'default') qaToolState[t.id].drive = mode;
  });
  renderQaTools();
}

function generateQaScript() {
  const chosen = QA_TOOLS.filter(t => qaToolState[t.id].selected);
  const el = document.getElementById('qaToolCount');
  if (el) el.textContent = chosen.length;
  const lines = [
    `<#`,
    `  New Laptop QA & Benchmark Tools Installer (Latest via winget)`,
    `  Preview: powershell -ExecutionPolicy Bypass -File .\\\\install-qa-tools.ps1 -DryRun`,
    `  Install: powershell -ExecutionPolicy Bypass -File .\\\\install-qa-tools.ps1`,
    `#>`,
    `param([switch]$DryRun)`,
    `$tools = @(`
  ];
  chosen.forEach(t => {
    lines.push(`  @{ Name = ${psQuote(t.name)}; Id = ${psQuote(t.id)}; Location = ${psQuote(qaTargetPath(t))} }`);
  });
  lines.push(
    `)`,
    `if (-not (Get-Command winget -ErrorAction SilentlyContinue)) {`,
    `  Write-Error "winget is not available. Install 'App Installer' from Microsoft Store first."`,
    `  exit 1`,
    `}`,
    `$wingetErrors = @{`,
    `  -1978335189 = 'Already installed (up to date)'`,
    `  -1978335212 = 'Already installed'`,
    `  -1978335216 = 'Source/network error (run: winget source update)'`,
    `  -1978335197 = 'No applicable installer for this OS/arch'`,
    `  -1978335192 = 'Cancelled or blocked by UAC'`,
    `  -1978335174 = 'Installer hash mismatch / corrupted download'`,
    `  -1978335221 = 'Requires Administrator PowerShell'`,
    `  -1978335138 = 'msstore cert mismatch (update App Installer or use --source winget)'`,
    `}`,
    `if (-not $DryRun) {`,
    `  Write-Host "Updating winget sources..." -ForegroundColor DarkGray`,
    `  & winget source update | Out-Null`,
    `}`,
    `$alreadyCodes = @(-1978335189, -1978335212)`,
    `$results = @()`,
    `foreach ($t in $tools) {`,
    `  Write-Host "\\`n=== $($t.Name) ($($t.Id)) ===" -ForegroundColor Cyan`,
    `  $base = @('install', '--id', $t.Id, '--exact', '--source', 'winget', '--accept-package-agreements', '--accept-source-agreements', '--disable-interactivity')`,
    `  $cmd = @($base)`,
    `  if ($t.Location) {`,
    `    if (-not $DryRun) { New-Item -ItemType Directory -Path $t.Location -Force -ErrorAction SilentlyContinue | Out-Null }`,
    `    $cmd += @('--location', $t.Location)`,
    `  }`,
    `  if ($DryRun) {`,
    `    Write-Host ("  [DryRun] winget " + ($cmd -join ' ')) -ForegroundColor Yellow`,
    `    $results += [pscustomobject]@{ Tool = $t.Name; Status = 'DryRun' }`,
    `    continue`,
    `  }`,
    `  & winget @cmd`,
    `  $code = $LASTEXITCODE`,
    `  if ($alreadyCodes -contains $code) {`,
    `    $results += [pscustomobject]@{ Tool = $t.Name; Status = 'Already installed' }`,
    `    continue`,
    `  }`,
    `  if ($code -ne 0 -and $t.Location) {`,
    `    Write-Warning "  Custom --location not supported. Retrying with installer default..."`,
    `    & winget @base`,
    `    $code = $LASTEXITCODE`,
    `    if ($alreadyCodes -contains $code) { $results += [pscustomobject]@{ Tool = $t.Name; Status = 'Already installed' }; continue }`,
    `    if ($code -eq 0) { $results += [pscustomobject]@{ Tool = $t.Name; Status = 'Installed (default)' }; continue }`,
    `  }`,
    `  $statusMsg = if ($code -eq 0) { 'Installed' } elseif ($wingetErrors.ContainsKey($code)) { "Failed ($code): $($wingetErrors[$code])" } else { "Failed ($code)" }`,
    `  $results += [pscustomobject]@{ Tool = $t.Name; Status = $statusMsg }`,
    `}`,
    `Write-Host "\\`n=== QA Tools Summary ===" -ForegroundColor Green`,
    `$results | Format-Table -AutoSize`
  );
  const ta = document.getElementById('qaScriptOut');
  if (ta) ta.value = lines.join('\\n');
}

function downloadQaScript() {
  const blob = new Blob([document.getElementById('qaScriptOut').value], { type: 'text/plain;charset=utf-8' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'install-qa-tools.ps1';
  a.click();
  URL.revokeObjectURL(a.href);
}

function copyQaScript() {
  copyText(document.getElementById('qaScriptOut').value, 'QA script copied!');
}

function buildSpecsCheckScript() {
  return [
    `<#`,
    `  New Laptop Hardware & Battery Spec Dump`,
    `  Outputs: .\\\\laptop-specs-report.txt and .\\\\battery-report.html`,
    `#>`,
    `$out = Join-Path (Get-Location) 'laptop-specs-report.txt'`,
    `$bat = Join-Path (Get-Location) 'battery-report.html'`,
    `$lines = @()`,
    `$lines += "=== NEW LAPTOP SPECS REPORT ($(Get-Date -Format 'yyyy-MM-dd HH:mm')) ==="`,
    `$cs = Get-CimInstance Win32_ComputerSystem`,
    `$bios = Get-CimInstance Win32_BIOS`,
    `$os = Get-CimInstance Win32_OperatingSystem`,
    `$lines += "Model: $($cs.Manufacturer) $($cs.Model)"`,
    `$lines += "Serial: $($bios.SerialNumber) | BIOS: $($bios.SMBIOSBIOSVersion)"`,
    `$lines += "OS: $($os.Caption) ($($os.Version))"`,
    `$lines += "\\`n--- CPU ---"`,
    `Get-CimInstance Win32_Processor | ForEach-Object { $lines += "$($_.Name) | Cores: $($_.NumberOfCores) | Threads: $($_.NumberOfLogicalProcessors)" }`,
    `$lines += "\\`n--- RAM ---"`,
    `Get-CimInstance Win32_PhysicalMemory | ForEach-Object { $lines += ("{0} GB @ {1} MHz | {2} ({3})" -f [math]::Round($_.Capacity/1GB,1), $_.Speed, $_.Manufacturer, $_.DeviceLocator) }`,
    `$lines += "\\`n--- GPU & DISPLAY ---"`,
    `Get-CimInstance Win32_VideoController | ForEach-Object { $lines += "$($_.Name) | Res: $($_.CurrentHorizontalResolution)x$($_.CurrentVerticalResolution) @ $($_.CurrentRefreshRate) Hz" }`,
    `$lines += "\\`n--- STORAGE ---"`,
    `Get-PhysicalDisk | ForEach-Object { $lines += "$($_.FriendlyName) | $([math]::Round($_.Size/1GB,0)) GB | $($_.MediaType) | Health: $($_.HealthStatus)" }`,
    `$lines += "\\`n--- WI-FI / NETWORK ---"`,
    `Get-NetAdapter | Where-Object Status -eq 'Up' | ForEach-Object { $lines += "$($_.Name): $($_.InterfaceDescription) ($($_.LinkSpeed))" }`,
    `$lines += "\\`n--- WINDOWS ACTIVATION ---"`,
    `$lic = Get-CimInstance SoftwareLicensingProduct -Filter "ApplicationID='55c92734-d682-4d71-983e-d6ec3f16059f' AND PartialProductKey IS NOT NULL" | Select-Object -First 1`,
    `$lines += "LicenseStatus: $(if ($lic) { $lic.LicenseStatus } else { 'Unknown' }) (1 = Licensed)"`,
    `$lines | Set-Content -LiteralPath $out -Encoding UTF8`,
    `powercfg /batteryreport /output "$bat" | Out-Null`,
    `Write-Host "Saved: $out" -ForegroundColor Green`,
    `Write-Host "Saved: $bat" -ForegroundColor Green`,
    `Start-Process "$bat"`
  ].join('\\n');
}

function downloadSpecsScript() {
  const blob = new Blob([buildSpecsCheckScript()], { type: 'text/plain;charset=utf-8' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'run-specs-check.ps1';
  a.click();
  URL.revokeObjectURL(a.href);
}

function copySpecsScript() {
  copyText(buildSpecsCheckScript(), 'Specs script copied!');
}

// === Interactive New Laptop Return-Window Checklist ===
const QA_CHECKS = [
  { id: 'c1', g: 'Specs & Activation', text: 'CPU, RAM size/speed/dual-channel match order (CPU-Z)' },
  { id: 'c2', g: 'Specs & Activation', text: 'GPU model, VRAM & bus width match order (GPU-Z)' },
  { id: 'c3', g: 'Specs & Activation', text: 'Windows activated & BIOS/serial number match box' },
  { id: 'c4', g: 'Storage (SSD)', text: 'CrystalDiskInfo: Health 100%, low power-on hours & writes (actually new)' },
  { id: 'c5', g: 'Storage (SSD)', text: 'CrystalDiskMark: Read/Write speeds match NVMe spec' },
  { id: 'c6', g: 'Thermals & Stress Tests', text: 'Cinebench R23 multi-core run completed without crash or severe throttling' },
  { id: 'c7', g: 'Thermals & Stress Tests', text: 'FurMark 2 / Superposition GPU run stable (no artifacts, normal temps)' },
  { id: 'c8', g: 'Thermals & Stress Tests', text: 'OCCT 15–30 min stability test: 0 errors, no BSOD, no extreme coil whine' },
  { id: 'c9', g: 'Memory (RAM)', text: 'OCCT RAM test or mdsched.exe passed with 0 errors' },
  { id: 'c10', g: 'Battery & Charger', text: 'powercfg /batteryreport: Full Charge ≈ Design Capacity (~0–2% wear)' },
  { id: 'c11', g: 'Battery & Charger', text: 'Charger delivers full wattage & stays connected under heavy load' },
  { id: 'c12', g: 'Display & Chassis', text: 'No dead/stuck pixels (test solid white, black, R, G, B)' },
  { id: 'c13', g: 'Display & Chassis', text: 'Backlight bleed acceptable on black screen in dim room' },
  { id: 'c14', g: 'Display & Chassis', text: 'Native refresh rate (120/144/240 Hz) actually enabled in Windows' },
  { id: 'c15', g: 'Display & Chassis', text: 'Hinges smooth, lid closes flush, no creaking or uneven gaps' },
  { id: 'c16', g: 'Input, Audio & Ports', text: 'Every keyboard key & backlight registers cleanly (no double-typing)' },
  { id: 'c17', g: 'Input, Audio & Ports', text: 'Trackpad clicks evenly & multi-finger gestures work' },
  { id: 'c18', g: 'Input, Audio & Ports', text: 'Speakers (L/R stereo), headphone jack & mic recording clean' },
  { id: 'c19', g: 'Input, Audio & Ports', text: 'Webcam & privacy shutter work properly' },
  { id: 'c20', g: 'Input, Audio & Ports', text: 'All USB-A / USB-C / HDMI / Ethernet / SD ports tested' },
  { id: 'c21', g: 'Input, Audio & Ports', text: 'Wi-Fi speed & Bluetooth pairing stable' },
  { id: 'c22', g: 'Input, Audio & Ports', text: 'Sleep / wake cycle works cleanly without crashing or draining fast' },
];

const QA_STORE_KEY = 'laptop_qa_checklist_v1';
let qaCheckState = {};
try { qaCheckState = JSON.parse(localStorage.getItem(QA_STORE_KEY) || '{}') || {}; } catch (e) { qaCheckState = {}; }

function saveQaChecks() {
  try { localStorage.setItem(QA_STORE_KEY, JSON.stringify(qaCheckState)); } catch (e) {}
}

function renderQaChecklist() {
  const host = document.getElementById('qaChecklistHost');
  if (!host) return;
  const groups = {};
  QA_CHECKS.forEach(c => { (groups[c.g] = groups[c.g] || []).push(c); });
  host.innerHTML = Object.keys(groups).map(g => {
    const rows = groups[g].map(c => {
      const st = qaCheckState[c.id] || { status: '', note: '' };
      return `<div style="display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px;padding:7px 0;border-bottom:1px solid rgba(51,65,85,0.45)">
        <span style="flex:1;min-width:240px;font-size:13px">${escapeHtml(c.text)}</span>
        <div style="display:flex;gap:4px;align-items:center">
          <button type="button" class="qa-btn pass ${st.status === 'pass' ? 'active' : ''}" data-id="${c.id}" data-st="pass">Pass</button>
          <button type="button" class="qa-btn fail ${st.status === 'fail' ? 'active' : ''}" data-id="${c.id}" data-st="fail">Fail</button>
          <button type="button" class="qa-btn na ${st.status === 'na' ? 'active' : ''}" data-id="${c.id}" data-st="na">N/A</button>
          <input type="text" class="qa-note" placeholder="Notes / score..." value="${escapeAttr(st.note || '')}" data-id="${c.id}">
        </div>
      </div>`;
    }).join('');
    return `<div class="qa-group-title">${escapeHtml(g)}</div>${rows}`;
  }).join('');

  host.querySelectorAll('.qa-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      const id = btn.dataset.id;
      const cur = qaCheckState[id] || { status: '', note: '' };
      cur.status = cur.status === btn.dataset.st ? '' : btn.dataset.st;
      qaCheckState[id] = cur;
      saveQaChecks();
      renderQaChecklist();
    });
  });
  host.querySelectorAll('.qa-note').forEach(inp => {
    inp.addEventListener('input', () => {
      const id = inp.dataset.id;
      qaCheckState[id] = qaCheckState[id] || { status: '', note: '' };
      qaCheckState[id].note = inp.value;
      saveQaChecks();
    });
  });
  updateQaProgress();
}

function updateQaProgress() {
  const total = QA_CHECKS.length;
  let pass = 0, fail = 0, na = 0;
  QA_CHECKS.forEach(c => {
    const s = (qaCheckState[c.id] || {}).status;
    if (s === 'pass') pass++;
    else if (s === 'fail') fail++;
    else if (s === 'na') na++;
  });
  const el = document.getElementById('qaProgressText');
  if (el) el.textContent = `${pass} passed · ${fail} failed · ${na} N/A · ${total - pass - fail - na} pending (${total} total)`;
  const bp = document.getElementById('qaBarPass');
  const bf = document.getElementById('qaBarFail');
  const bn = document.getElementById('qaBarNa');
  if (bp) bp.style.width = (pass / total * 100) + '%';
  if (bf) bf.style.width = (fail / total * 100) + '%';
  if (bn) bn.style.width = (na / total * 100) + '%';
}

function resetQaChecklist() {
  qaCheckState = {};
  saveQaChecks();
  renderQaChecklist();
}

function exportQaReport() {
  const now = new Date().toISOString().slice(0, 10);
  const lines = [`# New Laptop QA Report (${now})`, ''];
  const groups = {};
  QA_CHECKS.forEach(c => { (groups[c.g] = groups[c.g] || []).push(c); });
  Object.keys(groups).forEach(g => {
    lines.push(`## ${g}`, '');
    groups[g].forEach(c => {
      const st = qaCheckState[c.id] || { status: 'pending', note: '' };
      const tag = (st.status || 'PENDING').toUpperCase();
      lines.push(`- **[${tag}]** ${c.text}${st.note ? ' — ' + st.note : ''}`);
    });
    lines.push('');
  });
  const blob = new Blob([lines.join('\\n')], { type: 'text/markdown;charset=utf-8' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = `new-laptop-qa-${now}.md`;
  a.click();
  URL.revokeObjectURL(a.href);
}

// === Interactive Browser Hardware Tests ===
const PIXEL_COLORS = ['#ffffff', '#000000', '#ff0000', '#00ff00', '#0000ff', '#808080'];
let pixelOverlay = null, pixelIdx = 0;

function startPixelTest() {
  pixelIdx = 0;
  pixelOverlay = document.createElement('div');
  pixelOverlay.style.cssText = 'position:fixed;inset:0;z-index:99999;cursor:pointer;background:' + PIXEL_COLORS[0];
  pixelOverlay.title = 'Click or press Arrow keys to cycle. Esc to exit.';
  pixelOverlay.addEventListener('click', () => {
    pixelIdx = (pixelIdx + 1) % PIXEL_COLORS.length;
    pixelOverlay.style.background = PIXEL_COLORS[pixelIdx];
  });
  document.body.appendChild(pixelOverlay);
  if (pixelOverlay.requestFullscreen) pixelOverlay.requestFullscreen().catch(() => {});
  document.addEventListener('keydown', onPixelKey);
  document.addEventListener('fullscreenchange', onPixelFsChange);
}
function onPixelKey(e) {
  if (!pixelOverlay) return;
  if (e.key === 'Escape') { stopPixelTest(); }
  else if (e.key === 'ArrowRight' || e.key === ' ') {
    e.preventDefault();
    pixelIdx = (pixelIdx + 1) % PIXEL_COLORS.length;
    pixelOverlay.style.background = PIXEL_COLORS[pixelIdx];
  } else if (e.key === 'ArrowLeft') {
    e.preventDefault();
    pixelIdx = (pixelIdx - 1 + PIXEL_COLORS.length) % PIXEL_COLORS.length;
    pixelOverlay.style.background = PIXEL_COLORS[pixelIdx];
  }
}
function onPixelFsChange() {
  if (pixelOverlay && !document.fullscreenElement) stopPixelTest();
}
function stopPixelTest() {
  document.removeEventListener('keydown', onPixelKey);
  document.removeEventListener('fullscreenchange', onPixelFsChange);
  if (document.fullscreenElement && document.exitFullscreen) document.exitFullscreen().catch(() => {});
  if (pixelOverlay) { pixelOverlay.remove(); pixelOverlay = null; }
}

let hzRunning = false, hzRaf = 0, hzFrames = 0, hzStart = 0;
function toggleHzTest() {
  const btn = document.getElementById('hzBtn');
  const out = document.getElementById('hzOut');
  if (hzRunning) {
    hzRunning = false;
    cancelAnimationFrame(hzRaf);
    btn.textContent = 'Start Hz Test';
    return;
  }
  hzRunning = true;
  hzFrames = 0;
  hzStart = performance.now();
  btn.textContent = 'Stop';
  function tick(now) {
    if (!hzRunning) return;
    hzFrames++;
    const dt = now - hzStart;
    if (dt >= 500) {
      out.textContent = Math.round(hzFrames * 1000 / dt) + ' Hz';
      hzFrames = 0;
      hzStart = now;
    }
    hzRaf = requestAnimationFrame(tick);
  }
  hzRaf = requestAnimationFrame(tick);
}

function playTone(pan) {
  const Ctx = window.AudioContext || window.webkitAudioContext;
  if (!Ctx) return;
  const ctx = new Ctx();
  const osc = ctx.createOscillator();
  const gain = ctx.createGain();
  osc.type = 'sine';
  osc.frequency.value = 440;
  gain.gain.value = 0.2;
  if (ctx.createStereoPanner) {
    const panner = ctx.createStereoPanner();
    panner.pan.value = pan;
    osc.connect(gain).connect(panner).connect(ctx.destination);
  } else {
    osc.connect(gain).connect(ctx.destination);
  }
  osc.start();
  osc.stop(ctx.currentTime + 0.65);
  setTimeout(() => ctx.close().catch(() => {}), 800);
}

let micStream = null, micCtx = null, micRaf = 0;
function toggleMicTest() {
  const btn = document.getElementById('micBtn');
  const bar = document.getElementById('micBar');
  if (micStream) {
    cancelAnimationFrame(micRaf);
    micStream.getTracks().forEach(t => t.stop());
    if (micCtx) micCtx.close().catch(() => {});
    micStream = null; micCtx = null;
    bar.style.width = '0%';
    btn.textContent = 'Start Mic';
    return;
  }
  if (!window.isSecureContext) {
    btn.textContent = 'Run on localhost (127.0.0.1)';
    btn.title = 'Browsers block mic access on plain http://<lan-ip>. Open via http://127.0.0.1 or https:// on the laptop being tested.';
    return;
  }
  if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
    btn.textContent = 'Mic API unavailable';
    return;
  }
  navigator.mediaDevices.getUserMedia({ audio: true }).then(stream => {
    micStream = stream;
    const Ctx = window.AudioContext || window.webkitAudioContext;
    micCtx = new Ctx();
    const src = micCtx.createMediaStreamSource(stream);
    const analyser = micCtx.createAnalyser();
    analyser.fftSize = 256;
    src.connect(analyser);
    const buf = new Uint8Array(analyser.frequencyBinCount);
    btn.textContent = 'Stop Mic';
    function loop() {
      if (!micStream) return;
      analyser.getByteFrequencyData(buf);
      let sum = 0;
      for (let i = 0; i < buf.length; i++) sum += buf[i];
      const pct = Math.min(100, Math.round((sum / buf.length) * 1.4));
      bar.style.width = pct + '%';
      micRaf = requestAnimationFrame(loop);
    }
    loop();
  }).catch(() => { btn.textContent = 'Mic blocked/unavailable'; });
}

let camStream = null;
function toggleCamTest() {
  const btn = document.getElementById('camBtn');
  const vid = document.getElementById('camVideo');
  if (camStream) {
    camStream.getTracks().forEach(t => t.stop());
    camStream = null;
    vid.srcObject = null;
    vid.style.display = 'none';
    btn.textContent = 'Start Camera';
    return;
  }
  if (!window.isSecureContext) {
    btn.textContent = 'Run on localhost (127.0.0.1)';
    btn.title = 'Browsers block camera access on plain http://<lan-ip>. Open via http://127.0.0.1 or https:// on the laptop being tested.';
    return;
  }
  if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
    btn.textContent = 'Camera API unavailable';
    return;
  }
  navigator.mediaDevices.getUserMedia({ video: true }).then(stream => {
    camStream = stream;
    vid.srcObject = stream;
    vid.style.display = '';
    btn.textContent = 'Stop Camera';
  }).catch(() => { btn.textContent = 'Camera blocked/unavailable'; });
}

const KB_ROWS = [
  [['Escape','Esc'],['F1','F1'],['F2','F2'],['F3','F3'],['F4','F4'],['F5','F5'],['F6','F6'],['F7','F7'],['F8','F8'],['F9','F9'],['F10','F10'],['F11','F11'],['F12','F12'],['Delete','Del']],
  [['Backquote','`','','~'],['Digit1','1','','!'],['Digit2','2','','@'],['Digit3','3','','#'],['Digit4','4','','$'],['Digit5','5','','%'],['Digit6','6','','^'],['Digit7','7','','&'],['Digit8','8','','*'],['Digit9','9','','('],['Digit0','0','',')'],['Minus','-','','_'],['Equal','=','','+'],['Backspace','Bksp','w18']],
  [['Tab','Tab','w15'],['KeyQ','Q'],['KeyW','W'],['KeyE','E'],['KeyR','R'],['KeyT','T'],['KeyY','Y'],['KeyU','U'],['KeyI','I'],['KeyO','O'],['KeyP','P'],['BracketLeft','[','','{'],['BracketRight',']','','}'],['Backslash','\\\\','w15','|']],
  [['CapsLock','Caps','w18'],['KeyA','A'],['KeyS','S'],['KeyD','D'],['KeyF','F'],['KeyG','G'],['KeyH','H'],['KeyJ','J'],['KeyK','K'],['KeyL','L'],['Semicolon',';','',':'],['Quote',"'",'','"'],['Enter','Enter','w22']],
  [['ShiftLeft','Shift','w22'],['KeyZ','Z'],['KeyX','X'],['KeyC','C'],['KeyV','V'],['KeyB','B'],['KeyN','N'],['KeyM','M'],['Comma',',','','<'],['Period','.','','>'],['Slash','/','','?'],['ShiftRight','Shift','w18'],['ArrowUp','↑']],
  [['ControlLeft','Ctrl','w15'],['MetaLeft','Win'],['AltLeft','Alt'],['Space','Space','w6'],['AltRight','Alt'],['ContextMenu','Menu'],['ControlRight','Ctrl'],['ArrowLeft','←'],['ArrowDown','↓'],['ArrowRight','→']],
];

const KB_NUMPAD = [
  ['NumLock','Num'],['NumpadDivide','/'],['NumpadMultiply','*'],['NumpadSubtract','-'],
  ['Numpad7','7'],['Numpad8','8'],['Numpad9','9'],['NumpadAdd','+','kb-span-r2'],
  ['Numpad4','4'],['Numpad5','5'],['Numpad6','6'],
  ['Numpad1','1'],['Numpad2','2'],['Numpad3','3'],['NumpadEnter','Ent','kb-span-r2'],
  ['Numpad0','0','kb-span-c2'],['NumpadDecimal','.'],
];

let kbLayoutMap = null;
if (navigator.keyboard && navigator.keyboard.getLayoutMap) {
  navigator.keyboard.getLayoutMap().then(m => { kbLayoutMap = m; renderVisualKb(); }).catch(() => {});
}

const keyShiftSeen = new Set();

function applyKeyVisual(el, code) {
  if (!el) return;
  const hasSub = el.dataset.hasSub === '1';
  const baseOk = keySeen.has(code);
  const shiftOk = keyShiftSeen.has(code);
  const subEl = el.querySelector('.sub');
  const mainEl = el.querySelector('.main-lbl');
  if (subEl) subEl.classList.toggle('ok', shiftOk);
  if (mainEl) mainEl.classList.toggle('ok', baseOk);
  el.classList.toggle('tested', hasSub ? (baseOk && shiftOk) : baseOk);
  el.classList.toggle('partial', hasSub && (baseOk !== shiftOk));
}

function renderVisualKb() {
  const host = document.getElementById('kbVisual');
  if (!host) return;
  const mode = (document.getElementById('kbLayoutSel') || {}).value || 'full';
  const mainHtml = KB_ROWS.map(row =>
    `<div class="kb-row">` +
    row.map(([code, label, cls, shifted]) => {
      const mapped = kbLayoutMap && kbLayoutMap.get(code);
      const disp = (mapped && mapped.length === 1 && code.startsWith('Key')) ? mapped.toUpperCase() : (mapped && code !== 'Space' ? mapped : label);
      const sub = shifted ? `<span class="sub">${escapeHtml(shifted)}</span>` : '';
      return `<div class="kb-key ${cls || ''}" data-code="${code}" data-has-sub="${shifted ? '1' : '0'}">${sub}<span class="main-lbl">${escapeHtml(disp)}</span></div>`;
    }).join('') +
    `</div>`
  ).join('');

  if (mode === 'full') {
    const padHtml = KB_NUMPAD.map(([code, label, cls]) =>
      `<div class="kb-key ${cls || ''}" data-code="${code}" data-has-sub="0"><span class="main-lbl">${escapeHtml(label)}</span></div>`
    ).join('');
    host.innerHTML = `<div class="kb-grid-full"><div class="kb-main-block">${mainHtml}</div><div class="kb-numpad">${padHtml}</div></div>`;
  } else {
    host.innerHTML = mainHtml;
  }
  host.querySelectorAll('.kb-key').forEach(el => applyKeyVisual(el, el.dataset.code));
}

function resetVisualKb() {
  keySeen.clear();
  keyShiftSeen.clear();
  keyChatter = 0;
  Object.keys(keyLastTime).forEach(k => delete keyLastTime[k]);
  document.querySelectorAll('.kb-key').forEach(el => {
    el.classList.remove('tested', 'partial', 'chatter', 'down');
    el.querySelectorAll('.ok').forEach(x => x.classList.remove('ok'));
  });
  const kb = document.getElementById('keyTestBox');
  const kOut = document.getElementById('keyTestOut');
  const kMeta = document.getElementById('kbMeta');
  if (kb) kb.value = '';
  if (kOut) { kOut.style.color = 'var(--muted)'; kOut.textContent = 'Tested: 0 unique keys'; }
  if (kMeta) kMeta.textContent = 'Key metadata: press any key …';
}

const keySeen = new Set();
const keyLastTime = {};
let keyChatter = 0;
(function initInputTests() {
  renderVisualKb();
  const kb = document.getElementById('keyTestBox');
  const kbVis = document.getElementById('kbVisual');
  const kOut = document.getElementById('keyTestOut');
  const kMeta = document.getElementById('kbMeta');
  const locNames = ['Standard', 'Left', 'Right', 'Numpad'];

  function handleKeyDown(e) {
    if (pixelOverlay) return;
    e.preventDefault();
    const now = performance.now();
    const last = keyLastTime[e.code] || 0;
    const dt = last ? Math.round(now - last) : null;
    const chatter = !e.repeat && dt !== null && dt < 35;
    if (chatter) keyChatter++;
    keyLastTime[e.code] = now;
    const keyEl = document.querySelector(`.kb-key[data-code="${e.code}"]`);
    if (keyEl && keyEl.dataset.hasSub === '1') {
      if (e.shiftKey) keyShiftSeen.add(e.code);
      else keySeen.add(e.code);
    } else {
      keySeen.add(e.code);
    }
    if (keyEl) {
      keyEl.classList.add('down');
      if (chatter) keyEl.classList.add('chatter');
      applyKeyVisual(keyEl, e.code);
    }
    const mods = [];
    if (e.shiftKey) mods.push('Shift');
    if (e.ctrlKey) mods.push('Ctrl');
    if (e.altKey) mods.push('Alt');
    if (e.metaKey) mods.push('Meta');
    if (kb) kb.value = `Last: ${e.key} (${e.code})`;
    if (kMeta) {
      kMeta.textContent = `key="${e.key}" | code="${e.code}" | loc=${locNames[e.location] || e.location}` +
        (mods.length ? ` | mods=[${mods.join('+')}]` : '') +
        (dt !== null ? ` | dt=${dt}ms` : '') +
        (e.repeat ? ' | repeat' : '') +
        (kbLayoutMap ? ' | layoutMap=active' : '');
    }
    if (kOut) {
      const totalKeys = document.querySelectorAll('.kb-key').length;
      kOut.style.color = keyChatter ? 'var(--warn)' : 'var(--ok)';
      kOut.textContent = `Unique keys: ${keySeen.size} / ${totalKeys}` + (keyChatter ? ` · ${keyChatter} fast double-fire (<35ms)` : '');
    }
  }
  function handleKeyUp(e) {
    const keyEl = document.querySelector(`.kb-key[data-code="${e.code}"]`);
    if (keyEl) keyEl.classList.remove('down');
  }
  [kb, kbVis].forEach(el => {
    if (!el) return;
    el.addEventListener('keydown', handleKeyDown);
    el.addEventListener('keyup', handleKeyUp);
  });
  const pad = document.getElementById('mousePad');
  const mOut = document.getElementById('mouseOut');
  if (pad) {
    pad.addEventListener('contextmenu', e => e.preventDefault());
    pad.addEventListener('mousedown', e => {
      const btnName = e.button === 0 ? 'Left' : e.button === 1 ? 'Middle' : 'Right';
      mOut.style.color = 'var(--ok)';
      mOut.textContent = `Click: ${btnName} at (${Math.round(e.offsetX)}, ${Math.round(e.offsetY)})`;
    });
    pad.addEventListener('wheel', e => {
      e.preventDefault();
      mOut.style.color = 'var(--accent)';
      mOut.textContent = `Scroll: ${e.deltaY > 0 ? 'Down' : 'Up'} (delta ${Math.round(e.deltaY)})`;
    }, { passive: false });
  }
})();
</script>
</body>
</html>
'''
HTML_BYTES = HTML.encode("utf-8")
SHARES = {}  # label -> resolved pathlib.Path


def resource_path(name: str) -> pathlib.Path:
    base = pathlib.Path(getattr(sys, "_MEIPASS", pathlib.Path(__file__).resolve().parent))
    return base / name


def detect_drives():
    drives = []
    for letter in string.ascii_uppercase:
        root = pathlib.Path(f"{letter}:\\")
        if not root.exists():
            continue
        try:
            usage = shutil.disk_usage(str(root))
            free_gb = round(usage.free / (1024 ** 3), 1)
        except OSError:
            free_gb = 0
        default_base = "C:\\Program Files" if letter == "C" else f"{letter}:\\Programs"
        drives.append({"letter": letter, "label": f"{letter}:", "default_base": default_base, "free_gb": free_gb})
    return drives


def discover_winget_apps():
    winget = shutil.which("winget")
    if not winget:
        return None, "winget is not installed on this machine."
    try:
        proc = subprocess.run(
            [winget, "list", "--source", "winget", "--accept-source-agreements"],
            capture_output=True, text=True, timeout=60, encoding="utf-8", errors="replace"
        )
    except Exception as e:
        return None, str(e)

    apps = []
    seen = set()
    lines = (proc.stdout or "").splitlines()
    started = False
    for line in lines:
        if line.strip().startswith("---"):
            started = True
            continue
        if not started or not line.strip():
            continue
        parts = re.split(r"\s{2,}", line.strip())
        if len(parts) < 2:
            continue
        name = parts[0].strip()
        pkg_id = parts[1].strip()
        version = parts[2].strip() if len(parts) >= 3 else ""
        if "." not in pkg_id or pkg_id.lower() in seen:
            continue
        if " " in pkg_id:
            continue
        seen.add(pkg_id.lower())
        apps.append({"name": name, "id": pkg_id, "version": version})
    return apps, None


def get_presets():
    cfg_path = resource_path("presets.json")
    out = []
    seen_paths = set()
    if cfg_path.exists():
        try:
            cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
        except Exception:
            cfg = {}
        for item in cfg.get("presets", []):
            raw = os.path.expandvars(item.get("path", ""))
            if not raw:
                continue
            p = pathlib.Path(raw)
            if p.exists():
                rp = str(p.resolve())
                if rp.lower() not in seen_paths:
                    seen_paths.add(rp.lower())
                    out.append({
                        "group": item.get("group", "Presets"),
                        "label": item.get("label", p.name),
                        "path": rp,
                        "sensitive": bool(item.get("sensitive", False)),
                    })
        for root_tpl in cfg.get("auto_scan_save_roots", []):
            rp_root = pathlib.Path(os.path.expandvars(root_tpl))
            if not rp_root.exists() or not rp_root.is_dir():
                continue
            try:
                for sub in sorted(rp_root.iterdir(), key=lambda x: x.name.lower()):
                    if not sub.is_dir():
                        continue
                    sp = str(sub.resolve())
                    if sp.lower() in seen_paths:
                        continue
                    seen_paths.add(sp.lower())
                    out.append({
                        "group": "Game Saves (Auto-found)",
                        "label": sub.name,
                        "path": sp,
                        "sensitive": False,
                    })
            except OSError:
                continue
    return out


def run_local_scan(label: str, target: pathlib.Path):
    out = []
    defender = pathlib.Path("C:/Program Files/Windows Defender/MpCmdRun.exe")
    clam = shutil.which("clamscan") or (
        "C:/Program Files/ClamAV/clamscan.exe"
        if pathlib.Path("C:/Program Files/ClamAV/clamscan.exe").exists()
        else None
    )

    if defender.exists():
        try:
            proc = subprocess.run(
                [str(defender), "-Scan", "-ScanType", "3", "-File", str(target), "-DisableRemediation"],
                capture_output=True, text=True, timeout=300
            )
            txt = ((proc.stdout or "") + " " + (proc.stderr or "")).strip()
            snippet = " | ".join(line.strip() for line in txt.splitlines() if line.strip())[-240:]
            status = "CLEAN" if proc.returncode == 0 else ("THREAT" if proc.returncode == 2 else f"CHECK({proc.returncode})")
            out.append({"label": label, "path": str(target), "scanner": "Windows Defender", "status": status, "detail": snippet})
        except Exception as e:
            out.append({"label": label, "path": str(target), "scanner": "Windows Defender", "status": "ERROR", "detail": str(e)})

    if clam:
        try:
            clam_cmd = [clam, "-r", "--infected", "--no-summary"]
            user_db = pathlib.Path(os.environ.get("LOCALAPPDATA", "")) / "ClamAV" / "database"
            if user_db.exists():
                clam_cmd.append(f"--database={user_db}")
            clam_cmd.append(str(target))
            proc = subprocess.run(clam_cmd, capture_output=True, text=True, timeout=300)
            txt = ((proc.stdout or "") + " " + (proc.stderr or "")).strip()
            snippet = " | ".join(line.strip() for line in txt.splitlines() if line.strip())[-240:]
            status = "CLEAN" if proc.returncode == 0 else ("THREAT" if proc.returncode == 1 else f"CHECK({proc.returncode})")
            out.append({"label": label, "path": str(target), "scanner": "ClamAV", "status": status, "detail": snippet})
        except Exception as e:
            out.append({"label": label, "path": str(target), "scanner": "ClamAV", "status": "ERROR", "detail": str(e)})

    if not out:
        out.append({"label": label, "path": str(target), "scanner": "None found", "status": "SKIPPED", "detail": "Neither Windows Defender MpCmdRun.exe nor ClamAV clamscan was found."})
    return out


def resolve_share_target(label: str, rel: str):
    root = SHARES.get(label)
    if root is None:
        return None
    if root.is_file():
        return root if not rel else None
    candidate = (root / rel).resolve()
    try:
        candidate.relative_to(root)
    except ValueError:
        return None
    if not candidate.exists():
        return None
    return candidate


COPILOT_EXCLUDES = {"node_modules", ".venv", "venv", "__pycache__", ".idea", "Library", "Temp", "Obj", "Builds", "Logs"}
COPILOT_JOBS = {}
COPILOT_JOB_LOCK = threading.Lock()
COPILOT_RISK_EXTS = {".exe", ".msi", ".dll", ".scr", ".vbs", ".ps1", ".bat", ".cmd"}
COPILOT_RISK_WORDS = ("crack", "keygen", "patch", "activator", "kms", "keylog", "license", "loader", "cheat", "trainer")
KNOWN_CACHE_VARS = (
    "HF_HOME", "CIVITAI_HOME", "KAGGLEHUB_CACHE", "MODELSCOPE_CACHE", "OLLAMA_MODELS",
    "PIP_CACHE_DIR", "UV_CACHE_DIR", "TORCH_HOME", "TRITON_CACHE_DIR", "NPM_CONFIG_CACHE",
    "GRADLE_USER_HOME", "PLAYWRIGHT_BROWSERS_PATH", "GOCACHE", "XDG_CACHE_HOME",
    "UPM_CACHE_ROOT", "NUGET_PACKAGES", "CARGO_HOME", "RUSTUP_HOME", "MAVEN_OPTS",
)
COPILOT_SYSTEM_PROMPT = (
    "You are RigShift Migration Copilot, a privacy-first local Windows migration assistant. "
    "You only see metadata (names, counts, sizes) unless the user shares more. "
    "When you want to inspect folders, check hidden/locked ACLs, scan Git repos, run Windows Defender, "
    "or copy files over SSH, reply briefly AND include a single JSON code block like:\n"
    "```json\n"
    "{\"tool\": \"list_dir\", \"args\": {\"path\": \"D:\\\\Projects\"}, \"reason\": \"Inspect folder layout\"}\n"
    "```\n"
    "Available tools (all require user approval in the UI): "
    "list_dir(path), find_hidden_acls(path), scan_defender(path), detect_git_repos(path), "
    "test_ssh(remote), copy_batch_ssh(src, dst, remote, scan_defender=true). "
    "Never ask for raw shell execution."
)


def _rigshift_key_path() -> pathlib.Path:
    return pathlib.Path.home() / ".ssh" / "rigshift_temp"


def _load_local_config() -> dict:
    for cand in (pathlib.Path(__file__).resolve().parent / "rigshift.local.json", pathlib.Path("rigshift.local.json")):
        if cand.exists():
            try:
                return json.loads(cand.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                return {}
    return {}


def _ssh_status_payload():
    kp = _rigshift_key_path()
    pub_p = kp.with_suffix(".pub")
    exists = kp.exists() and pub_p.exists()
    pub_key = pub_p.read_text(encoding="utf-8").strip() if exists else ""
    auth_cmd = (
        f"Add-WindowsCapability -Online -Name OpenSSH.Server~~~~0.0.1.0; "
        f"Start-Service sshd; Set-Service -Name sshd -StartupType Automatic; "
        f"New-NetFirewallRule -Name OpenSSH-Server-In-TCP -Enabled True -Direction Inbound -Protocol TCP -Action Allow -LocalPort 22 -Profile Any -ErrorAction SilentlyContinue; "
        f"Add-Content -Path C:\\ProgramData\\ssh\\administrators_authorized_keys -Value '{pub_key}'; "
        f"icacls C:\\ProgramData\\ssh\\administrators_authorized_keys /inheritance:r /grant Administrators:F /grant SYSTEM:F"
    ) if exists else ""
    teardown_cmd = (
        "Remove-Item C:\\ProgramData\\ssh\\administrators_authorized_keys -Force -ErrorAction SilentlyContinue; "
        "Stop-Service sshd; Set-Service -Name sshd -StartupType Disabled; "
        "Set-NetFirewallRule -Name OpenSSH-Server-In-TCP -Enabled False"
    )
    return {
        "key_exists": exists,
        "key_path": str(kp),
        "pub_key": pub_key,
        "auth_cmd": auth_cmd,
        "teardown_cmd": teardown_cmd,
    }


def _fmt_size(n: int) -> str:
    val = float(n)
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if val < 1024 or unit == "TB":
            return f"{int(val)} B" if unit == "B" else f"{val:.2f} {unit}"
        val /= 1024.0
    return f"{val:.2f} TB"


def _copilot_list_dir(path_str: str):
    p = pathlib.Path(os.path.expandvars(path_str.strip().strip('"'))).expanduser()
    if not p.exists():
        return {"error": f"Path not found: {p}"}, 404
    if p.is_file():
        return {"output": f"[FILE] {p} ({_fmt_size(p.stat().st_size)})"}, 200
    lines = [f"=== {p} ==="]
    try:
        entries = sorted(p.iterdir(), key=lambda x: (not x.is_dir(), x.name.lower()))
    except OSError as e:
        return {"error": str(e)}, 403
    for e in entries[:150]:
        if e.is_dir():
            cnt = 0
            sz = 0
            for r, ds, fs in os.walk(e):
                ds[:] = [d for d in ds if d not in COPILOT_EXCLUDES]
                for fn in fs:
                    try:
                        sz += os.path.getsize(os.path.join(r, fn))
                        cnt += 1
                    except OSError:
                        pass
            lines.append(f"  [DIR]  {e.name} | {cnt} files | {_fmt_size(sz)}")
        else:
            try:
                sz = e.stat().st_size
            except OSError:
                sz = 0
            lines.append(f"  [FILE] {e.name} | {_fmt_size(sz)}")
    if len(entries) > 150:
        lines.append(f"  ... +{len(entries) - 150} more items")
    return {"output": "\n".join(lines)}, 200


def _copilot_find_hidden_acls(path_str: str):
    import stat
    p = pathlib.Path(os.path.expandvars(path_str.strip().strip('"'))).expanduser()
    if not p.exists():
        return {"error": f"Path not found: {p}"}, 404
    lines = [f"=== Hidden / Lock Check: {p} ==="]
    found_hidden = []
    try:
        for e in sorted(p.iterdir(), key=lambda x: x.name.lower()):
            try:
                attrs = getattr(e.stat(), "st_file_attributes", 0)
                if attrs & getattr(stat, "FILE_ATTRIBUTE_HIDDEN", 2):
                    found_hidden.append(e.name)
            except OSError:
                lines.append(f"  [LOCKED] {e.name}")
    except OSError as e:
        return {"error": str(e)}, 403
    if found_hidden:
        lines.append("Hidden items: " + ", ".join(found_hidden))
    else:
        lines.append("No hidden items at top level.")
    if os.name == "nt":
        r = subprocess.run(["icacls", str(p)], capture_output=True, text=True, timeout=15)
        if r.returncode == 0 and "(N)" in r.stdout:
            lines.append("Deny ACE detected on target:\n" + r.stdout.strip())
    return {"output": "\n".join(lines)}, 200


def _copilot_detect_git_repos(path_str: str):
    p = pathlib.Path(os.path.expandvars(path_str.strip().strip('"'))).expanduser()
    if not p.is_dir():
        return {"error": f"Directory not found: {p}"}, 404
    remotes = []
    local_only = []
    lines = [f"=== Git Repos in {p} ==="]
    for e in sorted(p.iterdir(), key=lambda x: x.name.lower()):
        if not e.is_dir():
            continue
        if (e / ".git").exists():
            u = subprocess.run(["git", "-C", str(e), "remote", "get-url", "origin"], capture_output=True, text=True)
            b = subprocess.run(["git", "-C", str(e), "branch", "--show-current"], capture_output=True, text=True)
            url = u.stdout.strip()
            br = b.stdout.strip()
            if url:
                remotes.append((e.name, url, br))
                lines.append(f"  [REMOTE] {e.name} ({br or 'default'}) <- {url}")
            else:
                local_only.append(e.name)
                lines.append(f"  [NO-REMOTE] {e.name}")
        else:
            local_only.append(e.name)
            lines.append(f"  [NO-GIT] {e.name}")
    ps_lines = [
        "$ErrorActionPreference = 'Continue'",
        "$TargetRoot = Read-Host 'Target folder for cloned repos (e.g. D:\\Projects\\git-programs)'",
        "New-Item -ItemType Directory -Force -Path $TargetRoot | Out-Null",
        "$repos = @(",
    ]
    for name, url, br in remotes:
        ps_lines.append(f"  @{{ Name = '{name.replace(chr(39), chr(39)*2)}'; Url = '{url}'; Branch = '{br}' }},")
    ps_lines.extend([
        ")",
        "foreach ($r in $repos) {",
        "  $dest = Join-Path $TargetRoot $r.Name",
        "  if (Test-Path -LiteralPath (Join-Path $dest '.git')) { Write-Output \"[SKIP] $($r.Name)\"; continue }",
        "  if ($r.Branch) { git clone -b $r.Branch $r.Url $dest } else { git clone $r.Url $dest }",
        "}",
    ])
    lines.append(f"\nSummary: {len(remotes)} GitHub-backed | {len(local_only)} local-only")
    return {"output": "\n".join(lines), "clone_script": "\n".join(ps_lines)}, 200


def _copilot_scan_defender(path_str: str):
    p = pathlib.Path(os.path.expandvars(path_str.strip().strip('"'))).expanduser()
    if not p.exists():
        return {"error": f"Path not found: {p}"}, 404
    results = run_local_scan(p.name or str(p), p)
    lines = [f"[{r.get('status','?')}] {r.get('scanner','')} — {r.get('detail','')}" for r in results]
    clean = all(r.get("status") == "clean" for r in results if r.get("scanner") == "Windows Defender")
    return {"output": "\n".join(lines) or "No scanner output.", "clean": clean}, 200


def _copilot_test_ssh(remote: str):
    kp = _rigshift_key_path()
    if not kp.exists():
        return {"error": "Temp SSH key not found. Click 'Generate Temp Key' first."}, 400
    if "@" not in remote or any(c in remote for c in " ;&|`$()"):
        return {"error": "Invalid SSH target format. Expected user@host."}, 400
    r = subprocess.run(
        ["ssh", "-i", str(kp), "-o", "BatchMode=yes", "-o", "ConnectTimeout=5", remote, "echo SSH_OK"],
        capture_output=True, text=True, timeout=15
    )
    if r.returncode != 0:
        return {"output": f"[FAIL] Exit {r.returncode}\n{(r.stderr or r.stdout).strip()}"}, 200
    return {"output": f"[OK] Connected to {remote}\n{r.stdout.strip()}"}, 200


def _copilot_copy_batch_ssh(args: dict):
    import tempfile, zipfile
    src_s = str(args.get("src", "")).strip().strip('"')
    dst_s = str(args.get("dst", "")).strip().strip('"')
    remote = str(args.get("remote", "")).strip()
    do_scan = bool(args.get("scan_defender", True))
    if not src_s or not dst_s or not remote:
        return {"error": "src, dst, and remote are required."}, 400
    if "@" not in remote or any(c in remote for c in " ;&|`$()"):
        return {"error": "Invalid SSH target format. Expected user@host."}, 400
    src = pathlib.Path(os.path.expandvars(src_s)).expanduser().resolve()
    if not src.exists():
        return {"error": f"Source not found: {src}"}, 404
    kp = _rigshift_key_path()
    if not kp.exists():
        return {"error": "Temp SSH key not found. Generate and authorize it first."}, 400

    logs = []
    if do_scan:
        scan_res, _ = _copilot_scan_defender(str(src))
        logs.append(scan_res.get("output", ""))
        if not scan_res.get("clean", True):
            return {"output": "\n".join(logs) + "\n[ABORTED] Defender flagged an issue or scan did not pass."}, 200

    tmp_zip = pathlib.Path(tempfile.gettempdir()) / f"rigshift_xfer_{os.getpid()}.zip"
    file_count = 0
    try:
        with zipfile.ZipFile(tmp_zip, "w", zipfile.ZIP_STORED, allowZip64=True) as zf:
            if src.is_file():
                zf.write(src, src.name)
                file_count = 1
            else:
                for r, ds, fs in os.walk(src):
                    ds[:] = [d for d in ds if d not in COPILOT_EXCLUDES]
                    for fn in fs:
                        fp = os.path.join(r, fn)
                        rel = os.path.relpath(fp, src).replace("\\", "/")
                        zf.write(fp, rel)
                        file_count += 1
        sz_str = _fmt_size(tmp_zip.stat().st_size)
        logs.append(f"Packed {file_count} files ({sz_str})")
        remote_zip = f"rigshift_xfer_{os.getpid()}.zip"
        scp = subprocess.run(
            ["scp", "-i", str(kp), "-o", "BatchMode=yes", "-o", "ConnectTimeout=10",
             "-o", "ServerAliveInterval=5", "-o", "ServerAliveCountMax=3",
             str(tmp_zip), f"{remote}:{remote_zip}"],
            capture_output=True, text=True, timeout=1800
        )
        if scp.returncode != 0:
            return {"output": "\n".join(logs) + f"\n[SCP FAIL] {scp.stderr.strip()}"}, 200
        py_extract = (
            "import zipfile, os\n"
            f"p = os.path.abspath({remote_zip!r})\n"
            f"dst = {dst_s!r}\n"
            "os.makedirs(dst, exist_ok=True)\n"
            "with zipfile.ZipFile(p, 'r') as zf:\n"
            "    zf.extractall(dst)\n"
            "    print('EXTRACTED:', len(zf.namelist()))\n"
            "os.remove(p)\n"
        )
        ex = subprocess.run(
            ["ssh", "-i", str(kp), "-o", "BatchMode=yes", remote, "python -"],
            input=py_extract, capture_output=True, text=True, timeout=600
        )
        if ex.returncode != 0:
            return {"output": "\n".join(logs) + f"\n[EXTRACT FAIL] {ex.stderr.strip()}"}, 200
        logs.append(f"[OK] {ex.stdout.strip()} -> {remote}:{dst_s}")
        return {"output": "\n".join(logs)}, 200
    finally:
        if tmp_zip.exists():
            try:
                tmp_zip.unlink()
            except OSError:
                pass


def _copilot_list_models(provider: str, endpoint: str):
    import urllib.request
    base = endpoint.rstrip("/")
    url = f"{base}/api/tags" if provider == "ollama" else f"{base}/v1/models"
    req = urllib.request.Request(url, headers={"Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=8) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    if provider == "ollama":
        models = [m.get("name", "") for m in data.get("models", []) if m.get("name")]
    else:
        models = [m.get("id", "") for m in data.get("data", []) if m.get("id")]
    return models


def _copilot_chat(provider: str, endpoint: str, model: str, messages: list):
    import re, urllib.request
    base = endpoint.rstrip("/")
    full_msgs = [{"role": "system", "content": COPILOT_SYSTEM_PROMPT}] + [
        {"role": m.get("role", "user"), "content": str(m.get("content", ""))}
        for m in messages[-20:]
    ]
    if provider == "ollama":
        url = f"{base}/api/chat"
        payload = {"model": model, "messages": full_msgs, "stream": False}
    else:
        url = f"{base}/v1/chat/completions"
        payload = {"model": model, "messages": full_msgs, "stream": False}
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    if provider == "ollama":
        reply = data.get("message", {}).get("content", "")
    else:
        reply = (data.get("choices") or [{}])[0].get("message", {}).get("content", "")
    proposed = None
    m = re.search(r"```json\s*(\{.*?\})\s*```", reply, re.S)
    if m:
        try:
            obj = json.loads(m.group(1))
            if isinstance(obj, dict) and obj.get("tool") in {
                "list_dir", "find_hidden_acls", "scan_defender", "detect_git_repos", "test_ssh", "copy_batch_ssh"
            }:
                proposed = obj
        except ValueError:
            pass
    return {"reply": reply, "proposed_tool": proposed}


def _copilot_detect_traps():
    home = pathlib.Path.home()
    lines = ["=== Desktop / Media / OneDrive Trap Check ==="]
    onedrive = pathlib.Path(os.environ.get("OneDrive", "") or str(home / "OneDrive"))
    for label, p in [
        ("Local Desktop", home / "Desktop"),
        ("OneDrive Desktop", onedrive / "Desktop"),
        ("Local Pictures", home / "Pictures"),
        ("OneDrive Pictures", onedrive / "Pictures"),
        ("Local Documents", home / "Documents"),
        ("OneDrive Documents", onedrive / "Documents"),
    ]:
        if not p.exists():
            lines.append(f"  [MISSING] {label}: {p}")
            continue
        cnt = 0
        try:
            items = [x for x in p.iterdir() if x.name.lower() != "desktop.ini"]
            cnt = len(items)
        except OSError:
            lines.append(f"  [LOCKED]  {label}: {p}")
            continue
        tag = "[OK]" if cnt else "[EMPTY]"
        lines.append(f"  {tag:9s} {label}: {p} ({cnt} top-level item(s))")
    return {"output": "\n".join(lines)}, 200


def _copilot_risk_audit(path_str: str):
    p = pathlib.Path(os.path.expandvars(path_str.strip().strip('"'))).expanduser()
    if not p.exists():
        return {"error": f"Path not found: {p}"}, 404
    flags = []
    scanned = 0
    for r, ds, fs in os.walk(p):
        ds[:] = [d for d in ds if d not in COPILOT_EXCLUDES]
        low_r = r.lower()
        for w in COPILOT_RISK_WORDS:
            if w in os.path.basename(r).lower():
                flags.append(f"[DIR-NAME:{w}] {r}")
                break
        for fn in fs:
            scanned += 1
            low = fn.lower()
            ext = os.path.splitext(low)[1]
            full = os.path.join(r, fn)
            matched_word = next((w for w in COPILOT_RISK_WORDS if w in low), None)
            if matched_word:
                flags.append(f"[WORD:{matched_word}] {full}")
            elif ext in COPILOT_RISK_EXTS:
                flags.append(f"[BIN:{ext}] {full}")
            if len(flags) >= 120:
                break
        if len(flags) >= 120:
            break
    lines = [f"=== Risk Audit: {p} ({scanned} files inspected) ==="]
    if not flags:
        lines.append("  No risky extensions or suspicious keywords detected.")
    else:
        lines.extend("  " + f for f in flags)
        if len(flags) == 120:
            lines.append("  ... truncated at 120 flags")
    return {"output": "\n".join(lines), "flag_count": len(flags)}, 200


def _copilot_build_plan(path_str: str, dest_base: str):
    p = pathlib.Path(os.path.expandvars(path_str.strip().strip('"'))).expanduser()
    if not p.is_dir():
        return {"error": f"Directory not found: {p}"}, 404
    base_dst = dest_base.strip().rstrip("\\/") or "D:\\Migrated"
    rows = []
    try:
        entries = sorted(p.iterdir(), key=lambda x: (not x.is_dir(), x.name.lower()))
    except OSError as e:
        return {"error": str(e)}, 403
    for e in entries[:100]:
        if e.name.lower() in ("desktop.ini", "$recycle.bin", "system volume information"):
            continue
        is_dir = e.is_dir()
        cnt = 0
        sz = 0
        risks = set()
        if is_dir:
            for r, ds, fs in os.walk(e):
                ds[:] = [d for d in ds if d not in COPILOT_EXCLUDES]
                for fn in fs:
                    low = fn.lower()
                    if any(w in low for w in COPILOT_RISK_WORDS):
                        risks.add("keyword")
                    if os.path.splitext(low)[1] in (".exe", ".msi"):
                        risks.add("exe/msi")
                    try:
                        sz += os.path.getsize(os.path.join(r, fn))
                        cnt += 1
                    except OSError:
                        risks.add("locked")
        else:
            cnt = 1
            try:
                sz = e.stat().st_size
            except OSError:
                risks.add("locked")
            low = e.name.lower()
            if any(w in low for w in COPILOT_RISK_WORDS):
                risks.add("keyword")
            if os.path.splitext(low)[1] in (".exe", ".msi"):
                risks.add("exe/msi")
        rows.append({
            "use": not bool(risks & {"keyword", "exe/msi"}),
            "name": e.name,
            "src": str(e),
            "dst": f"{base_dst}\\{e.name}",
            "is_dir": is_dir,
            "files": cnt,
            "size": _fmt_size(sz),
            "flags": sorted(risks),
        })
    return {"rows": rows, "source_root": str(p)}, 200


def _copilot_export_env_script():
    lines = [
        "# Generated by RigShift v1.2.0 — User Cache & Env Restore Script",
        "$ErrorActionPreference = 'Continue'",
    ]
    found = 0
    if os.name == "nt":
        try:
            import winreg
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Environment") as k:
                for var in KNOWN_CACHE_VARS:
                    try:
                        val, _ = winreg.QueryValueEx(k, var)
                        if val:
                            found += 1
                            lines.append(f"New-Item -ItemType Directory -Force -Path '{val}' | Out-Null")
                            lines.append(f"[Environment]::SetEnvironmentVariable('{var}', '{val}', 'User')")
                            lines.append(f"Write-Output 'Set {var} = {val}'")
                    except FileNotFoundError:
                        pass
        except OSError:
            pass
    else:
        for var in KNOWN_CACHE_VARS:
            val = os.environ.get(var)
            if val:
                found += 1
                lines.append(f"[Environment]::SetEnvironmentVariable('{var}', '{val}', 'User')")
    if found == 0:
        lines.append("Write-Output 'No known cache environment variables were found on the source machine.'")
    else:
        lines.append(f"Write-Output 'Restored {found} environment variable(s). Restart terminals to apply.'")
    return "\n".join(lines), found


def _copilot_start_copy_job(args: dict):
    import tempfile, time, zipfile
    job_id = f"job_{int(time.time() * 1000)}"
    job = {
        "id": job_id,
        "status": "starting",
        "stage": "Queued",
        "percent": 0,
        "speed_mbps": 0.0,
        "log": [],
        "cancel": False,
        "done": False,
        "error": "",
    }
    with COPILOT_JOB_LOCK:
        COPILOT_JOBS[job_id] = job

    def worker():
        src_s = str(args.get("src", "")).strip().strip('"')
        dst_s = str(args.get("dst", "")).strip().strip('"')
        remote = str(args.get("remote", "")).strip()
        do_scan = bool(args.get("scan_defender", True))
        skip_existing = bool(args.get("skip_existing", True))
        kp = _rigshift_key_path()
        tmp_zip = pathlib.Path(tempfile.gettempdir()) / f"rigshift_{job_id}.zip"
        try:
            if not src_s or not dst_s or not remote:
                raise ValueError("src, dst, and remote are required.")
            if "@" not in remote or any(c in remote for c in " ;&|`$()"):
                raise ValueError("Invalid SSH target format (expected user@host).")
            if not kp.exists():
                raise ValueError("Temp SSH key not found. Generate and authorize it first.")
            src = pathlib.Path(os.path.expandvars(src_s)).expanduser().resolve()
            if not src.exists():
                raise ValueError(f"Source not found: {src}")

            if do_scan:
                job["status"] = "scanning"; job["stage"] = "Running Windows Defender scan..."; job["percent"] = 10
                scan_res, _ = _copilot_scan_defender(str(src))
                job["log"].append(scan_res.get("output", ""))
                if not scan_res.get("clean", True):
                    job["status"] = "error"; job["error"] = "Defender flagged an issue or scan did not pass."; job["done"] = True
                    return
            if job["cancel"]:
                job["status"] = "cancelled"; job["stage"] = "Cancelled"; job["done"] = True
                return

            job["status"] = "packing"; job["stage"] = "Packing files (skipping venv/node_modules/build caches)..."; job["percent"] = 25
            file_count = 0
            with zipfile.ZipFile(tmp_zip, "w", zipfile.ZIP_STORED, allowZip64=True) as zf:
                if src.is_file():
                    zf.write(src, src.name)
                    file_count = 1
                else:
                    for r, ds, fs in os.walk(src):
                        if job["cancel"]:
                            job["status"] = "cancelled"; job["stage"] = "Cancelled"; job["done"] = True
                            return
                        ds[:] = [d for d in ds if d not in COPILOT_EXCLUDES]
                        for fn in fs:
                            fp = os.path.join(r, fn)
                            rel = os.path.relpath(fp, src).replace("\\", "/")
                            zf.write(fp, rel)
                            file_count += 1
            total_bytes = tmp_zip.stat().st_size
            job["log"].append(f"Packed {file_count} files ({_fmt_size(total_bytes)})")

            job["status"] = "transferring"; job["stage"] = f"Transferring {_fmt_size(total_bytes)} over SSH..."; job["percent"] = 55
            remote_zip = f"rigshift_{job_id}.zip"
            t0 = time.time()
            proc = subprocess.Popen(
                ["scp", "-i", str(kp), "-o", "BatchMode=yes", "-o", "ConnectTimeout=10",
                 "-o", "ServerAliveInterval=5", "-o", "ServerAliveCountMax=3",
                 str(tmp_zip), f"{remote}:{remote_zip}"],
                stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True
            )
            while proc.poll() is None:
                if job["cancel"]:
                    proc.terminate()
                    job["status"] = "cancelled"; job["stage"] = "Cancelled during transfer"; job["done"] = True
                    return
                time.sleep(0.5)
            elapsed = max(0.1, time.time() - t0)
            mbps = (total_bytes / (1024 * 1024)) / elapsed
            job["speed_mbps"] = round(mbps, 2)
            if proc.returncode != 0:
                raise RuntimeError(f"SCP failed: {proc.stderr.read().strip()}")
            job["log"].append(f"Transferred in {elapsed:.1f}s ({mbps:.1f} MB/s)")

            job["status"] = "extracting"; job["stage"] = "Extracting and verifying on remote PC..."; job["percent"] = 85
            py_extract = (
                "import zipfile, os, shutil\n"
                f"p = os.path.abspath({remote_zip!r})\n"
                f"dst = {dst_s!r}\n"
                f"skip_ex = {bool(skip_existing)!r}\n"
                "os.makedirs(dst, exist_ok=True)\n"
                "added = 0; skipped = 0\n"
                "with zipfile.ZipFile(p, 'r') as zf:\n"
                "    for info in zf.infolist():\n"
                "        if info.is_dir(): continue\n"
                "        target = os.path.join(dst, info.filename.replace('/', os.sep))\n"
                "        if skip_ex and os.path.exists(target):\n"
                "            skipped += 1; continue\n"
                "        os.makedirs(os.path.dirname(target), exist_ok=True)\n"
                "        with zf.open(info) as s, open(target, 'wb') as o:\n"
                "            shutil.copyfileobj(s, o)\n"
                "        added += 1\n"
                "os.remove(p)\n"
                "print(f'ADDED={added} SKIPPED_EXISTING={skipped}')\n"
            )
            ex = subprocess.run(
                ["ssh", "-i", str(kp), "-o", "BatchMode=yes", remote, "python -"],
                input=py_extract, capture_output=True, text=True, timeout=600
            )
            if ex.returncode != 0:
                raise RuntimeError(f"Remote extract failed: {ex.stderr.strip()}")
            job["log"].append(f"[OK] {ex.stdout.strip()} -> {remote}:{dst_s}")
            job["status"] = "done"; job["stage"] = "Completed & verified"; job["percent"] = 100; job["done"] = True
        except Exception as e:
            job["status"] = "error"; job["stage"] = "Failed"; job["error"] = str(e); job["done"] = True
        finally:
            if tmp_zip.exists():
                try:
                    tmp_zip.unlink()
                except OSError:
                    pass

    threading.Thread(target=worker, daemon=True).start()
    return {"job_id": job_id}


def _copilot_ssh_status_payload():
    return _ssh_status_payload()


def _copilot_cleanup_local_key():
    kp = _rigshift_key_path()
    removed = []
    for p in (kp, kp.with_suffix(".pub")):
        if p.exists():
            p.unlink()
            removed.append(str(p))
    return {"removed": removed, "teardown_cmd": _ssh_status_payload()["teardown_cmd"]}


class Handler(BaseHTTPRequestHandler):
    def _send_bytes(self, body: bytes, content_type: str, download_name: str = "", status: int = 200):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        if download_name:
            self.send_header("Content-Disposition", f'attachment; filename="{download_name}"')
        self.end_headers()
        self.wfile.write(body)

    def _send_json(self, obj, status: int = 200):
        self._send_bytes(json.dumps(obj).encode("utf-8"), "application/json; charset=utf-8", status=status)

    def _send_file(self, fp: pathlib.Path):
        size = fp.stat().st_size
        ctype, _ = mimetypes.guess_type(str(fp))
        self.send_response(200)
        self.send_header("Content-Type", ctype or "application/octet-stream")
        self.send_header("Content-Length", str(size))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Disposition", f'attachment; filename="{fp.name}"')
        self.end_headers()
        with fp.open("rb") as f:
            shutil.copyfileobj(f, self.wfile, length=1024 * 1024)

    def _is_host(self) -> bool:
        return self.client_address[0] in ("127.0.0.1", "::1")

    def _read_json(self):
        length = int(self.headers.get("Content-Length", "0") or "0")
        if length <= 0 or length > 65536:
            return None
        try:
            return json.loads(self.rfile.read(length).decode("utf-8"))
        except (ValueError, UnicodeDecodeError):
            return None

    def do_POST(self):
        raw_path = urllib.parse.unquote(self.path.split("?", 1)[0])
        if not self._is_host():
            self._send_json({"error": "Only the hosting machine (127.0.0.1) can perform this action."}, status=403)
            return
        data = self._read_json()
        if data is None:
            self._send_json({"error": "Invalid JSON request"}, status=400)
            return

        if raw_path == "/api/shares/add":
            raw_p = str(data.get("path", "")).strip().strip('"')
            if not raw_p:
                self._send_json({"error": "Path is required"}, status=400)
                return
            p = pathlib.Path(os.path.expandvars(raw_p)).expanduser().resolve()
            if not p.exists():
                self._send_json({"error": f"Path not found: {raw_p}"}, status=404)
                return
            label = str(data.get("label", "")).strip() or p.name or "share"
            label = label.replace("/", "-").replace("\\", "-")
            if label in SHARES and SHARES[label] != p:
                i = 2
                while f"{label}-{i}" in SHARES:
                    i += 1
                label = f"{label}-{i}"
            SHARES[label] = p
            print(f"[share+] {label} -> {p}")
            self._send_json({"label": label, "path": str(p)})
            return

        if raw_path == "/api/scan":
            req_label = str(data.get("label", "")).strip()
            if req_label:
                if req_label not in SHARES:
                    self._send_json({"error": f"Share not found: {req_label}"}, status=404)
                    return
                targets = [(req_label, SHARES[req_label])]
            else:
                targets = list(SHARES.items())
            results = []
            for lbl, tgt in targets:
                results.extend(run_local_scan(lbl, tgt))
            self._send_json({"results": results})
            return

        if raw_path == "/api/shares/remove":
            label = str(data.get("label", "")).strip()
            if label in SHARES:
                removed = SHARES.pop(label)
                print(f"[share-] {label} -> {removed}")
                self._send_json({"removed": label})
            else:
                self._send_json({"error": "Share not found"}, status=404)
            return

        if raw_path == "/api/copilot/ssh-keygen":
            kp = _rigshift_key_path()
            kp.parent.mkdir(parents=True, exist_ok=True)
            if not kp.exists():
                r = subprocess.run(
                    ["ssh-keygen", "-t", "ed25519", "-N", "", "-f", str(kp), "-C", "rigshift-temp"],
                    capture_output=True, text=True, timeout=15
                )
                if r.returncode != 0:
                    self._send_json({"error": r.stderr.strip() or "ssh-keygen failed"}, status=500)
                    return
            self._send_json(_ssh_status_payload())
            return

        if raw_path == "/api/copilot/tool":
            tool = str(data.get("tool", "")).strip()
            args = data.get("args") or {}
            if tool == "list_dir":
                body, st = _copilot_list_dir(str(args.get("path", "")))
            elif tool == "find_hidden_acls":
                body, st = _copilot_find_hidden_acls(str(args.get("path", "")))
            elif tool == "scan_defender":
                body, st = _copilot_scan_defender(str(args.get("path", "")))
            elif tool == "detect_git_repos":
                body, st = _copilot_detect_git_repos(str(args.get("path", "")))
            elif tool == "test_ssh":
                body, st = _copilot_test_ssh(str(args.get("remote", "")))
            elif tool == "detect_traps":
                body, st = _copilot_detect_traps()
            elif tool == "risk_audit":
                body, st = _copilot_risk_audit(str(args.get("path", "")))
            elif tool == "copy_batch_ssh":
                body, st = _copilot_copy_batch_ssh(args)
            else:
                body, st = {"error": f"Unknown tool: {tool}"}, 400
            self._send_json(body, status=st)
            return

        if raw_path == "/api/copilot/plan":
            body, st = _copilot_build_plan(str(data.get("path", "")), str(data.get("dest_base", "D:\\Migrated")))
            self._send_json(body, status=st)
            return

        if raw_path == "/api/copilot/job/start":
            self._send_json(_copilot_start_copy_job(data))
            return

        if raw_path == "/api/copilot/job/cancel":
            jid = str(data.get("job_id", "")).strip()
            with COPILOT_JOB_LOCK:
                job = COPILOT_JOBS.get(jid)
            if not job:
                self._send_json({"error": "Job not found"}, status=404)
                return
            job["cancel"] = True
            self._send_json({"cancelled": jid})
            return

        if raw_path == "/api/copilot/ssh-cleanup":
            self._send_json(_copilot_cleanup_local_key())
            return

        if raw_path == "/api/copilot/chat":
            provider = str(data.get("provider", "ollama")).strip()
            endpoint = str(data.get("endpoint", "http://127.0.0.1:11434")).strip()
            model = str(data.get("model", "")).strip()
            messages = data.get("messages") or []
            if not model:
                self._send_json({"error": "Model is required."}, status=400)
                return
            try:
                self._send_json(_copilot_chat(provider, endpoint, model, messages))
            except Exception as e:
                self._send_json({"error": str(e)}, status=502)
            return

        self._send_json({"error": "Not found"}, status=404)

    def do_GET(self):
        raw_path = urllib.parse.unquote(self.path.split("?", 1)[0])
        if raw_path in ("/", "/index.html", "/rigshift.html"):
            self._send_bytes(HTML_BYTES, "text/html; charset=utf-8")
        elif raw_path == "/download/rigshift.html":
            self._send_bytes(HTML_BYTES, "text/html; charset=utf-8", "rigshift.html")
        elif raw_path == "/download/rigshift.py":
            py_bytes = pathlib.Path(__file__).read_bytes()
            self._send_bytes(py_bytes, "text/x-python; charset=utf-8", "rigshift.py")
        elif raw_path == "/api/drives":
            self._send_json({"drives": detect_drives()})
        elif raw_path == "/api/discover":
            if not self._is_host():
                self._send_json({"error": "Host only"}, status=403)
                return
            apps, err = discover_winget_apps()
            if err:
                self._send_json({"error": err}, status=500)
                return
            self._send_json({"total": len(apps), "apps": apps})
        elif raw_path == "/api/presets":
            if not self._is_host():
                self._send_json({"error": "Host only"}, status=403)
                return
            self._send_json({"presets": get_presets()})
        elif raw_path == "/api/copilot/ssh-status":
            if not self._is_host():
                self._send_json({"error": "Host only"}, status=403)
                return
            self._send_json(_ssh_status_payload())
        elif raw_path == "/api/copilot/local-config":
            if not self._is_host():
                self._send_json({"error": "Host only"}, status=403)
                return
            self._send_json({"loaded": bool(_load_local_config()), "config": _load_local_config()})
        elif raw_path == "/api/copilot/job/status":
            if not self._is_host():
                self._send_json({"error": "Host only"}, status=403)
                return
            qs = urllib.parse.parse_qs(self.path.split("?", 1)[1] if "?" in self.path else "")
            jid = (qs.get("job_id") or [""])[0]
            with COPILOT_JOB_LOCK:
                job = COPILOT_JOBS.get(jid)
            if not job:
                self._send_json({"error": "Job not found"}, status=404)
                return
            self._send_json({k: v for k, v in job.items() if k != "cancel"})
        elif raw_path == "/api/copilot/export-env":
            if not self._is_host():
                self._send_json({"error": "Host only"}, status=403)
                return
            script_txt, _ = _copilot_export_env_script()
            self._send_bytes(script_txt.encode("utf-8"), "text/plain; charset=utf-8", "restore-env.ps1")
        elif raw_path == "/api/copilot/models":
            if not self._is_host():
                self._send_json({"error": "Host only"}, status=403)
                return
            qs = urllib.parse.parse_qs(self.path.split("?", 1)[1] if "?" in self.path else "")
            provider = (qs.get("provider") or ["ollama"])[0]
            endpoint = (qs.get("endpoint") or ["http://127.0.0.1:11434"])[0]
            try:
                self._send_json({"models": _copilot_list_models(provider, endpoint)})
            except Exception as e:
                self._send_json({"error": str(e)}, status=502)
        elif raw_path == "/api/shares":
            items = []
            for label, target in SHARES.items():
                if target.is_file():
                    items.append({"label": label, "type": "file", "size": target.stat().st_size, "path": str(target)})
                else:
                    try:
                        count = sum(1 for _ in target.iterdir())
                    except OSError:
                        count = 0
                    items.append({"label": label, "type": "dir", "items": count, "path": str(target)})
            self._send_json({"shares": items, "is_host": self._is_host(), "user_home": str(pathlib.Path.home().resolve())})
        elif raw_path.startswith("/api/manifest/"):
            label = raw_path[len("/api/manifest/"):].strip("/")
            root = SHARES.get(label)
            if root is None or not root.exists():
                self._send_json({"error": "not found"}, status=404)
                return
            files = []
            if root.is_file():
                files.append({"rel": root.name, "size": root.stat().st_size})
            else:
                for dirpath, _, filenames in os.walk(root):
                    dp = pathlib.Path(dirpath)
                    for fn in filenames:
                        fp = dp / fn
                        try:
                            rel = fp.resolve().relative_to(root).as_posix()
                            files.append({"rel": rel, "size": fp.stat().st_size})
                        except (OSError, ValueError):
                            continue
            self._send_json({"label": label, "path": str(root), "files": files})
        elif raw_path.startswith("/api/list/"):
            rest = raw_path[len("/api/list/"):]
            parts = rest.split("/", 1)
            label = parts[0]
            rel = parts[1].strip("/") if len(parts) > 1 else ""
            target = resolve_share_target(label, rel)
            if target is None or not target.is_dir():
                self._send_json({"error": "not found"}, status=404)
                return
            entries = []
            try:
                for p in sorted(target.iterdir(), key=lambda x: (not x.is_dir(), x.name.lower())):
                    is_dir = p.is_dir()
                    size = None
                    if not is_dir:
                        try:
                            size = p.stat().st_size
                        except OSError:
                            size = 0
                    entries.append({"name": p.name, "is_dir": is_dir, "size": size})
            except OSError:
                self._send_json({"error": "access denied"}, status=403)
                return
            self._send_json({"label": label, "rel": rel, "entries": entries})
        elif raw_path.startswith("/files/"):
            rest = raw_path[len("/files/"):]
            parts = rest.split("/", 1)
            label = parts[0]
            rel = parts[1].strip("/") if len(parts) > 1 else ""
            target = resolve_share_target(label, rel)
            if target is None or not target.is_file():
                self._send_bytes(b"Not found", "text/plain; charset=utf-8", status=404)
                return
            self._send_file(target)
        elif raw_path == "/favicon.ico":
            ico_path = resource_path("assets/rigshift.ico")
            if ico_path.exists():
                self._send_bytes(ico_path.read_bytes(), "image/x-icon")
            else:
                self.send_response(204)
                self.end_headers()
        else:
            self._send_bytes(b"Not found", "text/plain; charset=utf-8", status=404)

    def log_message(self, format, *args):
        print(f"[RigShift] {self.address_string()} - {format % args}")


def pick_port(host: str, preferred: int) -> int:
    for port in (preferred, 0):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            try:
                s.bind((host, port))
                return s.getsockname()[1]
            except OSError:
                continue
    raise RuntimeError("Could not find an available port.")


def get_lan_ip():
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            return s.getsockname()[0]
    except OSError:
        try:
            return socket.gethostbyname(socket.gethostname())
        except OSError:
            return None


def main():
    parser = argparse.ArgumentParser(description="RigShift — Windows Migration & New Laptop QA Toolkit")
    parser.add_argument("--host", default="0.0.0.0", help="Bind address (default: 0.0.0.0 for LAN access; use 127.0.0.1 for local-only)")
    parser.add_argument("--port", type=int, default=8765, help="Port to listen on (default: 8765)")
    parser.add_argument("--no-open", action="store_true", help="Do not automatically open the browser")
    parser.add_argument("--share", action="append", default=[], metavar="LABEL=PATH", help="Optional read-only folder/file to share (repeatable).")
    args = parser.parse_args()

    for spec in args.share:
        if "=" in spec:
            left, right = spec.split("=", 1)
            label, raw_p = left.strip(), right.strip().strip('"')
        else:
            raw_p = spec.strip().strip('"')
            label = pathlib.Path(raw_p).name or "share"
        p = pathlib.Path(os.path.expandvars(raw_p)).expanduser().resolve()
        if not p.exists():
            print(f"[warn] Skipping missing share path: {raw_p}")
            continue
        if label in SHARES:
            i = 2
            while f"{label}-{i}" in SHARES:
                i += 1
            label = f"{label}-{i}"
        SHARES[label] = p
        print(f"[share] {label} -> {p}")

    port = pick_port(args.host, args.port)
    server = ThreadingHTTPServer((args.host, port), Handler)

    browse_host = "127.0.0.1" if args.host == "0.0.0.0" else args.host
    url = f"http://{browse_host}:{port}/"
    print(f"RigShift running at {url}")
    if args.host == "0.0.0.0":
        lan_ip = get_lan_ip()
        if lan_ip:
            print(f"LAN access URL: http://{lan_ip}:{port}/")
        print("Note: Host controls (managing shares, scans, discovery) remain locked to 127.0.0.1.")
    print("Press Ctrl+C to stop.")

    if not args.no_open:
        webbrowser.open(url)

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping RigShift...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
