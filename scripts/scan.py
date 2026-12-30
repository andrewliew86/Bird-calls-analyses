"""Decode optional local originals or use the included first seven WAVs."""

from pathlib import Path
import subprocess
import numpy as np
import scipy.signal as s
from scipy.io import wavfile
import matplotlib.pyplot as p

R = 24000
names = [
    "IMG_" + n
    for n in ("8270", "8271", "8272", "8274(1)", "8286", "8292", "8293", "8299")
]
files = [str(Path("audio") / (n + ".wav")) for n in names[:7]]


def original(name):
    return next(
        (p for ext in (".mp4", ".m4a") if (p := Path("raw") / (name + ext)).exists()),
        None,
    )


def get(i):
    path = original(names[i])
    if path:
        cmd = [
            "ffmpeg",
            "-v",
            "error",
            "-i",
            str(path),
            "-map",
            "0:a:0",
            "-ar",
            str(R),
            "-ac",
            "1",
            "-f",
            "f32le",
            "-",
        ]
        return np.frombuffer(subprocess.check_output(cmd), np.float32)
    fs, x = wavfile.read(files[i])
    assert fs == R and x.ndim == 1 and x.dtype == np.int16
    return x.astype("float32") / 32768


if __name__ == "__main__":
    Path("audio").mkdir(exist_ok=True)
    for name in names:
        path = original(name)
        if not path:
            print("No local original. Keeping existing WAV for", name)
            continue
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-v",
                "error",
                "-i",
                str(path),
                "-map",
                "0:a:0",
                "-map_metadata",
                "-1",
                "-ar",
                str(R),
                "-ac",
                "1",
                "-c:a",
                "pcm_s16le",
                str(Path("audio") / (name + ".wav")),
            ],
            check=True,
        )
