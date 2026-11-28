% ECE 302 Project - BONUS: your decoder on real brain recordings (MATLAB).   Run:  real_data_starter
% Data: the Tsinghua SSVEP benchmark (Wang, Chen, Gao, Gao, IEEE TNSRE vol. 25 no. 10, 2017).
% Download page:  https://bci.med.tsinghua.edu.cn/download.html  (section "Benchmark Dataset")
% Download ONE subject file (e.g. S1.mat.7z, unpacked to S1.mat) and Freq_Phase.mat into ./real_data/,
% and 64-channels.loc (electrode names and positions).
%   data  is 64 electrodes x 1500 samples (6 s at 250 Hz) x 40 targets x 6 blocks
%   each trial = 0.5 s before the flicker + 5 s of flicker + 0.5 s after
%   freqs (in Freq_Phase.mat) = flicker frequency of each of the 40 targets, 8.0 to 15.8 Hz
%   recorded in China (mains 50 Hz); a 50 Hz notch was already applied during recording
%   subject files come as S1.mat.7z (~106 MB): unpack with 7-Zip / Keka / The Unarchiver first
% Needs MATLAB R2019a or newer.
% Copy your finished H_highpass, H_notch, H_lowpass, score, decode, apply_H, amplitude_spectrum
% functions from bci_starter.m to the bottom of this file (MATLAB local functions are per file).

FS = 250;
names = {'forward','left','right','land'};  cmdf = [8 10 12 15];
OZ = 62;                                    % 64-channels.loc: 61 = O1, 62 = Oz, 63 = O2
START = round((0.5 + 0.14)*FS) + 1;         % flicker starts at 0.5 s; brain answers ~0.14 s later

S = load('real_data/S1.mat');  data = S.data;          % 64 x 1500 x 40 x 6
F = load('real_data/Freq_Phase.mat');  freqs = F.freqs(:);
target = arrayfun(@(f) find(abs(freqs - f) == min(abs(freqs - f)), 1), cmdf);
disp(table(names', cmdf', target', 'VariableNames', {'command','Hz','target'}));

% trial list: 4 commands x 6 blocks = 24 labelled trials from Oz
sigs = {}; truth = {};
for c = 1:4
    for b = 1:size(data, 4)
        sigs{end+1} = double(squeeze(data(OZ, :, target(c), b)))'; %#ok<SAGROW>
        truth{end+1} = names{c};                                    %#ok<SAGROW>
    end
end

% Look: spectrum of one real trial
seg = sigs{1}(START : START + 5*FS - 1);
[f, A] = amplitude_spectrum(seg, FS);
figure; plot(f, A); xlim([0 60]); xlabel('f (Hz)'); ylabel('amplitude (\muV)');
title(sprintf('Real trial, command %s, electrode Oz', truth{1}));

% TODO 1: for W in [0.5 1 1.5 2 3 4 5], clean each trial, decode sig(START : START + W*FS - 1),
%         compute accuracy, and plot it next to your synthetic accuracy curve.
% TODO 2: repeat for two or three more subjects if you can, and report the spread.
% TODO 3 (optional): average electrodes O1, Oz, O2 (61, 62, 63) before decoding. Does it help? Why?

% ---- paste your local functions from bci_starter.m below this line ----
