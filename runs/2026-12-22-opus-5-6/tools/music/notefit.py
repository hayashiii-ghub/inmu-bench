# ひずんだ音の一打ごとに、鳴っている音(1〜3個)とその強さの割合を選ぶ
import re, ast, json, itertools, numpy as np
from scipy.io import wavfile
from scipy.optimize import nnls
from scipy.ndimage import uniform_filter1d
SR, T0, SP = 44100, 4.189, 60 / 133; D = wavfile.read('other.wav')[1].astype(float); N = 1 << 16; f = np.fft.rfftfreq(N, 1 / SR); u = (f > 120) & (f < 3000); fu = f[u]; NN = 'C C# D D# E F F# G G# A A# B'.split(); MID = list(range(46, 73)); nm = lambda m: NN[m % 12] + str(m // 12 - 1)
ev = ast.literal_eval(re.search(r'STABS = (\[\[.*\]\]);', open('data2.js').read()).group(1)); out = []
for e in ev:
    a, b = int((T0 + (e[0] + .02) * SP) * SR), int((T0 + (e[0] + e[1] - .03) * SP) * SR); y = D[a:b]; w = np.hanning(len(y))[:, None]; A = np.sqrt((np.abs(np.fft.rfft(y * w, N, axis=0)) ** 2).mean(1))[u]
    E = np.sqrt(uniform_filter1d(A ** 2, int(500 * N / SR))) + 1e-9; Y = np.minimum(A / E, 3); bw = 1.44 * SR / len(y) / 2.355 * 1.25; wt = fu ** -.35
    C = []
    for m in MID:
        g = 440 * 2 ** ((m - 69) / 12); t = np.zeros(len(fu)); h = 1
        while g * h < 3000: t += np.exp(-.5 * ((fu - g * h) / bw) ** 2); h += 1
        C.append(t)
    C = np.array(C).T * wt[:, None]; Yw = (Y - np.median(Y)).clip(0) * wt; best = None; G = C.T @ C; q = C.T @ Yw; y2 = Yw @ Yw; pick = []
    single = sorted(range(len(MID)), key=lambda i: -(q[i] ** 2 / G[i, i]))[:12]
    for k in (1, 2, 3):
        for S in itertools.combinations(sorted(single), k):
            S = list(S); c, r = nnls(np.linalg.cholesky(G[np.ix_(S, S)] + 1e-9 * np.eye(k)).T, np.linalg.solve(np.linalg.cholesky(G[np.ix_(S, S)] + 1e-9 * np.eye(k)), q[S])); r2 = y2 - 2 * c @ q[S] + c @ G[np.ix_(S, S)] @ c; s = r2 / y2 + .035 * k
            if min(c) > .2 * max(c) and (best is None or s < best[0]): best = (s, r2 / y2, [(MID[i], v) for i, v in zip(S, c)])
    s, r, ns = best; top = max(v for _, v in ns); ns = [(m, int(round(20 * np.log10(v / top)))) for m, v in ns]; out.append(ns); print('%5.2f 残り%.0f%%  ' % (e[0], 100 * r) + ' '.join('%s:%d' % (nm(m), v) for m, v in ns), end=' | ' if len(out) % 3 else '\n')
json.dump(out, open('notes.json', 'w')); print()
