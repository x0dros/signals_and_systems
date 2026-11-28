"""
ECE 302 Project - Mind-controlled drone (SSVEP brain-computer interface)
Starter code. Needs only numpy and matplotlib.      Run:  python3 bci_starter.py

Files expected in ./data/ :
  calibration_eeg.csv     time_s, eeg_uV   (one EEG channel, Oz, fs = 250 Hz)
  calibration_labels.csv  onset_s, duration_s, command, flicker_Hz   (40 known trials)
  mission_eeg.csv         time_s, eeg_uV   (the secret flight: 15 commands, 4 s each,
                                            starting at t = 2, 6, 10, ... s)
Fill in every block marked TODO.
"""
import numpy as np
import matplotlib.pyplot as plt

FS = 250                                   # samples per second
COMMANDS = {"forward": 8.0, "left": 10.0, "right": 12.0, "land": 15.0}   # flicker frequency, Hz


# ----------------------------------------------------------------------------- loading
def load_eeg(path):
    a = np.loadtxt(path, delimiter=",", skiprows=1)
    return a[:, 0], a[:, 1]                # time (s), EEG (microvolts)

def load_labels(path):
    rows = np.genfromtxt(path, delimiter=",", skip_header=1, dtype=None, encoding=None)
    return [(float(r[0]), float(r[1]), str(r[2])) for r in rows]   # (onset_s, duration_s, command)


# ----------------------------------------------------------------------------- tools you may use as they are
def amplitude_spectrum(x):
    """One-sided amplitude spectrum: the amplitude of each cosine in x, 2|X[k]|/N,
    at the bin frequencies k*FS/N (the k = 0 entry is the average value, |X[0]|/N)."""
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / FS)
    A = 2 * np.abs(X) / len(x)
    A[0] /= 2
    return f, A

def apply_H(x, H):
    """Filter x by Y = H X (Lectures 16-17): DFT, multiply every frequency by H(f), transform back.
    H is a function of f in Hz that returns a complex number (or an array of them)."""
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / FS)
    return np.fft.irfft(H(f) * X, len(x))


# ----------------------------------------------------------------------------- Part B: your filters
# Each function takes frequencies f (Hz, a numpy array) and returns H at those frequencies.
# Use the formulas of Lectures 16-17 (RC low-pass / high-pass, RLC notch). w = 2*pi*f.

def H_highpass(f):
    # TODO: RC high-pass with a cutoff near 1 Hz
    return np.ones_like(f, dtype=complex)

def H_notch(f):
    # TODO: series RLC notch at 60 Hz (choose L, then C for 60 Hz, then R for the width)
    return np.ones_like(f, dtype=complex)

def H_lowpass(f):
    # TODO: low-pass with a cutoff near 40 Hz (e.g. two RC stages in a row)
    return np.ones_like(f, dtype=complex)

def clean(x):
    return apply_H(x, lambda f: H_highpass(f) * H_notch(f) * H_lowpass(f))


# ----------------------------------------------------------------------------- Part C: decoding
def score(segment, f0):
    """How much of frequency f0 (Hz) is in this segment: the size of its projection
    onto the basis vector e^{j 2 pi f0 t} (Lectures 14-15)."""
    t = np.arange(len(segment)) / FS
    # TODO: return |sum segment * e^{-j 2 pi f0 t}|^2   (later: add the same at 2*f0)
    return 0.0

def decode(segment):
    names = list(COMMANDS)
    scores = [score(segment, COMMANDS[n]) for n in names]
    return names[int(np.argmax(scores))]


# ----------------------------------------------------------------------------- Part D: flying the drone
def fly(commands):
    """Start at (0, 0) facing north. forward: move 1 cell. left/right: turn 90 degrees, then move 1 cell.
    land: stop. Returns the list of visited cells."""
    pos, head, path = np.array([0, 0]), np.array([0, 1]), [(0, 0)]
    for c in commands:
        if c == "land":
            break
        if c == "left":
            head = np.array([-head[1], head[0]])
        if c == "right":
            head = np.array([head[1], -head[0]])
        pos = pos + head
        path.append(tuple(int(v) for v in pos))
    return path


if __name__ == "__main__":
    t, x = load_eeg("data/calibration_eeg.csv")
    labels = load_labels("data/calibration_labels.csv")

    # Part A: look at the raw signal and its spectrum
    plt.figure(figsize=(11, 3)); show = t < 12
    plt.plot(t[show], x[show], lw=0.7); plt.xlabel("t (s)"); plt.ylabel("EEG (uV)"); plt.title("Raw EEG, first 12 s")
    f, A = amplitude_spectrum(x)
    plt.figure(figsize=(11, 3)); plt.semilogy(f, A, lw=0.6); plt.xlabel("f (Hz)"); plt.ylabel("amplitude (uV)")
    plt.title("Amplitude spectrum of the whole calibration recording")

    # Part B: clean it (fill in the H functions above first)
    y = clean(x)

    # Part C: decode each calibration trial from its first W seconds
    def accuracy(signal, W):
        correct = 0
        for onset, dur, cmd in labels:
            i0 = int(onset * FS)
            correct += (decode(signal[i0:i0 + int(W * FS)]) == cmd)
        return correct / len(labels)
    print("accuracy, W = 2 s, cleaned:", accuracy(y, 2.0), "  raw:", accuracy(x, 2.0))
    # TODO: confusion matrix at W = 1 s (rows = true command, columns = decoded command)

    # Part E: accuracy against window length
    # TODO: loop over W in [0.5, 1, 1.5, 2, 3, 4, 5], store accuracy(y, W), and plot accuracy vs W

    # Part D: the mission
    tm, xm = load_eeg("data/mission_eeg.csv")
    ym = clean(xm)
    mission = [decode(ym[int((2 + 4 * i) * FS):int((6 + 4 * i) * FS)]) for i in range(15)]
    print("decoded mission:", mission)
    path = fly(mission)
    print("landing cell:", path[-1])
    plt.figure(figsize=(4, 4)); px, py = zip(*path); plt.plot(px, py, "o-"); plt.axis("equal"); plt.grid(True)
    plt.title("Flight path")
    plt.show()
