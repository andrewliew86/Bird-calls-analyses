"""Rebuild hand-picked Melbourne South East phrases from the two 24 kHz field recordings."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import signal
from scipy.io import wavfile
from scipy.ndimage import gaussian_filter

HERE = Path(__file__).resolve().parent

def isolate():
    (HERE/'clips').mkdir(exist_ok=True)
    picks = pd.read_csv(HERE/'Melbourne_South_East-selections.csv')
    for file, rows in picks.groupby('file'):
        fs, data = wavfile.read(HERE.parent/f'audio/Melbourne_South_East/Melbourne_South_East_IMG_{file}.wav')
        assert fs == 24000 and data.ndim == 1 and data.dtype == np.int16
        x = data.astype(float)/32768
        frame = dict(fs=fs, nperseg=600, noverlap=528)
        f, _, z = signal.stft(x, **frame)
        # Soft attenuation based on each frequency's median level across the take.
        magnitude = abs(z)
        floor = np.median(magnitude, axis=1, keepdims=True)
        gain = 1/(1 + (2.6*floor/(1e-10 + magnitude))**3)
        gain = gaussian_filter(gain, (.85, 1.35))
        _, clean = signal.istft(z*(.04 + .96*gain), **frame)
        for row in rows.itertuples():
            band = signal.butter(6, [row.low, row.high], 'bandpass', fs=fs, output='sos')
            clip = signal.sosfiltfilt(band, clean)[round(row.start*fs):round(row.end*fs)].copy()
            n = round(.018*fs)
            fade = np.sin(np.linspace(0,np.pi/2,n))**2
            clip[:n] *= fade
            clip[-n:] *= fade[::-1]
            clip = np.rint(27000*clip/abs(clip).max()).astype('int16')
            wavfile.write(HERE/f'clips/Melbourne_South_East-{row.id}.wav', fs, clip)

if __name__ == '__main__':
    isolate()
