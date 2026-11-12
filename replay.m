% Regenerate Table 4 of Oyebamiji, Abdulsalami & Semire, Data in Brief 32 (2020) 106195.
% Runs in MATLAB and GNU Octave. MATLAB's startup stream (rng('default'), Mersenne Twister
% seed 5489) is loaded in Octave from mt19937_seed5489_state.txt.
if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end
pic50 = [5.0132 5.0132 4.6020 4.5228 4.2218 4.2596 4.3979 4.1870 4.3979 4.2218 ...
         4.0457 4.0457 4.1870 4.0705 4.6989 4.8239]';
residue = 0.03 * rand(16, 1);   % 'Residue'
bpnn = pic50 - residue;         % 'BPNN' (predicted)
pub_res = [0.024442 0.027174 0.00381 0.027401 0.018971 0.002926 0.008355 0.016406 ...
           0.028725 0.028947 0.004728 0.029118 0.028715 0.014561 0.024008 0.004257]';
pub_bpnn = [4.988758 4.986026 4.59819 4.495399 4.202829 4.256674 4.389545 4.170594 ...
            4.369175 4.192853 4.040972 4.016582 4.158285 4.055939 4.674892 4.819643]';
k1 = nnz(abs(pub_res - residue) <= 5e-7);
k2 = nnz(abs(pub_bpnn - bpnn) <= 5e-7);
fprintf('Table 4 ''Residue'': %d of 16 cells reproduced\n', k1);
fprintf('Table 4 ''BPNN'': %d of 16 cells reproduced\n', k2);
fprintf('%d of 32 Table 4 cells reproduced in MATLAB/Octave.\n', k1 + k2);
