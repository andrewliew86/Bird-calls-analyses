# Bird calls of Victoria

How similar are two bird calls, and what happens if you play one as a bass line? Explore **59 hand-picked clips** from Carnegie and Wilsons Promontory through spectrograms, clustering, BirdNET and three original instrumentals. Each collection has its own clip IDs and analysis.

## Carnegie · 22 clips from two recordings

Listen to [B01](Carnegie/clips/Carnegie-B01.wav) and [B04](Carnegie/clips/Carnegie-B04.wav). They were recorded a few seconds apart. Both have quick bursts near 5 kHz, and they’re the closest pair by duration, centre frequency, bandwidth and frequency change.

[Open the Carnegie notebook](Carnegie/Carnegie.ipynb) · [See all 22 spectrograms](Carnegie/results/Carnegie-spectrograms.jpg) · [Compare clusters](Carnegie/results/Carnegie-clusters.png) · [Explore the FFT](Carnegie/results/Carnegie-FFT.png)

[BirdNET](Carnegie/results/Carnegie-BirdNET.csv), a deep learning model, suggested Common Myna for [A04](Carnegie/clips/Carnegie-A04.wav), A06 and B08 both alone and in context. The model sometimes gave very different answers for the same call. Treat these as leads for listening, especially where birds overlap.

In [*Carnegie Afterglow*](Carnegie/Carnegie_music.py), B01 and B04 trade melodies. A slowed-down [B10](Carnegie/clips/Carnegie-B10.wav) supplies the bass and kick. Every sound comes from these recordings.

[Source audio](Carnegie/audio/) · [Selections](Carnegie/Carnegie-selections.csv) · [Isolated WAVs](Carnegie/clips/) · [Measurements](Carnegie/results/Carnegie-features.csv)

## Wilsons Promontory · 37 clips

Which two calls sound most alike? Listen to [W01](clips/W01.wav), [F02](clips/F02.wav) and [W02](clips/W02.wav) from the Lilly Pilly Gully walk.

![Spectrograms of W01, F02 and W02 showing two whistles that rise sharply and one high falling chirp](analysis/spectrograms.png)

The two outer whistles rise from about 3 kHz. The middle chirp falls from around 8 kHz. Each plot spans the length of its own clip.

1. [Bird call analysis and clustering](01-Bird-call-analysis-clustering.ipynb) compares [37 hand-picked WAVs](clips/) by duration, centre frequency, bandwidth and frequency change. Explore PCA, HDBSCAN and a [colour-coded Ward tree](analysis/clusters.png).
2. [BirdNET call identification](02-BirdNET-id%20call.ipynb) uses a **deep learning model** to identify bird species by sound. BirdNET’s [convolutional neural network](https://birdnet.cornell.edu/about/) scores each isolated clip and three seconds of surrounding audio separately. BirdNET suggested Golden Whistler for W01 and W02 in both versions. [Compare the scores](analysis/BirdNET.csv). These are candidates for review. Nearby birds can influence the longer windows.
3. [Bird-call music](03-Bird-Call-Music.ipynb) asks a creative question. Can whistles and chirps become instruments? Render *Gully Groove* and *Golden Canopy* as MP3s in `music/renders/`.

[Source audio](audio/) · [Clip times](selections.csv) · [Review notes](review.csv) · [Earlier listening clips](listening/) · [Extended analyses](reference/)

## Run locally

Use Python 3.12 in a fresh environment. Run these commands from the repository root.

```sh
python -m pip install -r requirements-birdnet.txt jupyterlab
python -m jupyterlab
```

Open a notebook and choose **Run All**. The Carnegie notebook and notebook 02 run [BirdNET V2.4](https://github.com/birdnet-team/BirdNET-Analyzer) locally using the model bundled with [birdnetlib](https://github.com/joeweiss/birdnetlib). For notebooks 01 and 03 alone, `requirements.txt` is sufficient.

Music rendering requires FFmpeg with libmp3lame on PATH. Notebook 03 renders the two Prom tracks. Run `python Carnegie/Carnegie_music.py` to create `Carnegie/renders/Carnegie-Afterglow.mp3`.
