"""
ECE 302 - HW4 Problem 5 starter: an RC low-pass filter, simulated, and checked against |H|.
Needs only numpy and matplotlib.   Run:  python3 hw04_rc_filter.py
"""
import numpy as np
import matplotlib.pyplot as plt

RC = 1e-3                 # time constant in seconds (R = 1 kOhm, C = 1 uF)
fs = 1_000_000            # simulation steps per second (dt = 1 microsecond)
dt = 1 / fs
t = np.arange(0, 0.2, dt) # 0.2 s of signal

# Input: a 50 Hz note (amplitude 1) and a 5 kHz whine (amplitude 0.5)
x = np.cos(2*np.pi*50*t) + 0.5*np.cos(2*np.pi*5000*t)

# Simulate the circuit rule  RC*y' + y = x  one small step at a time:
#   y' = (x - y)/RC   =>   y[n] = y[n-1] + dt*(x[n-1] - y[n-1])/RC
y = np.zeros_like(x)
for n in range(1, len(t)):
    y[n] = y[n-1] + dt*(x[n-1] - y[n-1])/RC

# Keep only the last 0.1 s (the start-up transient has died out by then: 0.1 s = 100 RC)
keep = t >= 0.1
tk, xk, yk = t[keep], x[keep], y[keep]

def amplitude(sig, f0):
    """Amplitude of the cosine at frequency f0 (Hz) inside sig, read from the FFT: 2|X[k]|/N."""
    N = len(sig)
    X = np.fft.rfft(sig)
    f = np.fft.rfftfreq(N, dt)
    k = np.argmin(abs(f - f0))
    return 2*abs(X[k])/N

# ---- (b) TODO: compute the predicted |H| at 50 Hz and 5 kHz from H = 1/(1 + j w RC),
#           and print measured vs predicted output amplitudes.
for f0, A_in in ((50, 1.0), (5000, 0.5)):
    measured = amplitude(yk, f0)
    predicted = None   # <-- replace None by A_in * |H(j 2 pi f0)|
    print(f"{f0:6d} Hz: input amplitude {A_in}, measured output {measured:.4f}, predicted {predicted}")

# ---- (a) plot input and output over the last 40 ms
show = tk >= 0.16
plt.figure(figsize=(10, 3.5))
plt.plot(tk[show]*1e3, xk[show], lw=0.7, label="input x")
plt.plot(tk[show]*1e3, yk[show], lw=2, label="output y")
plt.xlabel("t (ms)"); plt.legend(); plt.title(f"RC low-pass, RC = {RC*1e3:g} ms")
plt.tight_layout(); plt.savefig("hw04_p5.png", dpi=150); plt.show()
