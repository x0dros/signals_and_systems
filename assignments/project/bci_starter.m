% ECE 302 Project - Mind-controlled drone (SSVEP brain-computer interface)
% Starter code for MATLAB R2019a or newer (base MATLAB only, no toolboxes).   Run:  bci_starter
% f arrives as a column of frequencies: use element-by-element operators .*  ./  .^  in every H.
% Files expected in ./data/ :
%   calibration_eeg.csv     time_s, eeg_uV   (one EEG channel, Oz, fs = 250 Hz)
%   calibration_labels.csv  onset_s, duration_s, command, flicker_Hz   (40 known trials)
%   mission_eeg.csv         time_s, eeg_uV   (secret flight: 15 commands, 4 s each, starting at t = 2, 6, 10, ... s)
% Fill in every block marked TODO (the local functions are at the bottom of this file).

FS = 250;
names = {'forward','left','right','land'};
freqs = [8 10 12 15];                        % flicker frequency of each command, Hz

cal = readmatrix('data/calibration_eeg.csv');   t = cal(:,1); x = cal(:,2);
lab = readtable('data/calibration_labels.csv', 'TextType', 'string');

% Part A: raw signal and its spectrum
show = t < 12;
figure; plot(t(show), x(show)); xlabel('t (s)'); ylabel('EEG (\muV)'); title('Raw EEG, first 12 s');
[f, A] = amplitude_spectrum(x, FS);
figure; semilogy(f, A); xlabel('f (Hz)'); ylabel('amplitude (\muV)'); title('Amplitude spectrum, calibration');

% Part B: clean it (fill in H_highpass, H_notch, H_lowpass below)
y = apply_H(x, FS, @(f) H_highpass(f) .* H_notch(f) .* H_lowpass(f));

% Part C: decode each calibration trial from its first W seconds
fprintf('accuracy, W = 2 s, cleaned: %.3f   raw: %.3f\n', accuracy(y, 2.0, lab, FS, names, freqs), accuracy(x, 2.0, lab, FS, names, freqs));
% TODO: confusion matrix at W = 1 s (rows = true command, columns = decoded command)

% Part E: accuracy against window length
% TODO: loop over W in [0.5 1 1.5 2 3 4 5], store accuracy(y, W, ...), and plot accuracy vs W

% Part D: the mission
mis = readmatrix('data/mission_eeg.csv');  ym = apply_H(mis(:,2), FS, @(f) H_highpass(f) .* H_notch(f) .* H_lowpass(f));
mission = cell(1,15);
for i = 0:14
    seg = ym(round((2+4*i)*FS)+1 : round((6+4*i)*FS));
    mission{i+1} = decode(seg, FS, names, freqs);
end
disp(mission);
flight = fly(mission);  fprintf('landing cell: (%d, %d)\n', flight(end,1), flight(end,2));
figure; plot(flight(:,1), flight(:,2), 'o-'); axis equal; grid on; title('Flight path');

% ============================================================================ local functions
function [f, A] = amplitude_spectrum(x, FS)
    % amplitude of each cosine in x, 2|X[k]|/N, at the bin frequencies k*FS/N, one-sided
    % (the k = 0 entry is the average value, |X[0]|/N)
    N = numel(x); X = fft(x(:)); K = floor(N/2) + 1;
    f = (0:K-1)' * FS / N;  A = 2*abs(X(1:K)) / N;  A(1) = A(1)/2;
end

function y = apply_H(x, FS, H)
    % filter by Y = H X (Lectures 16-17); H is a function of f (Hz), used for both signs of f
    N = numel(x); X = fft(x(:));                                    % x(:) makes it a column
    k = (0:N-1)'; f = k*FS/N; f(k > N/2) = f(k > N/2) - FS;      % frequencies of the DFT bins, -FS/2..FS/2
    Hf = H(abs(f)); Hf(f < 0) = conj(Hf(f < 0));                    % mirror pairs: H(-f) = H(f)*
    y = real(ifft(Hf .* X));
end

function H = H_highpass(f)
    % TODO: RC high-pass, cutoff near 1 Hz.  w = 2*pi*f;  remember ./ and .*
    H = ones(size(f));
end

function H = H_notch(f)
    % TODO: series RLC notch at 60 Hz (choose L, then C for 60 Hz, then R for the width)
    H = ones(size(f));
end

function H = H_lowpass(f)
    % TODO: low-pass, cutoff near 40 Hz (e.g. two RC stages in a row)
    H = ones(size(f));
end

function s = score(seg, f0, FS)
    % TODO: |sum seg .* exp(-j 2 pi f0 t)|^2  -- the projection onto frequency f0 (Lectures 14-15)
    seg = seg(:);  t = (0:numel(seg)-1)' / FS;     % both columns, so seg .* exp(...) is element by element
    s = 0;
end

function name = decode(seg, FS, names, freqs)
    s = arrayfun(@(f0) score(seg, f0, FS), freqs);
    [~, i] = max(s); name = names{i};
end

function a = accuracy(sig, W, lab, FS, names, freqs)
    % fraction of calibration trials decoded correctly from their first W seconds
    correct = 0;
    for k = 1:height(lab)
        i0 = round(lab.onset_s(k)*FS) + 1;
        guess = decode(sig(i0 : i0 + round(W*FS) - 1), FS, names, freqs);
        correct = correct + strcmp(guess, lab.command(k));
    end
    a = correct / height(lab);
end

function cells = fly(commands)
    % start at (0,0) facing north; forward: move 1; left/right: turn 90 degrees then move 1; land: stop
    pos = [0 0]; head = [0 1]; cells = pos;
    for i = 1:numel(commands)
        c = commands{i};
        if strcmp(c, 'land'), break; end
        if strcmp(c, 'left'),  head = [-head(2)  head(1)]; end
        if strcmp(c, 'right'), head = [ head(2) -head(1)]; end
        pos = pos + head; cells(end+1, :) = pos; %#ok<AGROW>
    end
end
