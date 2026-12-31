# Bird calls at Wilsons Promontory

Which two calls sound most alike? Listen to [W01](clips/W01.wav), [F02](clips/F02.wav) and [W02](clips/W02.wav) from the Lilly Pilly Gully walk.

![Spectrograms of W01, F02 and W02 showing two whistles that rise sharply and one high falling chirp](analysis/spectrograms.png)

The two outer whistles rise from about 3 kHz. The middle chirp falls from around 8 kHz. Each plot spans the length of its own clip.

## Three short notebooks

1. [Bird call analysis and clustering](01-Bird-call-analysis-clustering.ipynb) compares [37 hand-picked WAVs](clips/) by duration, centre frequency, bandwidth and frequency change. Explore PCA, HDBSCAN and a [colour-coded Ward tree](analysis/clusters.png).
2. [BirdNET call identification](02-BirdNET-id%20call.ipynb) uses a **deep learning model** to identify bird species by sound. BirdNET’s [convolutional neural network](https://birdnet.cornell.edu/about/) scores each isolated clip and three seconds of surrounding audio separately. BirdNET suggested Golden Whistler for W01 and W02 in both versions. [Compare the scores](analysis/BirdNET.csv). These are candidates for review. Nearby birds can influence the longer windows.
3. [Bird-call music](03-Bird-Call-Music.ipynb) asks a creative question. Can whistles and chirps become instruments? Render *Gully Groove* and *Golden Canopy* as MP3s in `music/renders/`.

## Run locally

Use Python 3.12 in a fresh environment. From the repository root run

```sh
python -m pip install -r requirements.txt jupyterlab
python -m pip install -r requirements-birdnet.txt  # only for notebook 02
python -m jupyterlab
```

Open any notebook and choose **Run All**. Notebook 02 runs [BirdNET V2.4](https://github.com/birdnet-team/BirdNET-Analyzer) locally using the model bundled with [birdnetlib](https://github.com/joeweiss/birdnetlib). Notebook 03 requires FFmpeg with libmp3lame on PATH.

[Source recordings](audio/) · [Clip times](selections.csv) · [Review notes](review.csv) · [Earlier listening clips](listening/) · [Extended analyses](reference/)
