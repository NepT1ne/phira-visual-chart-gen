import sys
import matplotlib.pyplot as plt
import librosa.display
from extract import extract_features

def plot_features(audio_path, out_path="docs/feature_demo.png"):
    f = extract_features(audio_path)
    times = f["times"]
    sr, hop = f["sr"], f["hop_length"]

    fig, axes = plt.subplots(5, 1, figsize=(14, 10), sharex=True)

    librosa.display.specshow(
        f["mel_db"], sr=sr, hop_length=hop,
        x_axis="time", y_axis="mel", ax=axes[0]
    )
    axes[0].set_title("Mel Spectrogram (dB)")

    t_onset = librosa.frames_to_time(range(len(f["onset_env"])), sr=sr, hop_length=hop)
    axes[1].plot(t_onset, f["onset_env"], label="onset strength")
    axes[1].vlines(
        f["onset_times"], 0, max(f["onset_env"]) * 0.8,
        color="red", alpha=0.3, linewidth=0.8, label="detected onsets"
    )
    axes[1].legend(loc="upper right")
    axes[1].set_title("Onset Strength & Detected Onsets")

    axes[2].plot(times, f["rms"], color="orange")
    axes[2].set_title("RMS Energy")

    axes[3].plot(times, f["centroid"], color="green")
    axes[3].set_title("Spectral Centroid")

    axes[4].plot(times, f["zcr"], color="purple")
    axes[4].set_title("Zero Crossing Rate")
    axes[4].set_xlabel("Time (s)")

    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    print("Saved:", out_path)

if __name__ == "__main__":
    audio_path = sys.argv[1] if len(sys.argv) > 1 else "../data/audio/test1.mp3"
    plot_features(audio_path)