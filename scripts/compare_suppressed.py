from scan import get, names, np, p, R, s
from scipy.ndimage import gaussian_filter
from scipy.cluster.hierarchy import linkage, leaves_list
from scipy.spatial.distance import squareform

A = []
L = []
for i, starts in [
    (0, [5.14, 10.88]),
    (1, [1.74, 2.16, 2.60, 4.12, 4.53, 8.31, 8.75, 9.21]),
    (3, [0.72]),
    (5, [10.42]),
    (6, [1.52]),
]:
    x = get(i)
    floor = np.median(
        abs(s.stft(x, R, nperseg=480, noverlap=360)[2][46:201]), axis=1, keepdims=True
    )
    for start in starts:
        f, t, z = s.stft(
            x[round(start * R) : round((start + 0.36) * R)],
            R,
            nperseg=480,
            noverlap=420,
        )
        b = np.maximum(abs(z[46:201]) - 2 * floor, 0)
        b = gaussian_filter(b, (3, 4))
        b = b / b.max()
        A.append(b)
        L.append(f"{names[i][4:8]}    {start:5.2f} s")
Y = np.array(A).reshape(len(L), -1)
Y /= np.linalg.norm(Y, axis=1, keepdims=True)
M = np.clip(Y @ Y.T, 0, 1)
np.fill_diagonal(M, 1)
O = leaves_list(linkage(squareform(1 - M), method="average", optimal_ordering=True))
fig = p.figure(figsize=(11, 11), facecolor="#f7f6ef")
ink = "#123347"


def txt(x, y, label, size=12, weight="normal"):
    fig.text(x, y, label, color=ink, fontsize=size, weight=weight)


txt(0.05, 0.951, "LILLY PILLY GULLY     /     ACOUSTIC SIMILARITY", 12, "bold")
txt(0.05, 0.898, "After background suppression", 30, "bold")
txt(
    0.05,
    0.86,
    "Each row is a 360 ms excerpt. Read across to find its closest matches.",
    14,
)
txt(0.05, 0.81, "ID     File     Start", 11, "bold")
txt(0.222, 0.81, "Spectrogram", 11, "bold")
txt(0.38, 0.81, "Similarity between excerpts", 11, "bold")
a = fig.add_axes([0.38, 0.215, 0.58, 0.58])
B = M[O][:, O]
a.imshow(B, cmap="YlGnBu", vmin=0, vmax=1)
ids = list("ABCDEFGHIJKLM")
a.set(xticks=range(13), xticklabels=ids, yticks=[])
a.tick_params(length=0, pad=7)
for j, k in enumerate(O):
    y = 0.795 - (j + 1) * 0.58 / 13
    txt(0.05, y + 0.017, ids[j], 11, "bold")
    txt(0.085, y + 0.017, L[k], 10)
    ax = fig.add_axes([0.222, y + 0.0015, 0.135, 0.58 / 13 - 0.003])
    ax.imshow(A[k] ** 0.48, origin="lower", aspect="auto", cmap="magma", vmin=0, vmax=1)
    ax.axis("off")
    for h, val in enumerate(B[j]):
        a.text(
            h,
            j,
            "–" if j == h else f"{val:.2f}",
            color="white" if val > 0.61 else ink,
            va="center",
            ha="center",
            fontsize=9,
        )
    print(ids[j], L[k], ids[np.argsort(B[j])[-2]], sorted(B[j])[-2])
txt(
    0.05,
    0.141,
    "0  =  little overlap                                        1  =  identical spectrogram shape",
    12,
    "bold",
)
txt(
    0.05,
    0.098,
    "Each image spans 2.3–10 kHz, with higher frequencies at the top. File numbers refer to the original videos.",
    11,
)
txt(
    0.05,
    0.069,
    "Cosine similarity of smoothed STFT magnitudes, ordered by average-linkage clustering. Timing affects the score.",
    10,
)
txt(
    0.05,
    0.04,
    "Hand-selected excerpts can contain overlapping sounds. Similarity alone cannot identify a bird.",
    10,
)
fig.savefig("analysis/Background-suppressed.png", dpi=165)
