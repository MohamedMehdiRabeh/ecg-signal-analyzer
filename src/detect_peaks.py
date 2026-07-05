def detect_peaks(signal):
    peaks = []

    threshold = signal.mean() + 0.5 * signal.std()

    min_distance = 200  # prevents fake multiple detections
    last_peak = -min_distance

    for i in range(1, len(signal) - 1):

        is_peak = (
            signal[i] > signal[i - 1] and
            signal[i] > signal[i + 1] and
            signal[i] > threshold
        )

        if is_peak and (i - last_peak) > min_distance:
            peaks.append(i)
            last_peak = i

    return peaks