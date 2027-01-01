"""Melbourne South East Afterglow · an original 28-bar piece scored entirely for field recordings."""
from pathlib import Path
import subprocess
import numpy as np
from scipy.io import wavfile
from scipy import signal

HERE = Path(__file__).resolve().parent
SR, BEAT = 48000, 60 / 100
rng = np.random.default_rng(8341)
bank = {p.stem.split('-')[1]: wavfile.read(p)[1]/32768. for p in (HERE/'clips').glob('Melbourne_South_East-*.wav')}
mix = np.zeros((round((112*BEAT+2)*SR),2))
room = mix.copy()

def put(beat, sound, gain, pan=0, send=.18):
    i = round(beat*BEAT*SR)
    n = min(len(sound),len(mix)-i)
    if n<=0: return
    y = sound[:n,None] * gain * np.sqrt([.5-.5*pan,.5+.5*pan])
    mix[i:i+n] += y
    room[i:i+n] += y*send

def unit(x):
    return x / max(np.max(abs(x)),1e-8)

def sample(k, t):
    # Cubic interpolation of the field recordings at fractional playback speeds.
    from scipy.ndimage import map_coordinates
    return map_coordinates(bank[k], [t*24000], order=3, mode='constant')

def phrase(k, beat, rate, gain, pan):
    t = np.arange(int(len(bank[k])*2/rate))/SR
    put(beat,unit(sample(k,t*rate)),gain,pan,.4)

# A short, steady section of each whistle becomes a keyboard voice. Estimate
# its fundamental, then crossfade repeated grains at a whole number of cycles.
def grain(k,at,guess):
    x = bank[k]
    n = round(at*24000)
    w = x[n-480:n+480]
    f = np.fft.rfftfreq(24000,1/24000)
    hz = np.argmax(abs(np.fft.rfft(w*np.hanning(len(w)),24000))*(abs(f-guess)<190))
    period = 24000/hz
    cycles = round(540/period)
    size = round(cycles*period)
    a = n-size//2
    cross = 96
    y = x[a:a+size].copy()
    u = .5-.5*np.cos(np.linspace(0,np.pi,cross))
    y[:cross] = y[:cross]*u + x[a+size:a+size+cross]*(1-u)
    return unit(signal.resample(y,4096)), cycles

keys = [grain(*args) for args in [('B09',.181,4100),('A11',.143,3090),
        ('B10',.095,2660),('A08',.224,3400),('B01',.38,5400),('B04',.455,5350)]]

def note(beat,midi,beats,gain,pan,voice,attack=.007,decay=3.1,send=.34,glide=0):
    t = np.arange(round(SR*beats*BEAT))/SR
    hz = 440*2**((midi-69)/12)
    data,cycles = keys[voice]
    speed = hz*(1+glide*np.exp(-t/.035)+.0025*np.sin(31*t)*np.minimum(1,t*3))
    pos = np.cumsum(speed)*(len(data)/cycles/SR)
    y = np.interp(pos,np.arange(len(data)),data,period=len(data))
    env = np.minimum(1,t/attack)*np.exp(-t*decay)*np.minimum(1,(t[-1]-t)/min(.09,t[-1]*.32))
    put(beat, y*env,gain,pan,send)

def drum(beat,kind,level):
    if kind=='kick':
        t=np.arange(int(.36*SR))/SR
        # Pitch dive made by continuously slowing the B10 chip.
        x=sample('B10',.079+(52*t+3.6*(1-np.exp(-t/.022)))/2650)
        y=signal.sosfilt(signal.butter(2,180,fs=SR,output='sos'),x)*np.exp(-11*t)
        put(beat,unit(y),level,0,.016)
    elif kind=='rim':
        t=np.arange(int(.24*SR))/SR
        y=(sample('A04',.105+.28*t)+.68*sample('A02',.22+.72*t))*np.exp(-21*t)
        put(beat,unit(y),level,-.10,.23)
        note(beat,54,.21,.38*level,-.06,1,.002,29,.06,.13)
    else:
        k=rng.choice(['A03','A05','A06','A09','B03','B06'])
        a=np.argmax(abs(bank[k]))/24000
        t=np.arange(int(.13*SR))/SR
        y=sample(k,a-.005+t*rng.uniform(.69,.96))*np.exp(-t*(19 if kind=='open' else 55))
        y=signal.sosfilt(signal.butter(2,3700,'highpass',fs=SR,output='sos'),y)
        put(beat,unit(y),level,rng.uniform(-.55,.55),.14)

# D major, with a borrowed G minor sixth in the bridge.
chords = dict(D=(38,[54,57,61,64]),F=(42,[52,57,61,68]),B=(35,[54,57,62,66]),
              G=(31,[55,59,62,66]),E=(40,[55,59,62,66]),A=(33,[55,59,61,64]),
              C=(37,[52,57,61,64]),M=(31,[55,58,62,64]),R=(38,[54,57,62,64]))
score = 'D F G A   D C B G E F G A   B F G M   D F B G E F G A   G M R R'.split()
for bar,s in enumerate(score):
    b=bar*4
    root,chord=chords[s]
    bridge = 12<=bar<16
    full=4<=bar<12 or 16<=bar<24
    for i,m in enumerate(chord):
        pan=[-.55,.4,-.3,.62][i]
        note(b+.035*i,m,4.6,.104,pan,0,.045,.94,.48)
        note(b+.046*i,m+.045,4.35,.055,-pan,3,.15,.75,.52)
    if bar<4 or bridge or bar>=24:
        for j,i in enumerate(([0,2,1,3,2,1] if bar%2 else [1,2,3,1,0,2])):
            note(b+[0,.55,1,1.55,2.52,3.1][j],chord[i]+12,1.26,.104,(-1)**j*.45,1)
    if full:
        for off in ([.55,1.78,3.04] if bar%2 else [1.04,2.55]):
            for j,m in enumerate(chord):
                note(b+off+.016*j,m, .57,.09,-.43+.26*j,1,.006,6)
        for off in ([0,1.56,2.75] if bar%2 else [0,1.78,2.54]):
            drum(b+off,'kick',.51 if not off else .36)
        for off in [1.025,3.025]: drum(b+off,'rim',.28)
        for j in range(8):
            off = j*.5+.045*(j%2)
            drum(b+off+rng.uniform(.001,.014),'open' if j==5 else 'tick',.082 if j%2 else .05)
        if bar in [7,11,19,23]:
            for off in [3.52,3.77,3.89]: drum(b+off,'rim',.15)
    if 2<=bar<27:
        bassline = [(0,0,1.42),(1.56,12,.56),(2.32,7,.84),(3.54,0,.42)] if full else [(0,0,3.6)]
        for off,interval,d in bassline:
            m = root+interval
            if interval==7 and s=='C': m=40
            note(b+off,m,d,.34 if not interval else .23,0,2,.009,1.36,.032,.028)
            note(b+off,m+12,d,.095,0,0,.012,2.9,.04)

# The two high staccato phrases answer each other, first in the field and
# then as pitched notes. An empty bar leaves room for an unquantised call.
melodies = {
  2: '0:71 1.56:69 2:66 3:62', 3: '.55:64 1:69 2.55:73 3.5:76',
  4: '0:78 .79:76 1:74 1.56:69 2.56:71 3:74',
  5: '0:73 1.56:69 2:64 2.8:66 3:69',
  6: '.55:71 1:74 1.55:78 2.55:81 3:78 3.55:76',
  7: '0:74 1:71', 8:'0:76 .55:74 1.55:71 2:67 3.55:69',
  9:'0:73 .55:76 1:78 2.56:73 3:69', 10:'.55:71 1:74 1.55:78 2.55:79 3:78',
  11:'0:76 1:73 1.56:71 2:69', 12:'0:66 1.55:62 2:59',
  13:'0:61 1.56:64 2:69 3:68',14:'0:67 .55:69 1:71 2.55:74 3:78',
  15:'0:76 1:74 1.55:70 2:67 3.54:69',
  16:'0:78 .79:76 1:74 1.56:69 2.55:71 3:74 3.55:76',
  17:'0:81 .55:80 1:78 1.55:73 2.56:76 3:78',
  18:'0:83 1:81 1.55:78 2:74 3:71',19:'.55:74 1:71 1.55:69 2:67',
  20:'0:71 .55:74 1.55:76 2:78 2.56:76 3:74',
  21:'0:73 .55:69 1:66 1.55:69 2:73 3:76 3.55:78',
  22:'0:79 1:78 1.55:74 2.55:71 3:78',23:'0:76 1:73 1.55:71 2:69 3.55:64',
  24:'0:67 1.55:71 2:74 3:78',25:'0:76 1.55:74 2:70 3.55:69',
  26:'0:66 1:64 1.55:61 2:62'}
for bar,line in melodies.items():
    seq=[tuple(map(float,p.split(':'))) for p in line.split()]
    for j,(off,m) in enumerate(seq):
        d=min(1.95,(seq[j+1][0] if j+1<len(seq) else 4.04)-off+.10)
        v=4+bar%2
        pos=4*bar+off+rng.uniform(.001,.014)
        pan=.19*(-1)**bar
        note(pos,m,d,.225,pan,v,.009,2.25,.45,.03)
        note(pos+.008,m-.025,d,.133,-pan,0,.024,1.85,.46)
        if 16<=bar<=23 or bar==26:
            note(pos+.025,m-12,d,.136,-pan,1,.011,3.1,.32)

for event in [('B01',.08,1,.128,-.48),('B04',1.78,1,.12,.51),('B09',4.1,.72,.098,.24),
              ('A01',7,.54,.081,-.4),('B02',14,.72,.071,.3),('A12',20.5,.68,.074,.53),
              ('A07',29.81,.73,.102,-.46),('B05',38,.74,.074,.28),('A10',46,.79,.094,.47),
              ('B07',50,.57,.14,-.26),('B08',55,.72,.077,.4),('A08',61,.61,.105,-.55),
              ('B04',69,.8,.073,.55),('B01',78.1,.74,.096,-.53),('A12',85,.67,.071,.4),
              ('A07',94,.77,.107,-.3),('B09',98,.65,.083,.5),('B10',103,.82,.098,-.35),
              ('B01',107.6,1,.128,-.48),('B04',109.36,1,.112,.51)]:
    phrase(*event)

# Stereo early reflections and a filtered, dotted-eighth echo. All audible
# material, including the percussion, is sampled from the 22 WAVs.
for i in range(25):
    delay = int(SR*(.028+i*.014+rng.uniform(0,.006)))
    mix[delay:] += .115*.93**i * room[:-delay,::(-1)**i]
for i in range(1,5):
    delay=int(SR*BEAT*.75*i)
    mix[delay:] += .53**i*room[:-delay,::(-1)**i]
mix=signal.sosfilt(signal.butter(2,[33,10200],btype='bandpass',fs=SR,output='sos'),mix,axis=0)
mix[-2*SR:] *= np.linspace(1,0,2*SR)[:,None]
master=.89*unit(np.tanh(mix*1.65))
dest=HERE/'renders'
dest.mkdir(exist_ok=True)
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','f32le','-ar',str(SR),'-ac','2',
                '-i','pipe:0','-codec:a','libmp3lame','-b:a','256k',
                '-metadata','title=Melbourne South East Afterglow','-metadata','album=Bird calls of Victoria',
                str(dest/'Melbourne_South_East-Afterglow.mp3')],input=master.astype('<f4').tobytes(),check=True)
