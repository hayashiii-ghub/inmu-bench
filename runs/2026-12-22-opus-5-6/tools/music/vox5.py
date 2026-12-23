# 歌の当てはめ(3回目)。先に口の形の動き(響きの山の位置と強さ)を読み、要所を選んでから音で合わせる
#   vox5.py 名前 始め拍 終わり拍 要所/拍 ゆらぎ% [拍:高さ ...]
import os, sys, math, time, numpy as np, torch
from scipy.io import wavfile
from scipy.ndimage import median_filter, uniform_filter1d, maximum_filter1d
name, b0, b1, DEN, JIT = sys.argv[1], *map(float, sys.argv[2:6]); JIT /= 100; torch.manual_seed(1); torch.set_num_threads(2); t0 = time.time()
CAST = [(-7, .985, .7, 0), (8, 1.015, .7, .02)] if name[0] == 'c' else [(0, 1, .92, 0), (-18, .975, .31, .025), (16, 1.025, .31, .04)] if name[:2] in ('p4', 'p5', 'p6') or name[0] == 'k' else [(0, 1, 1, 0)]
SR, T0, SP, HOP = 44100, 4.2031, 60 / 133, 220; OUT = os.environ.get('OUT', 'v5'); IT = int(os.environ.get('ITN', 0)) or (170 if len(CAST) > 1 else 260)
x = wavfile.read('vocals.wav')[1].mean(1); a = int((T0 + b0 * SP) * SR); L = int((b1 - b0) * SP * SR) // HOP * HOP; x = x[a:a + L].astype(np.float32); T = L // HOP + 1; tb = b0 + np.arange(T) * HOP / SR / SP
R = np.load('f0c.npy'); pit = uniform_filter1d(median_filter(np.interp(tb, R[:, 0], R[:, 1]), 9), 5)
if len(sys.argv) > 6: q = [tuple(map(float, v.split(':'))) for v in sys.argv[6:]]; pit = uniform_filter1d(np.interp(tb, [v[0] for v in q], [v[1] for v in q]), 5)
up = lambda c: torch.nn.functional.interpolate(c[None], size=(T - 1) * HOP + 1, mode='linear', align_corners=True)[0][..., :L]
lo = torch.tensor([200., 650, 1700, 2900]); hi = torch.tensor([1100., 2700, 3500, 4700]); logit = lambda q: torch.log(q / (1 - q)); sg = torch.tensor([1., -1, 1, -1, 1, -1])
G = torch.nn.Parameter(torch.cat([torch.log(torch.tensor([50., 80, 140, 220, 700, 3000])), torch.tensor([math.log(5400.), math.log(9000.), math.log(5000.)])]))
def env(f, F, A, B):
    j = f[None] * B[:, None, None]; d = F[:, None] ** 2 - f[None] ** 2; q = 10 ** (A / 20)[:, None] * sg[:, None, None]; den = d * d + j * j; re = (q * j * j / den).sum(0); im = (q * j * d / den).sum(0); return torch.sqrt(re * re + im * im + 1e-14)
low = lambda f, c: (lambda e: (f / e) / torch.sqrt(1 + (f / e) ** 2))(60 * 2 ** c.clamp(0, 4.3))
place = lambda D: torch.cat([lo[:, None] + (hi - lo)[:, None] * torch.sigmoid(D[:4]), torch.exp(G[6:8]).clamp(max=14000)[:, None].expand(2, D.shape[1])])
cons = lambda f, s, c: (lambda fc, : (lambda Q: Q / torch.sqrt((fc ** 2 - f ** 2) ** 2 + Q ** 2) * 10 ** (s / 20))(f * fc * .6))(5000 * 2 ** (1.3 * torch.tanh(c)))
# ---- 1. 口の形の動き: 倍音の山をつないだ輪郭に、響きの山を合わせる
def spec(n): X = np.lib.stride_tricks.sliding_window_view(np.pad(x, (n // 2, n // 2 + HOP)), n)[::HOP][:T] * np.hanning(n); return np.abs(np.fft.rfft(X, 4096)) * 4 / n
S1, S2 = spec(1024), spec(2048); f0 = 440 * 2 ** ((pit - 69) / 12); bw = SR / 4096; ml = lambda v: 2595 * math.log10(1 + v / 700); gf = 700 * (10 ** (np.linspace(ml(130), ml(13000), 84) / 2595) - 1); E = np.zeros((84, T))
for t in range(T): w = max(3, int(1.05 * f0[t] / bw)); E[:, t] = np.interp(gf, np.arange(2049) * bw, uniform_filter1d(20 * np.log10(maximum_filter1d(S1[t], w) + 1e-5), w))
hr = np.zeros(T)
for t in range(T): h = np.arange(1, 7) * f0[t] / bw; q = 20 * np.log10(S2[t] + 1e-6); hr[t] = np.median(np.maximum(q[np.round(h).astype(int)], q[np.round(h).astype(int) + 1]) - q[np.round(h + .5 * f0[t] / bw).astype(int)])
bal = E[(gf > 250) & (gf < 3500)].max(0) - E[gf > 5500].max(0); voiced = uniform_filter1d(((median_filter(hr, 5) > 5) | (median_filter(bal, 5) > 14)).astype(float), 5); h1 = 20 * np.log10(uniform_filter1d(np.array([S2[t, max(0, int(f0[t] / bw) - 2):int(f0[t] / bw) + 4].max() for t in range(T)]), 5) + 1e-5) - 6; Et = torch.tensor(E).float(); gt = torch.tensor(gf).float()[:, None]; top = Et.max(0, keepdim=True)[0]; wt = (gt > torch.tensor(f0 * .8).float()[None]) * ((Et - Et.max() + 55) / 45).clamp(.03, 1) * torch.where(gt < 4500, 1., .45)
init = torch.cat([logit((torch.tensor([550., 1300, 2600, 3700]) - lo) / (hi - lo)), torch.tensor([-26., -30, -38, -42, -50, -56]), torch.tensor([-70., 0, 1.2])]); D = init[:, None].repeat(1, T); LRb = torch.tensor([.07] * 4 + [1.] * 6 + [1.] + [.05] + [.08])[:, None]; Q = torch.nn.Parameter(torch.zeros_like(D)); opt = torch.optim.Adam([{'params': [Q], 'lr': 1.}, {'params': [G], 'lr': .02}]); base = D
SM = torch.tensor([.5] * 4 + [.02] * 6 + [.012, .3, .3])[:, None]; NB = 420
for i in range(NB):
    u = i / NB; opt.zero_grad(); D = base + Q * LRb; B = (60 + torch.exp(G[:6])) * (1 + 3 * max(0, 1 - u / .4)); M = 10 * torch.log10((env(gt.expand(-1, T), place(D), D[4:10], B) * low(gt, D[12:13])) ** 2 + cons(gt.expand(-1, T), D[10:11], D[11:12]) ** 2 + 1e-9)
    d1 = (D[:, 1:] - D[:, :-1]).abs().mean(1, keepdim=True); d2 = (D[:, 2:] - 2 * D[:, 1:-1] + D[:, :-2]).abs().mean(1, keepdim=True); (((M - Et).abs() * wt).mean() * 2 + (SM * (d1 + 2 * d2)).sum() + .002 * torch.relu(D[4:10]).mean()).backward(); opt.step(); [q.__setitem__('lr', q['lr'] * (.993 if u > .5 else 1)) for q in opt.param_groups]
D = (base + Q * LRb).detach(); eb = ((M - Et).abs() * wt).sum() / wt.sum(); vo = torch.tensor(voiced).float()
D = torch.cat([D[:10], torch.tensor(h1).float()[None], (vo - 1)[None] * 25, (12 - 22 * vo)[None], (D[10] + 20)[None], D[11:12], torch.full((1, T), 15. if name[0] == 'c' else 4.), D[12:13]])   # 10 基音 11 声 12 息 13 子音 14 子音の高さ 15 1オクターブ下(%) 16 低い所を切る高さ
# ---- 2. 要所を選ぶ: いちばんずれる所を足していく
P0 = torch.tensor(pit).float(); Dn = np.vstack([D.numpy() * np.array([3.] * 4 + [.12] * 3 + [.08] * 3 + [.05] + [.08] * 3 + [.4, 0, .8])[:, None], pit[None] * 1.2]); loud = np.interp(np.arange(T), np.arange(L // HOP + 1), np.convolve(np.pad(np.abs(x), (0, HOP)), np.ones(441) / 441, 'same')[::HOP][:T]); wk = np.clip((20 * np.log10(loud + 1e-6) + 62) / 35, .05, 1); kn = [0, T - 1]; n = max(4, int(DEN * (b1 - b0)))
while len(kn) < n:
    kn.sort(); I = np.stack([np.interp(np.arange(T), kn, r[kn]) for r in Dn]); q = np.convolve(np.abs(Dn - I).sum(0) * wk, np.ones(3) / 3, 'same')
    for c in kn: q[max(0, c - 2):c + 3] = 0
    kn.append(int(q.argmax()))
kn = np.array(sorted(kn)); W = np.stack([np.interp(np.arange(T), kn, e) for e in np.eye(len(kn))]); Wk = torch.tensor(W).float(); inv = torch.linalg.pinv(Wk); C0 = D @ inv; Pk = P0 @ inv
# ---- 3. 音で合わせる
NF, NH = 1024, 110; win = torch.hann_window(NF); fn = torch.arange(NF // 2 + 1).float()[:, None] * SR / NF + 1; xt = torch.tensor(x)
def mel(n, N):
    f = torch.arange(n // 2 + 1) * SR / n; e = 700 * (10 ** (torch.linspace(ml(60), ml(16000), N + 2) / 2595) - 1); w = torch.minimum((f[None] - e[:-2, None]) / (e[1:-1] - e[:-2])[:, None], (e[2:, None] - f[None]) / (e[2:] - e[1:-1])[:, None]).clamp(0); return w / w.sum(1, keepdim=True).clamp(1e-6)
RES = [(4096, 440, 96), (1102, 220, 80), (512, 110, 36)]; M_ = {n: mel(n, k) for n, _, k in RES}; W_ = {n: torch.hann_window(n) for n, _, _ in RES}
def feats(y):
    o = []
    for n, h, _ in RES:
        P = torch.stft(y, n, h, window=W_[n], center=True, return_complex=True).abs() ** 2 / W_[n].sum() ** 2 * 4; o.append(10 * torch.log10(M_[n] @ P + 1e-7))
        if n > 2000: o.append(10 * torch.log10(P[4:int(6000 * n / SR)] + 2e-7))
    return o
X = feats(xt); lim = 11000 if len(CAST) == 1 else 8000; K = int(lim // f0.min()); k = torch.arange(1, K + 1).float()[:, None]
def synth(D, P):
    y = torch.zeros(L); F = place(D); B = 60 + torch.exp(G[:6]); g = 10 ** (D[11] / 20); fv = torch.exp(G[8]).clamp(max=18000); u = (D[15] / 100).clamp(0, 1); slow = lambda f: 1 / torch.sqrt(1 + (f / fv) ** 2)
    for cents, shift, gain, late in CAST:
        hz = 440 * 2 ** ((P + cents / 100 - 69) / 12) * (1 + JIT * torch.randn(T)); ph = 2 * math.pi * torch.cumsum(up(hz[None])[0], 0) / SR; sh = torch.tensor([shift] * 4 + [1., 1.])[:, None]; v = torch.zeros(L)
        for kk, amp in ((k, None), (k - .5, u)):
            if amp is not None and amp.max().item() < .02: continue
            f = kk * hz[None]; H = env(f, F * sh, D[4:10], B) * g * (f < lim) * slow(f) * low(f, D[16]); H = torch.cat([H[:1] + 10 ** (D[10] / 20), H[1:]]) if amp is None else H * amp
            for s in range(0, K, 24): v = v + (up(H[s:s + 24]) * torch.cos(kk[s:s + 24] * ph[None])).sum(0)
        dl = int(late * SP * SR); y = y + gain * (torch.cat([torch.zeros(dl), v[:L - dl]]) if dl else v)
    w = torch.stft(torch.randn(L), NF, NH, window=win, center=True, return_complex=True); it = lambda c: torch.nn.functional.interpolate(c[None], size=w.shape[1], mode='linear', align_corners=True)[0]; nz = math.sqrt(sum(c[2] ** 2 for c in CAST))
    return y + nz * torch.istft(w * (env(fn.expand(-1, w.shape[1]), it(F), it(D[4:10]), B) * 10 ** (it(D[12:13]) / 20) * (fn / fv) * slow(fn) * low(fn, it(D[16:17])) + cons(fn, it(D[13:14]), it(D[14:15]))), NF, NH, window=win, length=L)
def err(y): return sum((p - q).abs().mean() * w for p, q, w in zip(feats(y), X, [.6, .3, 1.4, 1.1])) / 3.4
LR = torch.tensor([.05] * 4 + [.7] * 10 + [.05] + [1.5] + [.08])[:, None]; q2 = torch.nn.Parameter(torch.zeros_like(C0)); opt = torch.optim.Adam([{'params': [q2], 'lr': .7}, {'params': [G], 'lr': .01}]); sv = lambda nm, y: wavfile.write(nm % name, SR, np.clip(y.detach().numpy(), -1, 1).astype(np.float32)); sv('b5_%s.wav', synth(D, P0))
for i in range(IT):
    opt.zero_grad(); C = C0 + q2 * LR; e = err(synth(C @ Wk, Pk @ Wk)); (e + .002 * (C[11] ** 2).mean() + .0003 * ((C[12] + 10) ** 2).mean() + .01 * torch.relu(C[4:11] + 5).mean() + .003 * (torch.sigmoid(C[:4]) - .5).abs().mean() + .02 * torch.relu(-C[15]).mean()).backward(); opt.step(); [q.__setitem__('lr', q['lr'] * (.98 if i > IT * .55 else 1)) for q in opt.param_groups]
C = (C0 + q2 * LR).detach(); y = synth(C @ Wk, Pk @ Wk); e2 = np.mean([err(synth(C @ Wk, Pk @ Wk)).item() for _ in range(2)]); F = (lo[:, None] + (hi - lo)[:, None] * torch.sigmoid(C[:4])).numpy()
np.savez(OUT + '_%s.npz' % name, t=tb[kn], p=Pk.numpy(), F=F, A=C[4:10].numpy(), h=C[10].numpy(), v=C[11].numpy(), n=C[12].numpy(), s=C[13].numpy(), c=(5000 * 2 ** (1.3 * torch.tanh(C[14]))).numpy(), u=C[15].clamp(0, 100).numpy(), cut=(60 * 2 ** C[16].clamp(0, 4.3)).numpy(), G=np.concatenate([60 + torch.exp(G[:6]).detach().numpy(), torch.exp(G[6:8]).clamp(max=14000).detach().numpy(), [min(18000, math.exp(G[8].item()))]]))
sv('fit_' + OUT + '_%s.wav', y); wavfile.write('org_%s.wav' % name, SR, x); print('%s 輪郭 %.2f dB → 要所%d個 %.2f dB  %.0f秒  幅%s 下の声 %.0f%%' % (name, eb.item(), len(kn), e2, time.time() - t0, np.round(torch.exp(G).detach().numpy() + np.array([60] * 6 + [0, 0, 0])).astype(int), C[15].mean()))
