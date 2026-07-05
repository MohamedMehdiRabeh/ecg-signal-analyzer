import matplotlib.pyplot as plt

def plot_ecg(df, start=0, end=100):

    window = df[(df["index"] >= start) & (df["index"] <= end)]

    plt.figure(figsize=(10, 4))

    plt.plot(window["index"], window["MLII"], label="ECG")

    marked = window[window["symbol"] == "+"]
    normal = window[window["symbol"] == "N"]
    ventricular = window[window["symbol"] == "V"]

    plt.scatter(
        marked["index"],
        marked["MLII"],
        color="#FF9500",
        label="Event marker",
        zorder=5
    )

    plt.scatter(
        normal["index"],
        normal["MLII"],
        color="#00C7BE",
        label="Normal beat",
        zorder=5
    )

    plt.scatter(
        ventricular["index"],
        ventricular["MLII"],
        color="#FF3B30",
        label="Ventricular beat",
        zorder=5
    )

    plt.xlabel("Sample Index")
    plt.ylabel("ECG Amplitude")
    plt.title("ECG Zoomed Segment")
    plt.legend()
    plt.grid(True)

    plt.show()