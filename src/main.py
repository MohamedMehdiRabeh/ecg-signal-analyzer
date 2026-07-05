import pandas as pd

from preprocess import preprocess
from plot_ecg import plot_ecg
from detect_peaks import detect_peaks
from calculate_heart_rate import calculate_heart_rate
from classify import classify

df = preprocess(
    "233_ekg.csv",
    "233_ekg_cleaned.csv"
)

plot_ecg(df, start=0, end=100)

signal = df["MLII"].values

sampling_rate = 360

peaks = detect_peaks(signal)

bpm = calculate_heart_rate(
    peaks,
    len(signal),
    sampling_rate
)

diagnosis = classify(bpm)

print("=" * 35)
print("ECG ANALYSIS REPORT")
print("=" * 35)
print(f"Recording length : {len(signal)/sampling_rate:.2f} s")
print(f"Detected beats   : {len(peaks)}")
print(f"Heart Rate       : {bpm:.2f} BPM")
print(f"Diagnosis        : {diagnosis}")
print("=" * 35)