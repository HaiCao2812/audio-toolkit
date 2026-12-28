import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile

sample_rate = 44100
duration = 2.0
frequency = 440.0

def generate_tone(frequency, duration, sample_rate = 44100):
    t = np.linspace(0, duration, int(sample_rate * duration), endpoint = False)
    tone = np.sin(2 * np.pi * frequency * t )
    return t, tone

def apply_envelope(note, sample_rate, attack = 0.01, release = 0.01) :
    envelope = np.ones(len(note))
    a = int(attack * sample_rate)
    envelope[:a] = np.linspace(0, 1, a)

    r = int(release * sample_rate)
    envelope[-r:] = np.linspace(1, 0, r)

    return note * envelope
    
t, tone = generate_tone(frequency, duration, sample_rate)

notes = [261.63, 293.66, 329.63, 392.00]

parts = []
for f in notes:
    _, note = generate_tone(f, 0.4, sample_rate)
    parts.append(apply_envelope(note, sample_rate))

melody = np.concatenate(parts)


silence = np.zeros(int(0.5 * sample_rate))
melody = np.concatenate([melody, silence])

audio = (0.5 * tone * 32767).astype(np.int16)
wavfile.write("tone_440hz.wav", sample_rate, audio)

melody_audio = (0.5 * melody * 32767).astype(np.int16)
wavfile.write("melody.wav", sample_rate, melody_audio)

plt.plot(t[:500], tone[:500])
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.title("440 Hz sine wave (first 500 samples)")
plt.show()