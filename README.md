<p align="center">
  <img src="images/frznfrgs-logo.png" alt="FRZNFRGS" width="210" style="border-radius:16px;" />
</p>


# BEHRINGER FLOW 8 PC & Multi-Browser Web-Console (by FRZNFRGS)

**Im Gegensatz zur offiziellen Behringer FLOW 8 App (die ausschließlich für Smartphones und Tablets existiert) und reinen Web-MIDI-Lösungen (die nur in Chrome oder Edge funktionieren), läuft diese Konsole nativ auf jedem PC (Windows, Linux, macOS) und in jedem Browser (Firefox, Safari, Chrome, Edge)!**

Dank der integrierten Python-USB-MIDI-Brücke (`flow8_bridge.py`) wird das Pult zuverlässig per USB am Host-PC gesteuert – und gleichzeitig lassen sich beliebig viele Tablets oder Smartphones im selben WLAN ohne App-Installation als zusätzliche Bühnen-Controller verbinden.

![FLOW 8 PC Console Hauptansicht](images/01-main-studio.png)

---

## Signalfluss & Architektur (Wire-Diagramm)

```text
+-------------------------------------------------------------------+

|                   PC / LAPTOP (Windows, Linux, macOS)             |
|                                                                   |
|  +-----------------------+          +--------------------------+  |
|  |   flow8_bridge.py     |  HTTP    |   Browser (Host-PC)      |  |
|  |  (Python MIDI-Server  |<-------->|  Firefox / Chrome /      |  |
|  |   auf Port 8000)      |  JSON    |  Edge / Safari           |  |
|  +-----------+-----------+          +--------------------------+  |
|              |                                                    |
|      USB-MIDI (PC Mode)             +--------------------------+  |
|              |              Wi-Fi   |  Tablet / Smartphone     |  |
|              |             <------->|  (Multi-Client Mirror)   |  |
+--------------|----------------------+--------------------------+--+
               v
+-------------------------------------------------------------------+

|                     BEHRINGER FLOW 8 MIXER                        |
|  [CH 1-4 Mic/Line] [CH 5/6 & 7/8 Stereo] [USB/BT]                 |
|         |                    |              |                     |
|         +--------------------+--------------+                     |
|                              v                                    |
|     +-----------------------------------------------------+       |
|     |  DSP ENGINE: 4-Band EQ • Comp • Low Cut • Pan       |       |
|     |  FX 1 (Ch 14) & FX 2 (Ch 15) • 9-Band Bus GEQ       |       |
|     +-----------------------------------------------------+       |
|            |                 |                  |                 |
|            v                 v                  v                 |
|     [MAIN OUT L/R]     [MON 1 SEND]       [MON 2 SEND]            |
|     (Limiter + Delay)  (Limiter + Delay)  (Limiter + Delay)       |
+-------------------------------------------------------------------+
```

---

## Funktionsumfang im Überblick (Feature-Board)

* **Alle 12 Kanalzüge & Busse:** 3D-Fader mit `0.0 dB` Magnet-Rastung, Gain, Pan, `+48V`, Solo, Mute, Dual-Mono-Split (`CH 5/6` & `7/8`) und konfigurierbarem **Output Safety-Cap** (`0.0 dB` / `+3.0 dB` / `AUS`).
* **4-Band Channel-EQ & 9-Band Bus-GEQ:** Mit grafischer Echtzeit-Frequenzkurve (`20 Hz – 20 kHz`), Low-Cut-Markierung, 5 direkten Channel-EQ-Presets und **Speaker- / Bus-Delay (`0–500 ms` auf `CC 20`)**.
* **FX 1 & FX 2 (`MIDI Ch 14 & 15`):** Alle 32 originalen FLOW-8-Algorithmen inklusive **4 stufenloser Parameter-Regler** mit dynamischer Beschriftung (`Decay`, `Pre-Dly`, `Filter`, `Time`, `Feedbk`, `Speed`, `Depth`) und eigenen FX-Presets.
* **Snapshots & Motorfader-Crossfade:** Direktabruf der 15 internen Hardware-Snapshots (`MIDI Ch 16`) + 8 benennbare Farb-Snapshots mit weichem **1,5-Sekunden-Motorfader-Crossfade**.
* **Bühnen-Teleprompter & Setlist:** BPM-gesteuerter Songtext-Scroller mit 4 Takt-LEDs, Vorzähler, automatischer Szenen-Verknüpfung und **halbtransparentem Vollbild-Overlay über den Fadern (`Taste F`)**.
* **Live USB-Audio RTA & Patchbay:** Echtzeit-Spektrum-Analyzer (`Web Audio API`) sowie editierbare Audio-Verkabelungs-Patchbay.
* **10 Themes & 4 Layout-Styles:** Studio Console, Broadcast/Podcast, Kompakt und Tablet/Handy Touch (inkl. Dark, Yamaha Pro Audio, Stage Dusk, Sketch u. v. m.).

| Bühnen-Overlay & Fader-Bedienung | Tablet Touch & Yamaha Pro Audio Theme |
| :---: | :---: |
| ![Transparentes Songtext-Overlay](images/02-lyrics-overlay.png) | ![Broadcast und Yamaha Theme](images/04-broadcast-yamaha.png) |

---

## Vergleich: FLOW 8 PC Console vs. Offizielle FLOW 8 App

| Kriterium | FLOW 8 PC Console (by FRZNFRGS) | Offizielle Behringer FLOW 8 App |
| :--- | :--- | :--- |
| **Plattformen** | **Windows, Linux, macOS + Tablets/Handys** | Nur iOS & Android (kein PC/Mac) |
| **Browser-Support** | **Jeder Browser** (Firefox, Safari, Chrome, Edge) | Nicht im Browser verfügbar |
| **Verbindung** | **Stabiles USB-MIDI** am PC + **WLAN** für Tablets | Ausschließlich Bluetooth (BLE) |
| **Multi-Device** | **Mehrere Geräte gleichzeitig** (PC + Tablet live) | Nur 1 Bluetooth-Gerät gleichzeitig |
| **Bühnen-Extras** | **BPM-Teleprompter, Setlist, USB-RTA & Patchbay** | Keine Songtexte / kein RTA |
| **Snapshot-Wechsel** | **Weicher 1,5s Motorfader-Crossfade** + HW-Snaps | Harter Umschalt-Sprung |
| **EQ-Frequenz & Q** | Gain + Low-Cut + Echtzeit-Kurve (USB-MIDI-Limit) | Vollparametrisch (über internes BLE) |

---

## Schnellstart (Windows, Linux & macOS)

### 1. Vorbereitung am FLOW 8
1. Stelle den FLOW 8 am Pult oder einmalig in der FLOW-App unter *Settings → USB Mode* auf **PC Mode** (nicht *Streaming Mode*).
2. **Wichtig:** Schließe während der USB-MIDI-Steuerung die offizielle FLOW-8-Smartphone-App (da eine aktive Bluetooth-Verbindung den FX-Wechsel per USB-MIDI blockiert).

### 2. Installation & Start
```bash
pip install mido python-rtmidi
python3 flow8_bridge.py
```
*(Windows-Nutzer können einfach doppelt auf `start_flow8.bat` klicken.)*

* **Host-PC:** `http://localhost:8000`
* **Tablet / Smartphone im WLAN:** `http://<DEINE-PC-IP>:8000`

📖 **Ausführliche Bedienungsanleitung:** Siehe [`MANUAL.md`](MANUAL.md)

---

## Credits & Lizenz
* **Concept, Architecture & Stage Testing:** FRZNFRGS (c) 2027
* **Co-Engineered with:** AI Assistance
* **License:** GPL-3.0 (Free & Open Source)

