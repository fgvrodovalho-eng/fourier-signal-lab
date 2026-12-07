"""Inspect real Fourier coefficients from one uniformly sampled period."""
import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def analyze(kind, samples, harmonics):
    if samples < 4 or samples % 2 or not 1 <= harmonics < samples // 2:
        raise ValueError("Use an even sample count >= 4 and 1 <= harmonics < samples/2.")
    phase = np.arange(samples) / samples
    if kind == "square":
        signal = np.where(phase < 0.5, 1.0, -1.0)
    elif kind == "triangle":
        signal = 1.0 - 4.0 * np.abs(phase - 0.5)
    elif kind == "sine":
        signal = np.sin(2 * np.pi * phase)
    else:
        raise ValueError(f"Unknown waveform: {kind}")
    coefficients = np.fft.rfft(signal) / samples
    truncated = coefficients.copy()
    truncated[harmonics + 1:] = 0
    reconstruction = np.fft.irfft(truncated * samples, n=samples)
    return phase, signal, coefficients[:harmonics + 1], reconstruction


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--wave", choices=["square", "triangle", "sine"], default="square")
    parser.add_argument("--samples", type=int, default=4096)
    parser.add_argument("--harmonics", type=int, default=9)
    parser.add_argument("--output", type=Path, default=Path("spectrum.png"))
    args = parser.parse_args()
    try:
        phase, signal, coefficients, approx = analyze(args.wave, args.samples, args.harmonics)
    except ValueError as error:
        parser.error(str(error))
    amplitudes = 2 * np.abs(coefficients)
    amplitudes[0] = abs(coefficients[0])
    rmse = np.sqrt(np.mean((signal - approx) ** 2))
    print(f"DC mean: {coefficients[0].real:.6f}; fundamental peak: {amplitudes[1]:.6f}; RMSE: {rmse:.6f}")
    fig, (time, spectrum) = plt.subplots(2, 1, figsize=(8, 6), constrained_layout=True)
    time.plot(phase, signal, label="Sampled waveform", alpha=0.6)
    time.plot(phase, approx, label=f"Through harmonic {args.harmonics}")
    time.set(xlabel="Time / period", ylabel="Amplitude", title=f"{args.wave.title()} wave reconstruction")
    time.legend()
    spectrum.stem(np.arange(len(amplitudes)), amplitudes)
    spectrum.set(xlabel="Harmonic order (0 = DC)", ylabel="One-sided peak magnitude")
    fig.savefig(args.output)
    plt.close(fig)


if __name__ == "__main__":
    main()
