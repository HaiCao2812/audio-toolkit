import numpy as np
from scipy.io import wavfile
import matplotlib.pyplot as plt

sample_rate, audio = wavfile.read("melody.wav")

clipped = np.clip(audio, -8000, 8000)
wavfile.write("melody_clipped.wav", sample_rate, clipped)

first_note = audio [:int(0.4     * sample_rate)]

first_note = np.clip(first_note, -8000, 8000)

spectrum = np.abs(np.fft.rfft(first_note))
freqs = np.fft.rfftfreq(len(first_note), d = 1 / sample_rate)

peak = np.argmax(spectrum)
print("strongest frequency:", freqs[peak], "Hz")

plt.plot (freqs, spectrum)
plt.xlim(0, 3000)
plt.xlabel("Frequencies (Hz)")
plt.ylabel("Magnitude")
plt.title("Spectrum of the first note")
plt.show()

n= int(0.4 * sample_rate)

for i in range(4) :
    note = audio[i*n : (i+1)*n]
    spectrum = np.abs(np.fft.rfft(note))
    freqs = np.fft.rfftfreq(len(note), d=1 / sample_rate)
    peak = np.argmax(spectrum)
    print("note", i, ":", freqs[peak], "Hz")
