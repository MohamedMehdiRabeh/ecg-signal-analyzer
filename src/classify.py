def classify(bpm):

    if bpm < 60:
        return "Bradycardia (Low Heart Rate)"

    elif 60 <= bpm <= 100:
        return "Normal"

    elif 100 < bpm <= 120:
        return "Risk (Elevated Heart Rate)"

    else:
        return "Critical (Tachycardia)"