# 歌の当てはめ(2回目)。細かく当てはめたあと、要所だけに減らして当て直す: vox2.py 名前 始め拍 終わり拍 要所の数/拍 [ゆらぎ%]
import sys, math, time, numpy as np, torch
from scipy.io import wavfile
from scipy.ndimage import median_filter, uniform_filter1d
name, b0, b1, DEN = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]); JIT = float(sys.argv[5]) / 100 if len(sys.argv) > 5 else .004; IT1, IT2 = 300, 260
torch.manual_seed(1); torch.set_num_threads(2); SR, T0, SP, HOP = 44100, 4.2031, 60 / 133, 220
_, x = wavfile.read('vocals.wav'); x = x.mean(1); a = int((T0 + b0 * SP) * SR); L = int((b1 - b0) * SP * SR) // HOP * HOP; x = torch.tensor(x[a:a + L].copy()).float()
R = np.load('f0.npy'); T = L // HOP + 1; tb = b0 + np.arange(T) * HOP / SR / SP; pit = uniform_filter1d(median_filter(np.interp(tb, R[:, 0], R[:, 1]), 9), 5)
if len(sys.argv) > 6: q = [tuple(map(float, v.split(':'))) for v in sys.argv[6:]]; pit = uniform_filter1d(np.interp(tb, [v[0] for v in q], [v[1] for v in q]), 5)
up = lambda c: torch.nn.functional.interpolate(c[None], size=(T - 1) * HOP + 1, mode='linear', align_corners=True)[0][..., :L]
lo = torch.tensor([200., 650, 1700, 2900]); hi = torch.tensor([1050., 2700, 3500, 4700]); logit = lambda q: torch.log(q / (1 - q)); sg = torch.tensor([1., -1, 1, -1, 1, -1])
# 行: 0-3 響きの位置, 4-9 響きの強さ, 10 基音, 11 声, 12 息, 13 子音の強さ, 14 子音の高さ
init = torch.cat([logit((torch.tensor([520., 1250, 2600, 3650]) - lo) / (hi - lo)), torch.tensor([-30., -34, -42, -46, -54, -60, -45, 0, -12, -60, 0])]); D = init[:, None].repeat(1, T)
G = torch.nn.Parameter(torch.cat([torch.log(torch.tensor([110., 150, 220, 320, 900, 3500])), torch.tensor([math.log(5200.), math.log(9500.), math.log(3500.)])]))
def env(f, F, A, B):
    j = f[None] * B[:, None, None]; d = F[:, None] ** 2 - f[None] ** 2; q = 10 ** (A / 20)[:, None] * sg[:, None, None]; den = d * d + j * j; re = (q * j * j / den).sum(0); im = (q * j * d / den).sum(0); return torch.sqrt(re * re + im * im + 1e-14)
NF, NH = 1024, 110; win = torch.hann_window(NF); fn = torch.arange(NF // 2 + 1).float()[:, None] * SR / NF + 1
def mel(n, N):
    m = lambda v: 2595 * math.log10(1 + v / 700); f = torch.arange(n // 2 + 1) * SR / n; e = 700 * (10 ** (torch.linspace(m(60), m(16000), N + 2) / 2595) - 1); w = torch.minimum((f[None] - e[:-2, None]) / (e[1:-1] - e[:-2])[:, None], (e[2:, None] - f[None]) / (e[2:] - e[1:-1])[:, None]).clamp(0); return w / w.sum(1, keepdim=True).clamp(1e-6)
RES = [(4096, 440, 96), (1536, 220, 72), (512, 110, 36)]; M = {n: mel(n, k) for n, _, k in RES}; W = {n: torch.hann_window(n) for n, _, _ in RES}
def feats(y):
    o = []
    for n, h, _ in RES:
        P = torch.stft(y, n, h, window=W[n], center=True, return_complex=True).abs() ** 2 / W[n].sum() ** 2 * 4; o.append(10 * torch.log10(M[n] @ P + 1e-7))
        if n > 2000: o.append(10 * torch.log10(P[4:int(6000 * n / SR)] + 2e-7))
    return o
X = feats(x); f0max = 440 * 2 ** ((pit.min() - 69) / 12); K = int(11000 // f0max); k = torch.arange(1, K + 1).float()[:, None]
def synth(D, P, st=1.):
    hz = 440 * 2 ** ((P - 69) / 12) * (1 + JIT * torch.randn(T)); ph = 2 * math.pi * torch.cumsum(up(hz[None])[0], 0) / SR; F = torch.cat([lo[:, None] + (hi - lo)[:, None] * torch.sigmoid(D[:4]), torch.exp(G[6:8])[:, None].expand(2, T)]); B = (60 + torch.exp(G[:6])) * st; g = 10 ** (D[11] / 20)
    f = k * hz[None]; fv = torch.exp(G[8]); H = env(f, F, D[4:10], B) * g * (f < 11000) / torch.sqrt(1 + (f / fv) ** 2); H = torch.cat([H[:1] + 10 ** (D[10] / 20), H[1:]]); y = torch.zeros(L); 
    for s in range(0, K, 24): y = y + (up(H[s:s + 24]) * torch.cos(k[s:s + 24] * ph[None])).sum(0)
    w = torch.stft(torch.randn(L), NF, NH, window=win, center=True, return_complex=True); it = lambda c: torch.nn.functional.interpolate(c[None], size=w.shape[1], mode='linear', align_corners=True)[0]
    E = env(fn.expand(-1, w.shape[1]), it(F), it(D[4:10]), B) * 10 ** (it(D[12:13]) / 20) * (fn / fv) / torch.sqrt(1 + (fn / fv) ** 2); fc = 5000 * 2 ** (1.3 * torch.tanh(it(D[14:15]))); Q = fn * fc * .6
    return y + torch.istft(w * (E + Q / torch.sqrt((fc ** 2 - fn ** 2) ** 2 + Q ** 2) * 10 ** (it(D[13:14]) / 20)), NF, NH, window=win, length=L)
def err(y): return sum((p - q).abs().mean() * w for p, q, w in zip(feats(y), X, [.8, .4, 1, 1.4])) / 3.6
LR = torch.tensor([.06] * 4 + [.8] * 10 + [.05])[:, None]; RW = torch.tensor([2.2] * 4 + [.035] * 7 + [.03] * 3 + [1.])[:, None]; Pt = torch.tensor(pit).float(); t0 = time.time()
Q = torch.nn.Parameter(torch.zeros_like(D)); opt = torch.optim.Adam([{'params': [Q], 'lr': 1.}, {'params': [G], 'lr': .02}]); base = D.clone()
for i in range(IT1):
    u = i / IT1; opt.zero_grad(); D = base + Q * LR; e = err(synth(D, Pt, 1 + 2.5 * max(0, 1 - u / .35))); d1 = (D[:, 1:] - D[:, :-1]).abs().mean(1, keepdim=True); d2 = (D[:, 2:] - 2 * D[:, 1:-1] + D[:, :-2]).abs().mean(1, keepdim=True)
    (e + (RW * (d2 * 12 + d1)).sum() / 3 + .002 * (D[11] ** 2).mean() + .0005 * ((D[12] + 12) ** 2).mean()).backward(); opt.step(); [q.__setitem__('lr', q['lr'] * (.995 if u > .5 else 1)) for q in opt.param_groups]
D = (base + Q * LR).detach(); e1 = np.mean([err(synth(D, Pt)).item() for _ in range(3)])
wavfile.write('fine_%s.wav' % name, SR, np.clip(synth(D, Pt).detach().numpy(), -1, 1).astype(np.float32))
# 要所を選ぶ: いちばんずれる所を足していく
Dn = np.vstack([D.numpy() * np.array([3.] * 4 + [.12] * 7 + [.08] * 3 + [.6])[:, None], pit[None] * 1.2]); loud = np.convolve(np.abs(x.numpy()), np.ones(441) / 441, 'same')[::HOP]; loud = np.interp(np.arange(T), np.arange(len(loud)), loud); wt = np.clip((20 * np.log10(loud + 1e-6) + 62) / 35, .05, 1); kn = [0, T - 1]; n = max(4, int(DEN * (b1 - b0)))
while len(kn) < n:
    kn.sort(); I = np.stack([np.interp(np.arange(T), kn, r[kn]) for r in Dn]); q = np.abs(Dn - I).sum(0) * wt; q = np.convolve(q, np.ones(5) / 5, 'same')
    for c in kn: q[max(0, c - 3):c + 4] = 0
    kn.append(int(q.argmax()))
kn = np.array(sorted(kn)); w = np.zeros((len(kn), T)); [w.__setitem__(j, np.interp(np.arange(T), kn, np.eye(len(kn))[j])) for j in range(len(kn))]; Wk = torch.tensor(w).float(); inv = torch.linalg.pinv(Wk)
C0 = D @ inv; Pk = torch.tensor(pit).float() @ inv; q2 = torch.nn.Parameter(torch.zeros_like(C0)); opt = torch.optim.Adam([{'params': [q2], 'lr': .5}, {'params': [G], 'lr': .01}])
for i in range(IT2):
    opt.zero_grad(); C = C0 + q2 * LR; e = err(synth(C @ Wk, Pk @ Wk)); (e + .002 * (C[11] ** 2).mean() + .0005 * ((C[12] + 12) ** 2).mean() + .01 * torch.relu(C[4:14] + 5).mean()).backward(); opt.step(); [q.__setitem__('lr', q['lr'] * (.99 if i > IT2 / 2 else 1)) for q in opt.param_groups]
C = (C0 + q2 * LR).detach(); y = synth(C @ Wk, Pk @ Wk).detach(); e2 = np.mean([err(synth(C @ Wk, Pk @ Wk)).item() for _ in range(3)])
F = (lo[:, None] + (hi - lo)[:, None] * torch.sigmoid(C[:4])).numpy(); np.savez('v4_%s.npz' % name, t=tb[kn], p=Pk.numpy(), F=F, A=C[4:10].numpy(), h=C[10].numpy(), v=C[11].numpy(), n=C[12].numpy(), s=C[13].numpy(), c=(5000 * 2 ** (1.3 * torch.tanh(C[14]))).numpy(), G=np.concatenate([60 + torch.exp(G[:6]).detach().numpy(), torch.exp(G[6:]).detach().numpy()]))
wavfile.write('fit4_%s.wav' % name, SR, np.clip(y.numpy(), -1, 1).astype(np.float32)); wavfile.write('org_%s.wav' % name, SR, x.numpy()); print('%s 細かい %.2f dB → 要所%d個 %.2f dB  %.0f秒  幅%s' % (name, e1, len(kn), e2, time.time() - t0, np.round(torch.exp(G).detach().numpy() + np.array([60] * 6 + [0, 0, 0])).astype(int)))
