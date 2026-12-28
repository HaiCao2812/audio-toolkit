**# audio-toolkit**



My first project, building a foundation in audio programming with Python.



**## Features**

In this Python project:

&#x20; - Generates a short melody (C4–D4–E4–G4) from sine waves and saves it as melody.wav

&#x20; - Removes clicks between notes with an attack/release envelope

&#x20; - Pads the end with silence to avoid a pop when playback stops



**## How to run (Windows)**

```

py -m venv .venv

.\\.venv\\Scripts\\Activate.ps1

pip install -r requirements.txt

python generate\_tone.py

```



**## What I learned**

The click happens because each note ended mid-cycle while the next started at zero, so the waveform jumped. I fixed it with a very short (10 ms) attack and release envelope.



**## Next steps**

\- FFT spectrum and spectrogram

\- Pitch detection

\- Audio effects

