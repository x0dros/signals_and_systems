# ECE 302 — Python Setup Guide

You need **Python** for the homework computer problems and the class project
(MATLAB works too for the project).

> No install at all? See **Part 3 (Google Colab)**: it runs in your browser.

---

## Part 1 — Python (required)

We recommend **Anaconda** (or the lighter **Miniconda**): it bundles Python plus NumPy,
SciPy, and Matplotlib, which is everything the course scripts need.

### Windows
1. Download the **Anaconda** installer from <https://www.anaconda.com/download>.
2. Run it. Accept the defaults. (You do **not** need admin rights for a "Just Me" install.)
3. Open **Anaconda Prompt** from the Start menu.

### macOS
1. Download the **Anaconda** installer (choose the **Apple Silicon** version for M1/M2/M3,
   or **Intel** for older Macs) from <https://www.anaconda.com/download>.
2. Run the installer, accept defaults.
3. Open **Terminal**.

### Linux (Debian/Ubuntu)
```bash
# download the installer from anaconda.com, then:
bash ~/Downloads/Anaconda3-*-Linux-x86_64.sh
# accept the license, let it run "conda init", then restart your shell
```

### Verify (all platforms)
```bash
python --version          # should print Python 3.x
python -c "import numpy, scipy, matplotlib; print('core OK')"
```

### If you use plain Python (not Anaconda)
Install the packages yourself:
```bash
pip install numpy scipy matplotlib
```

### Run a starter script
```bash
cd path/to/assignments/hw04
python hw04_rc_filter.py
```

---

## Part 2 — Common errors

| Symptom | Cause | Fix |
|---|---|---|
| `ModuleNotFoundError: numpy/matplotlib` | Wrong Python or environment | Use the Anaconda Prompt or your activated environment; `pip install numpy matplotlib` |
| `FileNotFoundError: data/...` (project) | Script run from another folder | Run it from the folder that holds `data/` |
| No plot window appears | Script run without a display (e.g. on a server) | Save the figures with `plt.savefig(...)` instead of `plt.show()` |

---

## Part 3 — Zero-install option: Google Colab

1. Go to <https://colab.research.google.com> and start a new notebook.
2. Upload the `.py` you need (or paste its code into a cell), along with any data files.
3. NumPy, SciPy and Matplotlib are already installed.
