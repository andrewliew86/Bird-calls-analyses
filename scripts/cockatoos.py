import numpy as np, pandas as pd, matplotlib.pyplot as p
from scipy import signal
from scipy.io.wavfile import read
from scipy.ndimage import gaussian_filter

W = pd.read_csv("selections.csv", index_col=0).iloc[-10:]
fig, axs = p.subplots(2, 5, figsize=(13, 6.4), sharey=True, facecolor="#f7f6ee")
fig.subplots_adjust(
    left=0.065, right=0.98, top=0.76, bottom=0.18, wspace=0.075, hspace=0.46
)
for ax, k in zip(axs.flat, W.index):
    r, x = read("clips/" + k + ".wav")
    f, t, z = signal.stft(x / 32768, r, nperseg=600, noverlap=576)
    a = abs(z)
    ax.imshow(
        20 * np.log10(a / a.max() + 1e-8),
        origin="lower",
        extent=(0, t[-1], 0, 12),
        aspect="auto",
        cmap="magma",
        vmin=-41,
        vmax=0,
    )
    ax.set(ylim=(0, 11), yticks=[2, 4, 6, 8, 10], xticks=[])
    ax.set_title(
        k + "   /   " + str(W.loc[k, "start"]) + " s",
        loc="left",
        color="#a43928" if k == "C02" else "#126c65",
        weight="bold",
    )
for ax in axs[:, 0]:
    ax.set_ylabel("Frequency (kHz)")
fig.text(
    0.065,
    0.91,
    "Ten calls from the cockatoo recording",
    fontsize=23,
    weight="bold",
    color="#143244",
)
fig.text(
    0.065,
    0.85,
    "IMG_8299   /   Wilsons Promontory      •      Read left to right in playback order. Times mark the start of each excerpt.",
    fontsize=13,
)
fig.text(
    0.065,
    0.094,
    "Nine excerpts grouped together by shape. HDBSCAN left C02 unassigned.",
    fontsize=14,
    weight="bold",
    color="#143244",
)
fig.text(
    0.065,
    0.042,
    "Each panel spans its own duration (0.35–0.49 s). Brightness shows power relative to each filtered excerpt’s peak.",
    fontsize=11,
)
fig.savefig("analysis/Cockatoo-Calls.png", dpi=145)
