# Signals and Systems: an intuition-first course with interactive tools

Course materials for **ECE 302 — Linear System Analysis** (Old Dominion University, Fall 2026), by **Nicolas Barati**.

A one-semester, first course in continuous-time signals and systems for undergraduates seeing the subject for the first time. Every idea is motivated before it is used, every example is worked with explicit arithmetic, and almost every lecture comes with a browser-based interactive tool; the computer problems come with Python starter code.

What makes these materials different:

- **Fourier as projection.** The Fourier transform is built from the dot product: projection onto basis vectors in 2 and 3 dimensions, then N samples (the DFT), then a signal with a value at every instant, and finally the window growing to infinity. No formula is pulled out of a hat. ([Lectures 14–15](lectures/lecture14_15))
- **Interactive tools.** 19 single-file HTML labs (convolution, impulse responses, stability, circuits, filters, sampling, Fourier projection). No install: open the file in a browser. ([tools/](tools))
- **A full class project.** *Fly a drone with your mind*: decode a steady-state visual evoked potential (SSVEP) brain–computer interface signal into drone commands using filters and the Fourier projection, with synthetic data, Python and MATLAB starters, and a bonus on real EEG recordings. ([assignments/project](assignments/project))

## Contents

### Lectures ([lectures/](lectures))

Each folder holds the slides (PDF) and, where present, a worked-examples handout or board-work examples.

| | topic |
|---|---|
| [LA refresher](lectures/la_refresher) | vectors, matrices as transformations, determinants, eigenvectors |
| [1](lectures/lecture01) | course overview; sinusoids and complex exponentials |
| [2](lectures/lecture02) | signal models: steps, ramps, impulses, exponentials; energy vs. power |
| [3](lectures/lecture03) | signal operations: shifting, scaling, reversal, symmetry, periodicity |
| [4](lectures/lecture04) | signal classification and the sifting property |
| [5](lectures/lecture05) | systems and their properties |
| [6](lectures/lecture06) | LTI systems: why one kick tells you everything |
| [7](lectures/lecture07) | convolution: the flip-and-slide picture |
| [8](lectures/lecture08) | convolution clinic, the algebra of convolution, and Python |
| [9](lectures/lecture09) | total response: zero-input, zero-state, characteristic equation |
| [10](lectures/lecture10) | natural and forced response; BIBO stability |
| [11](lectures/lecture11) | worked circuits: RC and RLC, step and impulse responses |
| [Midterm review](lectures/midterm_review) | Lectures 1–11 review deck and study map |
| [Fourier through vectors](lectures/fourier_vectors) | board plan: from R² to the Fourier integral |
| [14–15](lectures/lecture14_15) | Fourier as projection: from R² to the Fourier transform (slides, study notes, study guide, worked examples) |
| [16](lectures/lecture16) | Y = HX at work: Fourier pairs, a sinusoid through a system, RC low-pass and high-pass |
| [17](lectures/lecture17) | decibels and Bode plots, filters in a row, impedance, RLC band-pass and notch, what phase does, moving average |
| [18](lectures/lecture18) | sampling: aliasing, spectrum copies, the sampling theorem, anti-aliasing, the DFT revisited; AM radio and OFDM |
| [Final review](lectures/final_review) | Lectures 14–18 review deck: the problem types with plans and worked steps, a true/false warm-up, and a practice sheet that combines projection and sampling |
| [Synthesis](lectures/final_review) | one number, three faces: the bridge to state space and control; Parseval (energy is the same in time and frequency) |

### Homework and project ([assignments/](assignments))

Six homework sets (PDF), with Python starter scripts for the computer problems, and the class project with its data and Python and MATLAB starters. **Solutions are not included** (see below). To set up Python for the starter scripts, see [SETUP_python.md](SETUP_python.md).

### Interactive tools ([tools/](tools))

| topic | tools |
|---|---|
| complex exponentials, linear algebra | `helix_shadow_explorer.html` (a rotating phasor as a helix and its sine/cosine shadows), `linear_map_explorer.html` (2×2 matrices and eigenvectors) |
| signals | `build_a_signal.html` (signals from steps and ramps), `impulse_as_limit.html`, `sifting_explorer.html` |
| systems and convolution | `system_property_tester.html`, `impulse_response_builder.html`, `measure_h.html` (measure a black box), `convolution_explorer.html` (flip and slide), `properties_lab.html` |
| differential equations and stability | `total_response_lab.html`, `stability_lab.html`, `s_plane_waveform.html`, `pole_zero_explorer.html`, `circuit_lab.html` (RC and RLC) |
| Fourier | `fourier_projection_lab.html` (the DFT as projection), `fourier_series_builder.html` |
| filters and sampling | `filter_lab.html` (RC, RLC, notch, moving average, in dB, with sound), `sampling_lab.html` (aliasing, spectrum copies, the wagon wheel, with sound) |

Each tool is one self-contained HTML file: download it and open it in any browser.

## What is not here

- **Solutions** to the homework and the project, and the project's answer key and data generator. If you teach a similar course and would like them, get in touch.
- Exams and anything related to students or grades.
- The LaTeX sources and figure scripts.

## License

- Slides, notes, handouts and homework (the PDFs): [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). You may share and adapt them for non-commercial use, with credit, under the same license.
- Code (Python, MATLAB, HTML tools): MIT License.

See [LICENSE.md](LICENSE.md).

## Citing

> Nicolas Barati, *ECE 302 — Linear System Analysis: course materials*, Old Dominion University, 2026. https://github.com/x0dros/signals_and_systems

The real EEG data used in the project bonus are not redistributed here; they come from the Tsinghua SSVEP benchmark (Y. Wang, X. Chen, X. Gao, S. Gao, *IEEE Trans. Neural Systems and Rehabilitation Engineering*, vol. 25, no. 10, 2017), available from the Tsinghua BCI group.
