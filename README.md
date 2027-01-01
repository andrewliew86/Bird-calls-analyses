# Bird calls of Victoria

Can you recognise a bird call by its shape? I picked out **59 clips** by ear from field recordings in Victoria, compared their spectrograms and used the calls as instruments in three original tracks.

Which two calls sound most alike? Listen to [W01](clips/W01.wav), [F02](clips/F02.wav) and [W02](clips/W02.wav) from the Lilly Pilly Gully walk.

![Spectrograms of W01, F02 and W02 showing two whistles that rise sharply and one high falling chirp](analysis/spectrograms.png)

The two outer whistles rise from about 3 kHz. The middle chirp falls from around 8 kHz. Each plot spans the length of its own clip.

## Explore the notebooks

The first three notebooks use 37 clips from Wilsons Promontory.

1. [Analyse and cluster calls](01-Bird-call-analysis-clustering.ipynb) by duration, centre frequency, bandwidth and frequency change. Compare PCA, HDBSCAN and a [colour-coded Ward tree](analysis/clusters.png), then use a Fourier transform to take one call apart.
2. [Identify birds with BirdNET](02-BirdNET-id%20call.ipynb). This [deep learning model](https://birdnet.cornell.edu/about/) suggested Golden Whistler for both rising whistles, with and without surrounding audio. [Compare the scores](analysis/BirdNET.csv). Nearby birds can influence the predictions.
3. [Turn calls into music](03-Bird-Call-Music.ipynb). Hear how a slowed whistle becomes a bass line and render *Gully Groove* and *Golden Canopy*.

The [Melbourne South East notebook](04-Melbourne_South_East.ipynb) repeats the analysis on 22 more clips. [B01](Melbourne_South_East/clips/Melbourne_South_East-B01.wav) and [B04](Melbourne_South_East/clips/Melbourne_South_East-B04.wav) are the closest pair in that set.

## Recordings and results

| Collection | Recordings | Analysis |
| --- | --- | --- |
| Wilsons Promontory | [Source audio](audio/) · [Clips](clips/) · [Times](selections.csv) | [Plots and scores](analysis/) · [Review notes](review.csv) · [Extended analyses](reference/) |
| Melbourne South East | [Source audio](audio/Melbourne_South_East/) · [Clips](Melbourne_South_East/clips/) · [Times](Melbourne_South_East/Melbourne_South_East-selections.csv) | [Plots and scores](Melbourne_South_East/results/) · [Music script](Melbourne_South_East/music.py) |

## Run locally

Use Python 3.12 in a fresh environment. Run these commands from the repository root.

```sh
python -m pip install -r requirements-birdnet.txt jupyterlab
python -m jupyterlab
```

Open a notebook and choose **Run All**. [BirdNET V2.4](https://github.com/birdnet-team/BirdNET-Analyzer) runs locally using the model bundled with [birdnetlib](https://github.com/joeweiss/birdnetlib). For notebooks 01 and 03 alone, `requirements.txt` is sufficient.

Music rendering requires FFmpeg with libmp3lame on PATH. Notebook 03 renders the first two tracks. Run `python Melbourne_South_East/music.py` for *Melbourne South East Afterglow*.
