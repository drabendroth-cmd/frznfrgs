# Bedienungsanleitung — BEHRINGER FLOW 8 PC & Multi-Browser Web-Console

## 1. Übersicht der Bedienbereiche
Die Oberfläche gliedert sich von oben nach unten in fünf übersichtliche Bereiche:
1. **Top-Header:** Ein-/Ausblenden der Module (`FX & SNAPS`, `SZENEN`, `SONGTEXT`), Bühnen-Sperre (`🔒 LOCK`), Service-Menü (`▲ SETUP`), Vollbild (`⛶ VOLLBILD`) sowie die USB-MIDI-Statusanzeige (`IN` / `OUT`).
2. **Szenen-Leiste (`SZENEN`):** Speichern, Laden, Überschreiben und Löschen kompletter Mischpult-Zustände inklusive Kanal-Beschriftungen und FX-Settings. Dazu `CLEAR SOLO`, `MUTE INPUTS` (schaltet CH 1–6 stumm, während USB/BT weiterläuft) und `ALLE WERTE SENDEN`.
3. **FX Engines & Quick Snapshots (`FX & SNAPS`):**
   * **FX 1 (MIDI Ch 14) & FX 2 (MIDI Ch 15):** Auswahl aller 32 originalen Effekte sowie **4 stufenlose Parameter-Slider** (`0–100 %`), deren Beschriftung sich automatisch an den gewählten Effekt anpasst.
   * **TAP-BPM & FX MUTE:** Mit `TAP` (oder Taste `T`) das Delay-Tempo eintappen; der Button blinkt im Takt mit. Ein kurzer Klick auf `FX MUTE` oder `MUTE INPUTS` beendet das Blinken wieder.
   * **Quick Snapshots (1–8):** **Rechtsklick** speichert den aktuellen Mix inklusive eigenem Namen und Farbe; **Linksklick** lädt den Snapshot mit einem weichen **1,5-Sekunden-Motorfader-Crossfade**.
4. **Bühnen-Teleprompter (`SONGTEXT`):**
   * Verwaltet beliebig viele Songs mit individueller **BPM-Zahl**, **Vorlauf-Takten** (1–8 Takte mit 4 optischen Takt-LEDs) und optionaler **verknüpfter Mixer-Szene**.
   * **Overlay-Modus (`⛶ MAX` oder Taste `F`):** Legt den Songtext halbtransparent über die Fader, sodass du während des Scrollens weiterhin alle Kanalzüge bedienen kannst.
5. **Mixer-Desk & Service-Leiste (`▲ SETUP`):**
   * **Kanalzüge (CH 1–7) & Busse (MAIN, MON 1/2, FX 1/2):** Doppelklick auf `PAN` zentriert auf `C`; Doppelklick auf den Fader-Readout setzt auf `0.0 dB`. Klick auf die Kanal-Beschriftung unten erlaubt das Umbenennen.
   * **Popups (`4-EQ`, `MON 1/2`, `COMP / LOW CUT`, `9-BAND GEQ`):** Öffnen Detail-Regler mit grafischer Echtzeit-Frequenzkurve, 5 EQ-Presets und **Speaker-Delay (`0–500 ms` auf `CC 20`)**.
   * **Setup-Leiste unten:** Layout-Styles (`Studio`, `Broadcast`, `Kompakt`, `Tablet Touch`), 10 Farb-Themes, `🔌 PATCHBAY`, `EXPORT/IMPORT (JSON)`, `🛡️ CAP` (Output-Schutzlimit), `🎛️ HW-SNAP 1–15` (interne FLOW-8-Snapshots auf Ch 16) und `📊 USB RTA` (Live-Spektrum-Analyzer).

---

## 2. Tastatur- & Fußpedal-Shortcuts
* **`Leertaste (SPACE)`:** Songtext Play / Pause
* **`T`:** TAP-BPM eintappen (startet BPM-Blinken)
* **`M`:** Mute Inputs (CH 1–6 ein/aus, stoppt BPM-Blinken)
* **`F`:** Songtext Vollbild-Overlay ein/aus
* **`Pfeil Hoch / Runter` oder `Bild Auf / Ab`:** Vorheriger / Nächster Song in der Setlist
* **`ESC`:** Vollbild-Overlay schließen

---

## 3. Fehlerbehebung (FAQ)
* **Effekte (FX 1 / FX 2) schalten nicht um:** Prüfe, ob die offizielle FLOW-8-Smartphone-App noch per Bluetooth verbunden ist — trenne Bluetooth am Handy, da der FLOW 8 sonst USB-MIDI-Programmwechsel auf Kanal 14/15 ignoriert.
* **`📊 USB RTA` meldet fehlenden Audio-Zugriff auf dem Tablet:** Browser erlauben den Mikrofon-/USB-Audio-Zugriff aus Sicherheitsgründen nur unter `http://localhost:8000` auf dem Host-PC (oder über HTTPS).
* **Kein Ton am PC/Pult:** Stelle sicher, dass der FLOW 8 im **PC Mode** (nicht *Streaming Mode*) läuft.

