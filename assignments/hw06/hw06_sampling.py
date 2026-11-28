"""
ECE 302 - HW6 Problem 5 starter: sampling, aliasing, and the DFT.
Needs only numpy and matplotlib.   Run:  python3 hw06_sampling.py
"""
import numpy as np
import matplotlib.pyplot as plt

def peak_frequency(f_tone, fs, duration=0.1):
    """Sample cos(2 pi f_tone t) at fs for `duration` seconds and return the frequency (Hz)
    of the largest DFT bin between 0 and fs/2."""
    n = np.arange(int(round(fs*duration)))
    x = np.cos(2*np.pi*f_tone*n/fs)
    X = np.fft.rfft(x)                         # bins 0 .. N/2
    f_bins = np.fft.rfftfreq(len(x), 1/fs)     # bin k sits at k*fs/N Hz
    return f_bins[np.argmax(abs(X))]

# ---- (a) one tone
fs = 10_000
print("7 kHz sampled at 10 kHz shows up at", peak_frequency(7000, fs), "Hz")

# ---- (b) TODO: sweep the tone from 0 to 25 kHz in steps of 250 Hz, store peak_frequency(f, fs)
#           for each, and plot "frequency seen" against "true frequency".
f_true = np.arange(0, 25001, 250)
f_seen = np.zeros_like(f_true, dtype=float)   # <-- fill this in with a loop
plt.figure(figsize=(9, 3.6))
plt.plot(f_true/1000, f_seen/1000, "o-", ms=3)
plt.axvline(fs/2/1000, ls=":", color="gray")
plt.xlabel("true frequency (kHz)"); plt.ylabel("frequency seen (kHz)")
plt.title(f"Sampling at fs = {fs/1000:g} kHz"); plt.tight_layout(); plt.savefig("hw06_fold.png", dpi=150)

# ---- (c) the DFT repeats every N bins: compare X[k] and X[k+N] from the definition
rng = np.random.default_rng(302)
N = 16
x = rng.standard_normal(N)
n = np.arange(N)
def dft_bin(x, k):
    return np.sum(x*np.exp(-2j*np.pi*k*n/N))
for k in (2, 5):
    print(f"k={k}: X[k] = {dft_bin(x, k):.4f},  X[k+N] = {dft_bin(x, k+N):.4f},  X[N-k] = {dft_bin(x, N-k):.4f}")
plt.show()
