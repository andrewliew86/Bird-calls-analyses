from scan import get, files, np, p, R, s
from scipy.ndimage import gaussian_filter
from scipy.io.wavfile import write
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.ticker import MultipleLocator
from pathlib import Path
import csv

calls = [
    (
        0,
        4.68,
        5.98,
        2300,
        7800,
        "Whistle with a rising finish",
        "A level whistle near 3.4 kHz turns sharply upwards. It repeats around 10.8 s in the source.",
    ),
    (
        1,
        1.53,
        3.27,
        5450,
        10300,
        "Three falling chirps",
        "Follow the three steep drops. Shorter high notes sit between them.",
    ),
    (
        1,
        0.01,
        0.97,
        4100,
        10500,
        "Two raspy bursts",
        "Two broad bursts precede the falling chirps. The second trails off more slowly.",
    ),
    (
        3,
        0,
        1.5,
        2930,
        4280,
        "Alternating pulses",
        "Fast groups alternate between about 4 and 3.3 kHz. A separate downward tick crosses them.",
    ),
    (
        3,
        0.51,
        1.29,
        5930,
        9300,
        "High curling chirp",
        "This curve overlaps the pulses in 04. Listen for the brief turn back up at the end.",
    ),
    (
        3,
        6.04,
        7.01,
        2830,
        7400,
        "Low and high ticks",
        "A small low chip is followed by a higher descending one. The two may have different sources.",
    ),
    (
        4,
        5.16,
        7.76,
        1950,
        5900,
        "Scattered soft whistles",
        "Faint thin notes at several pitches surround a louder, fuzzy chirp near 1.7 s in this clip.",
    ),
    (
        5,
        0.23,
        2.91,
        2080,
        7150,
        "Three rough pulses",
        "Three broad swells overlap a thin whistle near 3 kHz. The source of the swells is uncertain.",
    ),
    (
        5,
        10.09,
        11.16,
        3830,
        6660,
        "Chattering trill",
        "Several closely spaced notes around 4.7 kHz run up to the end of the recording.",
    ),
    (
        6,
        0.34,
        3.48,
        2200,
        8100,
        "Overlapping whistles",
        "A long low note sweeps up through a series of higher steps. Compare 11 and 12.",
    ),
    (
        6,
        0.34,
        3.48,
        2200,
        8100,
        "Low whistle and upsweep",
        "The lower part of 10, following the sweep upwards. Some high notes leak through at the crossing.",
    ),
    (
        6,
        0.34,
        3.48,
        4450,
        8000,
        "High stepped notes",
        "The upper part of 10. The sweep is reduced where it crosses these notes.",
    ),
    (
        2,
        2.37,
        3.28,
        3350,
        6250,
        "Faint falling tick",
        "Tentative detection. Look near 0.35 s for a short downward stroke against the background.",
    ),
]
X = list(map(get, range(7)))
cm = LinearSegmentedColormap.from_list(
    "dusk",
    ["#081825", "#15334a", "#18617a", "#31b8b2", "#bcf1c6", "#ffcd63", "#fff9df"],
)
ink = "#102f3b"
p.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "text.color": ink,
        "axes.labelcolor": ink,
        "xtick.color": ink,
        "ytick.color": ink,
    }
)
out = Path("listening")
idx = open(out / "Index.csv", "w")
w = csv.writer(idx)
w.writerow(
    [
        "Clip",
        "Pattern",
        "Original",
        "Start (s)",
        "End (s)",
        "Low Hz",
        "High Hz",
        "Listening guide",
    ]
)
allwav = []
for n, (i, l, r, lo, hi, title, note) in enumerate(calls, 1):
    k = "%02d" % n
    src = Path(files[i]).with_suffix(".mp4").name
    w.writerow([k, title, src, l, r, lo, hi, note])
    x = X[i]
    f, t, z = s.stft(x, R, nperseg=576, noverlap=528)
    F = f[:, None]
    T = t[None, :]
    d = 20 * np.log10(abs(z) + 1e-9)
    floor = np.percentile(d, 45, axis=1)[:, None]
    m = gaussian_filter(
        np.clip((gaussian_filter(d - floor, (0.8, 1.7)) - 3) / 13, 0, 1), (1, 2)
    )
    mask = np.clip(np.minimum(F - lo, hi - F) / 200, 0, 1) * (0.045 + 0.955 * m)
    if n == 11:
        top = np.interp(T, [0, 1.67, 1.81, 1.91, 1.98], [3140, 3140, 7620, 7620, 3100])
        mask *= np.clip((top - F) / 260, 0, 1) * np.clip((2.19 - T) / 0.22, 0, 1)
    if n == 12:
        mask *= 1 - 0.94 * np.exp(
            -(((T - (1.68 + (F - 3000) * 0.000028)) / 0.049) ** 2)
        )
    if n == 6:
        mask *= np.where(
            T < 6.5, np.clip((4500 - F) / 300, 0, 1), np.clip((F - 5200) / 300, 0, 1)
        )
    y = s.istft(z * mask, R, nperseg=576, noverlap=528)[1][round(l * R) : round(r * R)]
    y *= np.minimum(1, np.minimum(np.arange(len(y)), np.arange(len(y))[::-1]) / 380)
    y *= 0.79 / np.max(abs(y))
    y = np.round(y * 32767).astype("int16")
    write(out / (k + ".wav"), R, y)
    allwav.extend([y, np.zeros(10080, "int16")])
    f, t, z = s.stft(y / 32768, R, nperseg=600, noverlap=576, nfft=1200)
    db = 20 * np.log10(abs(z) / abs(z).max() + 1e-8)
    fig = p.figure(figsize=(12.8, 7.2), facecolor="#f6f5ee")
    fig.text(
        0.075,
        0.922,
        "LILLY PILLY GULLY     /     WILSONS PROMONTORY                                      FIELD RECORDINGS     •     27 DEC 2026",
        size=12,
        weight="bold",
        color="#14675f",
    )
    fig.text(0.075, 0.826, k + "    " + title, size=26, weight="bold")
    fig.text(
        0.075,
        0.768,
        f"{src}    /    {l:.2f}–{r:.2f} s      •      Filter range {lo/1000:g}–{hi/1000:g} kHz",
        size=14,
    )
    a = fig.add_axes([0.075, 0.236, 0.81, 0.482])
    im = a.imshow(
        db,
        origin="lower",
        aspect="auto",
        extent=(-0.0005, t[-1] + 0.0005, -0.01, 12.01),
        cmap=cm,
        vmin=-48,
        vmax=0,
    )
    a.set(
        xlim=(0, r - l),
        ylim=(0, 11),
        ylabel="Frequency (kHz)",
        xlabel="Time in clip (seconds)",
        yticks=range(0, 11, 2),
    )
    a.xaxis.set_major_locator(
        MultipleLocator(0.5 if r - l > 2 else 0.2 if r - l > 1.1 else 0.1)
    )
    a.grid(alpha=0.15)
    a.tick_params(labelsize=12)
    fig.colorbar(
        im,
        cax=fig.add_axes([0.904, 0.236, 0.013, 0.482]),
        ticks=[-48, -36, -24, -12, 0],
        label="dB relative to clip peak",
    )
    import textwrap

    fig.text(
        0.075,
        0.084,
        textwrap.fill(note, 101),
        fontsize=14,
        va="center",
        linespacing=1.35,
    )
    fig.savefig(out / (k + ".png"), dpi=100)
    p.close(fig)
idx.close()
write("listening/Prom-Calls.wav", R, np.concatenate(allwav))
