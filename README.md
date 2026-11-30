# Audio Processing Practical Work (TP1–TP5)

Python and Jupyter exercises covering audio analysis, time–frequency processing, signal reconstruction, and introductory perceptual audio coding. Each practical is stored in its own dated folder with its notebook, helper code, and sample audio.

## Practicals

| Practical | Notebook | Topics and files |
| --- | --- | --- |
| **TP1 — Audio signals and effects** | [`TP1_Son1.ipynb`](TP1-20251126/TP1_Son1.ipynb) | Compare voice and guitar waveforms and spectra; change playback rate; implement reverb and distortion; filter and remix an electro excerpt. [`filtres.py`](TP1-20251126/filtres.py) provides an interactive FIR/IIR filter tool. Audio examples are in `TP1-20251126/son/`. |
| **TP2 — Time–frequency analysis** | [`TP2_Son1.ipynb`](TP2-20251211/TP2_Son1.ipynb) | Build a short-time Fourier transform (STFT/TFCT), plot spectrograms, and examine the trade-off between time and frequency resolution with `sound.wav`, `saxo.wav`, `diapason.wav`, and `piano.wav`. |
| **TP3 — Audio reconstruction** | [`TP3_Son1.ipynb`](TP3-20251218/TP3_Son1.ipynb) | Reconstruct audio from STFT coefficients using the inverse transform and overlap-add, then compare the result with the original signal. [`functions.py`](TP3-20251218/functions.py) contains the forward transform; [`itfct.py`](TP3-20251218/itfct.py) contains the inverse transform. `xmat.npy` is a saved STFT matrix. |
| **TP4 — Audio compression** | [`TP4_Son1.ipynb`](TP4amp5-20260108/TP4_Son1.ipynb) | Explore bit budgets, frequency-dependent bit allocation, magnitude normalization, and quantization of STFT coefficients. [`FourierCT.py`](TP4amp5-20260108/FourierCT.py) and [`QuantCod.py`](TP4amp5-20260108/QuantCod.py) provide transform and quantizer functions. |
| **TP5 — Decoding and decompression** | [`TP5_Son1.ipynb`](TP4amp5-20260108/TP5_Son1.ipynb) | Decode quantized coefficients, reconstruct audio, compare quality at different bitrates, and explore uniform versus perceptual bit allocation. [`Cod_inv.py`](TP4amp5-20260108/Cod_inv.py) provides inverse quantization. |

## Getting started

Use Python 3 and JupyterLab. From the `TP_SON` directory:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install numpy scipy matplotlib soundfile sounddevice ipympl ipywidgets jupyterlab
cd TP1-20251126
jupyter lab TP1_Son1.ipynb
```

For another practical, change into its folder and open the corresponding notebook there. This keeps relative paths to audio files and helper modules in the right place. Run notebook cells in order; the interactive plots use the `ipympl` backend.

## Notes before running or publishing

- The TP2 notebook loads `sound.wav` from an old absolute path in one cell. Replace that path with the local `sound.wav` in `TP2-20251211/`.
- The TP4 and TP5 notebooks also contain old absolute paths to the `Sons/` folder. Update these to relative paths for a portable checkout.
- TP5 refers to variables created in TP4 (including `X`, `Q`, and `X_q_norm`), so it is not an independent start-to-finish notebook. Recreate those values or run the relevant TP4 cells in the same kernel first. Its reconstruction parameters should also be checked before interpreting results.
- These are educational notebooks, not a finished audio codec or a single-command application. The included music recordings may have separate rights; confirm permission before redistributing them. No license file is present.
