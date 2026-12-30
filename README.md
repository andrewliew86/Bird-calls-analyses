# Bird calls at Wilsons Promontory

Eight field recordings from 27 December 2026, including the Lilly Pilly Gully walk and a cockatoo recording. Explore the spectrograms, compare calls and turn them into two instrumentals.

![Hand-picked calls grouped by shape](curated/examples.png)

| Notebook | What it does |
| --- | --- |
| [01 · Automatic detection](01-Automatic.ipynb) | Finds 59 candidate regions in the first seven recordings. |
| [02 · Curated calls](02-Curated.ipynb) | Measures 37 hand-picked events, including ten cockatoo excerpts. Compares FFT, STFT, MFCC and DTW, then explores shape with PCA, Ward clustering and HDBSCAN. |
| [03 · Bird-call music](03-Bird-Call-Music.ipynb) | Renders *Gully Groove* and *Golden Canopy* as WAV and MP3 from bird samples. Optional bass and Ranat Ek solos are in the last cell. |

## Run locally

Use Python 3.12 in a fresh environment. Install FFmpeg with libmp3lame on PATH for music and audio conversion. From the repository root run

```sh
python -m pip install -r requirements.txt jupyterlab
python -m jupyterlab
```

Open any notebook and select **Run All**. Each works independently. The first two refresh the [automatic](automatic/) and [curated](curated/) results. The third writes new tracks to `music/renders/`.

## Recordings and methods

[Full recordings](audio/) are the eight unfiltered analysis inputs, converted from the original videos to mono 24 kHz PCM. [Selections](selections.csv) map the [37 clips](clips/) to source windows. See [review notes](review.csv) for exclusions and the [first listening pack](listening/) for 13 earlier filtered excerpts, some overlapping.

Run `python scripts/isolate.py` for the first listening pack. Optional local MP4s in `raw/` allow `python scripts/scan.py` to rebuild the WAVs and preserve the original floating-point decoding path for isolation. Starting from 16-bit WAVs can introduce small rounding differences. The two comparison scripts reproduce the [initial similarity study](analysis/) with and without background suppression. Run scripts from the project root.

Clusters describe sound shapes. Repeated calls in one recording share a background and may come from the same bird. Group counts do not establish species counts.
