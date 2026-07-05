# 🫀 ECG Signal Analyzer — Biomedical Heart Monitoring System

## 🧠 Project Description

This project is a biomedical signal processing system that analyzes ECG (electrocardiogram) data to detect heartbeats, calculate heart rate (BPM), and classify patient health status.

It simulates a real-world cardiac monitoring pipeline used in hospitals and wearable health devices.

---

## ⚙️ Features

- ECG signal preprocessing (cleaning and indexing)
- R-peak detection (heartbeat detection)
- Heart rate (BPM) calculation
- Medical classification (Normal / Risk / Critical)
- ECG visualization with annotated heartbeats
- Simulated real-time ECG dashboard

---

## 🧬 System Pipeline

Raw ECG Data  
→ Preprocessing (cleaning + indexing)  
→ Peak Detection (R-peaks)  
→ Heart Rate Calculation (BPM)  
→ Classification (medical decision)  
→ Visualization / Report  

---

## 📁 Project Structure

ECG Signal Analyzer/
│
├── src/
│   ├── main.py
│   ├── preprocess.py
│   ├── detect_peaks.py
│   ├── calculate_heart_rate.py
│   ├── classify.py
│   ├── plot_ecg.py
│   └── dashboard.py
│
├── data/
│   ├── 233_ekg.csv
│   └── 233_ekg_cleaned.csv
│
└── README.md

---

## 🧪 How It Works

1. Load ECG dataset  
2. Clean missing values and structure data  
3. Detect heartbeats using signal peaks  
4. Compute BPM using sampling rate  
5. Classify patient condition using rule-based logic  
6. Display results and visualization  

---

## 📊 Medical Classification Rules

- Bradycardia → BPM < 60  
- Normal → 60–100 BPM  
- Elevated Risk → 100–120 BPM  
- Critical (Tachycardia) → > 120 BPM  

---

## 🖥️ Technologies Used

- Python  
- Pandas  
- Matplotlib  
- NumPy (optional)

---

## 🚀 How to Run

1. Install dependencies: