"""
ECE 302 - HW5 Problem 5 starter: Bode plots, and filtering by Y = H X with the FFT.
Needs only numpy and matplotlib.   Run:  python3 hw05_filters.py
"""
import numpy as np
import matplotlib.pyplot as plt

# ---------------- Part (a): Bode magnitude plots ----------------
f = np.logspace(0, 4, 2000)            # 1 Hz to 10 kHz, log spaced
w = 2*np.pi*f

RC = 1e-3
H_rc = 1/(1 + 1j*w*RC)                  # RC low-pass
H_rc2 = H_rc**2                         # two RC stages in a row

L = 0.2                                 # notch inductor, henries (Problem 3)
C = None                                # <-- your C from Problem 3(b), in farads (e.g. 47e-6 for 47 uF)
R = None                                # <-- your R from Problem 3(c), in ohms
if C is None or R is None:
    raise SystemExit("Type your C and R from Problem 3 into the lines C = None and R = None first.")
H_notch = (1 - w**2*L*C) / (1 - w**2*L*C + 1j*w*R*C)

def dB(H):
    return 20*np.log10(np.maximum(abs(H), 1e-12))

plt.figure(figsize=(10, 4))
plt.semilogx(f, dB(H_rc), label="RC low-pass")
plt.semilogx(f, dB(H_rc2), label="two RC stages")
plt.semilogx(f, dB(H_notch), label="RLC notch at 50 Hz")
plt.axhline(-3, ls=":", color="gray")
plt.ylim(-80, 5); plt.xlabel("f (Hz)"); plt.ylabel("|H| (dB)"); plt.legend(); plt.grid(True, which="both", alpha=0.3)
plt.tight_layout(); plt.savefig("hw05_bode.png", dpi=150)

# ---------------- Part (b): filter a signal by Y = H X ----------------
fs = 10_000                              # samples per second
t = np.arange(0, 1.0, 1/fs)              # exactly 1 s: every tone below fits a whole number of cycles
x = np.cos(2*np.pi*5*t) + np.cos(2*np.pi*120*t) + 0.8*np.cos(2*np.pi*50*t)   # 5 Hz + 120 Hz wanted, 50 Hz hum

X = np.fft.rfft(x)                       # the DFT of Lectures 14-15: how much of each frequency
fk = np.fft.rfftfreq(len(x), 1/fs)       # the frequency (Hz) of each DFT bin
wk = 2*np.pi*fk

# TODO: build H at the bin frequencies wk (same notch formula as above, with wk instead of w)
Hk = np.ones_like(wk, dtype=complex)     # <-- replace this line

Y = Hk * X                               # Y = H X, one multiplication per frequency
y = np.fft.irfft(Y, n=len(x))            # back to time

def amplitude(sig, f0):
    S = np.fft.rfft(sig); k = np.argmin(abs(fk - f0)); return 2*abs(S[k])/len(sig)

for f0 in (5, 50, 120):
    print(f"{f0:4d} Hz: in {amplitude(x, f0):.4f}   out {amplitude(y, f0):.4f}")

show = t < 0.4
plt.figure(figsize=(10, 3.5))
plt.plot(t[show], x[show], lw=0.8, label="input")
plt.plot(t[show], y[show], lw=2, label="output")
plt.xlabel("t (s)"); plt.legend(); plt.tight_layout(); plt.savefig("hw05_notch.png", dpi=150)
plt.show()
