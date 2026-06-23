# LocateLocation
# 📡 Device Locator Script

A lightweight script designed to scan, locate, and read data from nearby devices in real-time. 

## 🚀 Features

* **Real-Time Scanning:** Instantly catches nearby MAC addresses and device names.
* **Visual Signal Strength:** Color-coded RSSI thresholds so you can easily track if you are getting closer or farther away.
* **Clean Terminal Output:** No messy scrolling text; data updates cleanly in a structured table.

---

## 📊 How to Read the Output

When you run the script, the data is formatted into a clean table with the following indicators:

| Column | Description |
| :--- | :--- |
| **MAC Address** | The unique hardware identifier of the located device. |
| **Device Name** | The broadcasted name (if available). Shows `Unknown` if hidden. |
| **Signal (RSSI)** | Distance indicator measured in dBm. |

### 🎨 Signal Color Guide

The script dynamically color-codes the **Signal (RSSI)** value to help you locate devices visually:

> [!TIP]
> 🟢 **Green (>-50 dBm):** The device is **very close** (in the same room / a few feet away).

> [!WARNING]
> 🟡 **Yellow (-51 to -80 dBm):** The device is at a **medium distance** (next room / moderate signal).

> [!CAUTION]
> 🔴 **Red (<-80 dBm):** The device is **far away** or the signal is very weak.

---

## 🛠️ Quick Start

### 1. Prerequisites
Make sure you have Python installed, then install the required dependencies:
```bash
pip install rich
