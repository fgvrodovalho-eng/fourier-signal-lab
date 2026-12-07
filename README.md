# Fourier Signal Lab

How many harmonics does it take to approximate a square wave? A Signals and Systems study project comparing a sampled waveform with its truncated Fourier series. The program produces a reconstruction plot, a one-sided magnitude spectrum and a numerical RMS error.

```sh
python -m pip install -r requirements.txt
python fourier.py --wave square --harmonics 9 --output square.png
python fourier.py --wave sine --harmonics 1 --output sine.png
```

![Square wave reconstructed through harmonic nine, with its magnitude spectrum](example.svg)

**Read the results.** One cycle is sampled without repeating its endpoint. The coefficients come from the normalized real FFT. Harmonic order 1 represents the fundamental frequency; order 3 is three times that frequency. Nonzero retained bins are doubled for a one-sided peak magnitude spectrum. The DC bin is shown as an absolute magnitude; the terminal prints the signed mean.

For a symmetric unit square wave, the fundamental peak approaches 4/π ≈ 1.27324, even harmonics vanish, and additional odd harmonics sharpen the transitions. Compare orders 1, 9 and 31 to see how RMS error decreases while overshoot persists near a jump. A unit sine reconstructed with one harmonic has zero RMS error up to floating-point precision.

The waveforms are generated examples. Use `--wave triangle` for a continuous waveform or `--samples` to change the even sample count. Harmonic orders must stay below Nyquist.
