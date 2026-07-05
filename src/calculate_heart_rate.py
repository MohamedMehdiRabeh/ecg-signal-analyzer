def calculate_heart_rate(peaks, signal_length, sampling_rate=360):

    duration = signal_length / sampling_rate

    bpm = (len(peaks) / duration) * 60

    return round(bpm, 2)