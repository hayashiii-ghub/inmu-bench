# 当てはめた数値を、丸めて JS の表にする
import sys, json, numpy as np
o = {}; hf = json.load(open('hfix.json')); ro = json.load(open('rough.json')); un = json.load(open('unvoiced.json'))
for n in sys.argv[1:]:
    z = dict(np.load('v6_%s.npz' % n)); r = []; g = (hf[n] + [0])[2]; z['A'] = z['A'] + g; z['h'] = z['h'] + g; z['s'] = z['s'] + g; z['A'][4] += hf[n][0]; z['A'][5] += hf[n][1]; z['s'] = z['s'] + np.where(z['c'] > 7000, hf[n][1], np.where(z['c'] > 3800, hf[n][0], 0)); fv, shake = ro.get(n, (z['G'][8], .006)); z['G'][8] = fv; z['n'] = np.maximum(z['n'], z['v'] + 10 * np.log10(44100 / 4 / (440 * 2 ** ((z['p'] - 69) / 12)))); hush = np.array(un[n]); z['v'] = np.where(hush, z['v'] - 30, z['v']); z['h'] = np.where(hush, z['h'] - 30, z['h'])   # 境目より上は、同じ強さの息に置きかえる。声帯が鳴らない子音では、パルスを止めて息だけにする
    for i in range(len(z['t'])): r.append([round(float(z['t'][i]) + .031, 2), round(float(z['p'][i]), 1)] + [int(round(v / 10) * 10) for v in z['F'][:, i]] + [int(round(max(-90, v))) for v in z['A'][:, i]] + [int(round(max(-90, v))) for v in (z['h'][i], z['v'][i], z['n'][i], z['s'][i])] + [int(round(z['c'][i] / 100) * 100), int(round(z['u'][i])), int(round(z['cut'][i] / 10) * 10)])
    o[n] = {'shake': shake, 'wide': [int(round(v / 10) * 10) for v in z['G']], 'at': r}
print('window.SONG = {\n' + ',\n'.join("%s: { shake: %s, wide: %s, at: [\n%s] }" % (n, v['shake'], json.dumps(v['wide']), ',\n'.join(json.dumps(q, separators=(',', ':')) for q in v['at'])) for n, v in o.items()) + '};')
