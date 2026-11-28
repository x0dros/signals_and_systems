"""
ECE 302 Project - BONUS: your decoder on real brain recordings.
Needs numpy, matplotlib and scipy (for reading .mat files).   Run:  python3 real_data_starter.py

Data: the Tsinghua SSVEP benchmark (Wang, Chen, Gao, Gao, IEEE Trans. Neural Systems and
Rehabilitation Engineering, vol. 25, no. 10, 2017).  Download page:
    https://bci.med.tsinghua.edu.cn/download.html  (section "Benchmark Dataset")
Download ONE subject file (for example S1.mat.7z, then unpack it to S1.mat) and Freq_Phase.mat,
and put both in ./real_data/.  Also download 64-channels.loc (electrode names and positions).

What is inside S1.mat:  data  with shape (64, 1500, 40, 6)
    64 electrodes  x  1500 samples (6 s at 250 Hz)  x  40 flicker targets  x  6 repetitions ("blocks")
    Each 6 s trial = 0.5 s before the flicker starts + 5 s of flicker + 0.5 s after.
Freq_Phase.mat holds  freqs  (the flicker frequency of each of the 40 targets, 8.0 to 15.8 Hz).
The recording was made in China (mains 50 Hz); a 50 Hz notch was already applied during recording.
Subject files come as S1.mat.7z (~106 MB): unpack with 7-Zip / Keka / The Unarchiver, or  pip install py7zr.

This file reuses your clean() and decode() from bci_starter.py, so finish those first.
"""
import numpy as np
import matplotlib.pyplot as plt
from scipy.io import loadmat
from bci_starter import FS, COMMANDS, clean, decode, amplitude_spectrum

OZ = 62 - 1                # 64-channels.loc: 61 = O1, 62 = Oz, 63 = O2; Python counts from 0
START = int((0.5 + 0.14) * FS)   # flicker starts at 0.5 s; the brain answers about 0.14 s later

data = loadmat("real_data/S1.mat")["data"]            # (64, 1500, 40, 6)
freqs = loadmat("real_data/Freq_Phase.mat")["freqs"].ravel()

# Our four commands are four of the 40 targets: find which target number has each frequency
target = {name: int(np.argmin(np.abs(freqs - f))) for name, f in COMMANDS.items()}
print("target index of each command:", target)

# Build the trial list: 4 commands x 6 blocks = 24 labelled trials from electrode Oz
trials = []                                         # (signal, true command)
for name, k in target.items():
    for b in range(data.shape[3]):
        trials.append((data[OZ, :, k, b].astype(float), name))

# Look: spectrum of one real trial (compare with your synthetic spectrum)
sig, name = trials[0]
f, A = amplitude_spectrum(sig[START:START + 5 * FS])
plt.figure(figsize=(10, 3)); plt.plot(f, A, lw=0.8); plt.xlim(0, 60)
plt.xlabel("f (Hz)"); plt.ylabel("amplitude (uV)"); plt.title(f"Real trial, command '{name}' ({COMMANDS[name]} Hz), electrode Oz")

# TODO 1: for W in [0.5, 1, 1.5, 2, 3, 4, 5], decode every trial from  clean(sig)[START : START + W*FS]
#         and compute the accuracy. Plot it on the same axes as your synthetic accuracy curve.
# TODO 2: repeat for two or three more subjects (S2.mat, ...) if you can, and report the spread.
# TODO 3 (optional): average electrodes O1, Oz, O2 (61, 62, 63 in the .loc file, so 60, 61, 62 in Python) before decoding.
#         Does it help? Why might adding electrodes help?

plt.show()
