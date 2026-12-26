# OMEN // Phantom Workstation

**OMEN Cyber Net Suite** is a Python-based Digital Forensics & Incident Response (DFIR) artifact analyzer and metadata intelligence workstation. It combines multithreaded recursive file scanning, magic-byte spoofing detection, cryptographic hashing, EXIF/document metadata extraction, cross-case correlation, offline/online GPS geolocation mapping, a local forensic query assistant, and automated CSV/PDF reporting in a dark tactical desktop UI.

---

## Key Capabilities

- **Multi-Target & Drag-and-Drop Ingestion**: Ingest individual files, whole directory trees, or drag-and-drop targets directly into the dashboard (`tkinterdnd2`) without blocking the UI thread.
- **Magic-Byte Spoofing Detection**: Inspects the first 16 raw header bytes of each file against known binary signatures (`.jpg`, `.png`, `.pdf`, `.docx/.zip`, `.ogg`, `.mp3`, `.mp4`, and `MZ` executables) to flag disguised or extension-spoofed files.
- **Cryptographic Hashing**: Streams files in 8 KB chunks to compute **MD5** and **SHA-256** hashes for evidence integrity.
- **Deep Metadata Extraction**:
  - **Images (`.jpg`, `.jpeg`, `.png`, `.tiff`)**: Resolution, color mode, full EXIF tags (`exifread`), and DMS-to-decimal GPS coordinate conversion with Google Maps links.
  - **Documents (`.pdf`, `.docx`)**: Page count, PDF metadata dictionary (`PyPDF2`), and Word core properties (`python-docx`: author, last modified by, creation timestamp).
  - **System Artifacts**: File size and filesystem access, modification, and creation timestamps.
- **Cross-Case Correlation Engine**: Links ingested specimens by overlapping **Date**, **Author**, or **Directory** vectors to surface hidden connections across evidence items.
- **GPS Geolocation Mapping**: Plots extracted GPS coordinates onto an interactive map (`tkintermapview` + OpenStreetMap), with an air-gapped offline mode (`omen_offline.py`) backed by `reverse_geocoder` and a local SQLite tile cache (`offline_tiles.db`).
- **Tactical Archive AI (`Cyber AI Net`)**: Slide-out local query panel (`OmenChatbotPanel`) with scoped intent routing for querying total files, correlations, metadata dumps, and per-file GPS coordinates.
- **Forensic Report Export**: Generates structured **CSV** evidence matrices and branded **PDF** forensic audit reports (`reportlab`).

---

## Project Structure

```text
Omen 1.0/
├── main.py                      # Application entry point: initializes TkinterDnD root, splash screen, and dashboard
├── requirements.txt             # Core Python dependencies
├── generate_test_suite.py       # Generates OMEN_FORENSIC_TEST_SUITE/ with real EXIF GPS, docs, and spoofed files
├── offline_map.py               # Pre-downloads OpenStreetMap tiles into offline_tiles.db
├── omen_offline.py              # Standalone air-gapped EXIF GPS + offline reverse-geocoding GUI
│
├── scanner/
│   ├── __init__.py
│   └── folder_scanner.py        # ShroudedScanner: recursive directory traversal & abortable scan loop
│
├── extractors/
│   └── core_parsers.py          # Extractors: magic-byte detection, MD5/SHA-256, EXIF/GPS, PDF, and DOCX parsers
│
├── hashing/
│   ├── __init__.py
│   └── hash_engine.py           # HashEngine: standalone MD5 and SHA-256 cryptographic hash utility
│
├── reports/
│   └── report_generator.py      # ForensicReportGenerator: CSV matrix and ReportLab PDF report exporter
│
└── gui/
    ├── __init__.py
    ├── styles.py                # OMEN theme palette (OMEN_BG, OMEN_PANEL, OMEN_GLOW, OMEN_PURPLE, OMEN_PINK) & fonts
    ├── logo.png.jpeg            # Application icon and header logo
    ├── splash.py                # OmenSplashScreen: animated dual-column script & ember particle boot screen
    ├── boot.py                  # OmenBootSequence: secondary boot log sequence window
    ├── cyber_anim.py            # Canvas animations: DynamicNetworkMesh, TacticalSonarScanner (CyberPulseRadar), ActivityWaveform, NeonGlitchHeader
    ├── dashboard.py             # OmenDashboard: main workstation UI, ingestion, correlation engine, and exports
    ├── chatbot.py               # OmenChatbotPanel: slide-out local forensic query assistant
    ├── map_view.py              # OmenGPSMapView: Toplevel map window plotting extracted GPS coordinates
    └── main_window.py           # OmenMainWindow: alternative customtkinter shell
```

---

## Architecture

OMEN follows a modular, layered desktop architecture where the **Tkinter GUI Layer** delegates heavy I/O to a **Background Scanner & Extraction Layer**, stores normalized evidence records in an in-memory **Case Database (`loaded_cases_db`)**, and feeds downstream **Analytics, Mapping, AI Query, and Reporting** modules.

```mermaid
flowchart TB
    subgraph UI["Presentation & GUI Layer (gui/)"]
        Main["main.py<br/>TkinterDnD Root + Splash"]
        Splash["OmenSplashScreen<br/>(gui/splash.py)"]
        Dash["OmenDashboard<br/>(gui/dashboard.py)"]
        Anim["Cyber Animations<br/>(gui/cyber_anim.py)"]
        Chat["OmenChatbotPanel<br/>(gui/chatbot.py)"]
        MapWin["OmenGPSMapView<br/>(gui/map_view.py)"]
    end

    subgraph Core["Ingestion & Parsing Layer"]
        Scanner["ShroudedScanner<br/>(scanner/folder_scanner.py)"]
        Parser["Extractors<br/>(extractors/core_parsers.py)"]
        Hash["HashEngine<br/>(hashing/hash_engine.py)"]
    end

    subgraph State["In-Memory Case Store"]
        DB[("loaded_cases_db<br/>List[Specimen Dict]")]
    end

    subgraph Output["Analytics, Export & Offline Tools"]
        Corr["Correlation Engine<br/>(Date / Author / Dir)"]
        Rep["ForensicReportGenerator<br/>(reports/report_generator.py)"]
        Offline["omen_offline.py + offline_map.py<br/>(offline_tiles.db + reverse_geocoder)"]
    end

    Main --> Splash --> Dash
    Dash --> Anim
    Dash -->|"Spawns worker thread"| Scanner
    Scanner -->|"parse_file()"| Parser
    Parser -.->|"MD5 / SHA-256"| Hash
    Scanner -->|"Callback per item"| Dash
    Dash --> DB
    DB --> Corr
    DB --> Chat
    DB --> MapWin
    DB --> Rep
    Offline -.->|"Air-gapped tile cache"| MapWin
```

---

## Data Flow

1. **Ingestion Trigger**: The user drags and drops files/folders onto `OmenDashboard` or clicks **Ingest Multi Files** / **Ingest Whole Folder**.
2. **Background Traversal**: `OmenDashboard` spawns a daemon thread running `ShroudedScanner.scan_target(target_paths)`, which walks directories recursively with `os.walk` while respecting `scan_state["stop_requested"]` for live abort.
3. **Forensic Extraction**: For each discovered file, `Extractors.parse_file(file_path)`:
   - Reads the first 16 bytes to check `MAGIC_SIGNATURES` and flags extension spoofing.
   - Streams the file in 8 KB chunks to compute `MD5` and `SHA-256` digests.
   - Extracts filesystem timestamps (`atime`, `mtime`, `ctime`).
   - Runs format-specific parsers (Image EXIF + GPS DMS-to-decimal conversion, PDF metadata & page count, or DOCX core properties).
   - Returns a structured specimen dictionary: `{"name", "dir", "path", "properties": [(key, value), ...]}`.
4. **UI & State Update**: `ShroudedScanner` invokes `process_incoming_payload(metadata, current, total)` on the dashboard, appending the record to `self.loaded_cases_db` and updating the **Net Dashboard** list, **Metadata Probes** dump, and **Activity Log**.
5. **Downstream Consumption**:
   - **Link Correlations**: `run_correlations_logic()` indexes `loaded_cases_db` by normalized `Date`, `Author`, or `Dir` tokens and highlights overlapping vectors (`len > 1`).
   - **GPS Map**: `OmenGPSMapView` scans `loaded_cases_db` for `GPS Latitude` / `GPS Longitude` pairs and drops pins on the map.
   - **Cyber AI Net**: `OmenChatbotPanel` reads `loaded_cases_db` via `get_table_rows()` to answer scoped queries (`total files`, `gps`, `metadata`, `correlations`).
   - **Exports**: `ForensicReportGenerator` serializes `loaded_cases_db` into a flat CSV matrix or a formatted ReportLab PDF audit report.

```mermaid
sequenceDiagram
    actor User
    participant Dash as OmenDashboard
    participant Scan as ShroudedScanner (Thread)
    participant Ext as Extractors
    participant DB as loaded_cases_db
    participant Out as Map / Correlations / Chat / Reports

    User->>Dash: Drop files or select folder
    Dash->>Scan: scan_target(target_paths)
    loop Each file (unless stop_requested)
        Scan->>Ext: parse_file(file_path)
        Ext->>Ext: detect_magic_bytes() + calculate_hashes()
        Ext->>Ext: Parse EXIF/GPS, PDF, or DOCX metadata
        Ext-->>Scan: Specimen dict {name, dir, path, properties}
        Scan-->>Dash: callback_on_item(metadata, idx, total)
        Dash->>DB: Append specimen record
        Dash-->>User: Update Dashboard & Metadata views
    end
    Scan-->>Dash: callback_finished(aborted)
    User->>Out: Open Correlations / GPS Map / AI Chat / Export CSV or PDF
    Out->>DB: Read ingested specimen records
    Out-->>User: Render correlated vectors, map pins, answers, or report files
```

---

## Getting Started

### 1. Install Dependencies

```bash
pip install -r requirements.txt
pip install tkinterdnd2 customtkinter tkintermapview piexif openpyxl reportlab python-docx mutagen pygame PyPDF2 reverse_geocoder
```

### 2. Run the Workstation

```bash
python main.py
```

### 3. Generate Sample Forensic Test Data (Optional)

Creates `OMEN_FORENSIC_TEST_SUITE/` containing a JPEG with real embedded EXIF GPS coordinates, sample documents (`.pdf`, `.docx`, `.xlsx`), media/archive stubs, and magic-byte spoofed test files:

```bash
python generate_test_suite.py
```

### 4. Air-Gapped / Offline Map Mode (Optional)

Pre-download OpenStreetMap tiles into `offline_tiles.db` and run the standalone offline analyzer:

```bash
python offline_map.py
python omen_offline.py
```
