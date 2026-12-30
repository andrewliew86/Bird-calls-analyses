# Bird calls at Wilsons Promontory

Which two sound most alike? Listen to [W01](clips/W01.wav), [F02](clips/F02.wav) and [W02](clips/W02.wav) from the Lilly Pilly Gully walk.

**[Open the short analysis](01-Listen.ipynb)** to see the spectrograms and find each call’s closest match. Four cells compare [37 hand-picked WAVs](clips/) by duration, frequency, bandwidth and pitch movement. They include ten excerpts from a cockatoo recording. Similarity describes the sounds and cannot establish species identity.

## Run locally

With Python 3.12, run these commands from the repository root. Open the notebook and select **Run All** for audio playback.

```sh
python -m pip install -r requirements.txt jupyterlab
python -m jupyterlab
```

**[Make music from the calls](03-Bird-Call-Music.ipynb)** renders *Gully Groove* and *Golden Canopy* to `music/renders/` with FFmpeg and libmp3lame.

## Reference

- [Source recordings](audio/), [selection times](selections.csv), [review notes](review.csv) and [earlier listening clips](listening/)
- [Full curated workflow](reference/02-Curated.ipynb) and [automatic detection](reference/01-Automatic.ipynb) use the longer recordings and different features, so their groups can differ from the short analysis.
