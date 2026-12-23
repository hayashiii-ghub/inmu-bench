# 歌のひと区切りを「声帯の代わりの音 → 口の形の響き6つ」に当てはめる: voxfit.py 名前 始め拍 終わり拍 [反復]
import sys, math, numpy as np, torch
from scipy.io import wavfile
name, b0, b1 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]); IT = int(sys.argv[4]) if len(sys.argv) > 4 else 500
torch.manual_seed(1); torch.set_num_threads(3); SR, T0, SP = 44100, 4.2031, 60 / 133
_, x = wavfile.read('vocals.wav'); x = x.mean(1); a = int((T0 + b0 * SP) * SR); L = int((b1 - b0) * SP * SR); L -= L % 441; x = torch.tensor(x[a:a + L].copy()).float()
R = np.load('f0.npy'); HOP = 441; T = L // HOP + 1; tb = b0 + np.arange(T) * HOP / SR / SP
from scipy.ndimage import median_filter, uniform_filter1d
f0 = uniform_filter1d(median_filter(np.interp(tb, R[:, 0], R[:, 1]), 5), 3); f0t = torch.tensor(440 * 2 ** ((f0 - 69) / 12)).float()
up = lambda c: torch.nn.functional.interpolate(c[None], size=(T - 1) * HOP + 1, mode='linear', align_corners=True)[0][..., :L]
ph = 2 * math.pi * torch.cumsum(up(f0t[None])[0], 0) / SR; K = int(10000 // f0t.min()); k = torch.arange(1, K + 1).float(); C = torch.cos(k[:, None] * ph[None])
lo = torch.tensor([200., 650, 1700, 2900, 4300, 7000]); hi = torch.tensor([1050., 2700, 3500, 4700, 6800, 14000]); F0 = torch.tensor([520., 1250, 2600, 3650, 5200, 9500])
logit = lambda q: torch.log(q / (1 - q)); PF = torch.nn.Parameter(logit((F0 - lo) / (hi - lo))[:, None].repeat(1, T)); PA = torch.nn.Parameter(torch.tensor([-30., -34, -42, -46, -54, -60])[:, None].repeat(1, T)); PB = torch.nn.Parameter(torch.log(torch.tensor([110., 150, 220, 320, 700, 3500])))
PN = torch.nn.Parameter(torch.full((1, T), -12.)); PS = torch.nn.Parameter(torch.full((1, T), -60.)); PC = torch.nn.Parameter(torch.zeros(1, T)); PV = torch.nn.Parameter(torch.zeros(1, T))
sg = torch.tensor([1., -1, 1, -1, 1, -1])
def env(f, F, A, B): # f:[K,T] F,A:[6,T]
    j = f[None] * B[:, None, None]; d = F[:, None] ** 2 - f[None] ** 2; q = 10 ** (A / 20)[:, None] * sg[:, None, None]; den = d * d + j * j; re = (q * j * j / den).sum(0); im = (q * j * d / den).sum(0); return torch.sqrt(re * re + im * im + 1e-14)
NF, NH = 1024, 147; win = torch.hann_window(NF); fn = torch.arange(NF // 2 + 1).float()[:, None] * SR / NF + 1
def mel(n, lo=60, hi=16000, N=96):
    f = torch.arange(n // 2 + 1) * SR / n; m = lambda v: 2595 * math.log10(1 + v / 700); e = 700 * (10 ** (torch.linspace(m(lo), m(hi), N + 2) / 2595) - 1); w = torch.minimum((f[None] - e[:-2, None]) / (e[1:-1] - e[:-2])[:, None], (e[2:, None] - f[None]) / (e[2:] - e[1:-1])[:, None]).clamp(0); return w / w.sum(1, keepdim=True).clamp(1e-6)
RES = [(4096, 441), (2048, 220), (512, 110)]; M = {n: mel(n, N=40 if n == 512 else 96) for n, _ in RES}; W = {n: torch.hann_window(n) for n, _ in RES}
def feats(y):
    o = []
    for n, h in RES:
        P = torch.stft(y, n, h, window=W[n], center=True, return_complex=True).abs() ** 2 / W[n].sum() ** 2 * 4; o.append(10 * torch.log10(M[n] @ P + 1e-8))
        if n > 512: o.append(10 * torch.log10(P[4:int(7000 * n / SR)] + 1e-7))
    return o
X = feats(x); opt = torch.optim.Adam([{'params': [PF], 'lr': .06}, {'params': [PA, PN, PS, PV], 'lr': .8}, {'params': [PB, PC], 'lr': .03}])
def synth(st=1.):
    F = lo[:, None] + (hi - lo)[:, None] * torch.sigmoid(PF); B = torch.exp(PB) * st; g = 10 ** (PV / 20); H = env(k[:, None] * f0t[None], F, PA, B) * g * (k[:, None] * f0t[None] < 10000); y = (up(H) * C).sum(0)
    w = torch.stft(torch.randn(L), NF, NH, window=win, center=True, return_complex=True); it = lambda c: torch.nn.functional.interpolate(c[None], size=w.shape[1], mode='linear', align_corners=True)[0]
    E = env(fn.expand(-1, w.shape[1]), it(F), it(PA), B) * 10 ** (it(PN) / 20); fc = 2500 * 2 ** (2 * torch.tanh(it(PC)) + .8); Q = fn * fc * .6; E2 = Q / torch.sqrt((fc ** 2 - fn ** 2) ** 2 + Q ** 2) * 10 ** (it(PS) / 20)
    return y + torch.istft(w * (E + E2), NF, NH, window=win, length=L), F
lam = {'F': 2.2, 'A': .035, 'N': .03}
for i in range(IT):
    u = i / IT; opt.zero_grad(); y, F = synth(1 + 2.5 * max(0, 1 - u / .35)); Y = feats(y); loss = sum((p - q).abs().mean() * w for p, q, w in zip(Y, X, [1, .35, 1, .35, 1])) / 3.7
    d1 = lambda c: (c[:, 1:] - c[:, :-1]).abs().mean(); d2 = lambda c: (c[:, 2:] - 2 * c[:, 1:-1] + c[:, :-2]).abs().mean()
    reg = lam['F'] * (d2(PF) * 6 + d1(PF)) + lam['A'] * (d2(PA) * 6 + d1(PA)) + lam['N'] * (d2(PN) + d2(PS) + d2(PV) + d2(PC) * 10) * 3 + .002 * (PV ** 2).mean() + .0005 * ((PN + 12) ** 2).mean()
    (loss + reg).backward(); opt.step()
    for q in opt.param_groups: q['lr'] *= .9975 if u > .4 else 1
    if i % 100 == 99: print('%s %d 差 %.2f dB  滑らかさ %.2f' % (name, i + 1, loss.item(), reg.item()), flush=True)
with torch.no_grad(): y, F = synth()
np.savez('fit_%s.npz' % name, tb=tb, f0=f0, F=F.numpy(), A=PA.detach().numpy(), B=torch.exp(PB).detach().numpy(), N=PN.detach().numpy()[0], S=PS.detach().numpy()[0], C=(2500 * 2 ** (2 * torch.tanh(PC) + .8)).detach().numpy()[0], V=PV.detach().numpy()[0])
wavfile.write('fit_%s.wav' % name, SR, np.clip(y.numpy(), -1, 1).astype(np.float32)); wavfile.write('org_%s.wav' % name, SR, x.numpy())
print(name, '幅', np.round(torch.exp(PB).detach().numpy()))
