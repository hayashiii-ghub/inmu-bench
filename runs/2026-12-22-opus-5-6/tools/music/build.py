# 部品をつないで sound.js を作る
import json, subprocess, sys
order = 'p1 c1 c1b c2 w1 p2 c3 c3b c4 w2 p3a p3b p4a p4b p5 p6 k1 k2 k3'.split(); cast = lambda n: 'pair' if n[0] == 'c' else 'crew' if n[:2] in ('p4', 'p5', 'p6') or n[0] == 'k' else 'solo'
song = subprocess.run([sys.executable, '-I', 'tojs.py', *order], capture_output=True, text=True, check=True).stdout
for n in order: song = song.replace('\n%s: { shake' % n, "\n%s: { cast: '%s', shake" % (n, cast(n)))
song = '  ' + song.strip().replace('window.SONG = ', 'const SONG = ')
open('sound.js', 'w').write('''// 元の動画の曲を、録音を使わずに鳴らす。音は全部、正弦波とパルスと雑音をここで計算して作る。
// 高さ・長さ・強さ・口の形の数値は、元の音を楽器と歌に分けて測り、同じ作りの音を合わせて決めたもの（自動で書き出した表）
/** 拍0から食堂の終わりまでを1本の音にする */
window.makeSound = async () => {
  await new Promise(done => setTimeout(done, 30));   // 計算で画面が止まる前に「音を準備中」を出す
''' + open('data2.js').read() + song + '\n\n' + open('engine.js').read() + open('voices.js').read() + '''
  drums(); bass(); stabs(); singers();
  // 元の曲と同じ大きさで頭を押さえる。前から戻りをゆるめ(80ms)、後ろから入りをゆるめる(1.5ms)ので、超える所は残らない
  const gain = new Float32Array(N); let e = 1; for (let i = 0; i < N; i++) gain[i] = e = min(.53 / max(.53, abs(L[i]), abs(R[i])), e + (1 - e) / (.08 * RATE)); for (let i = N - 1; i >= 0; i--) gain[i] = e = min(gain[i], e + (1 - e) / (.0015 * RATE));
  const out = new AudioBuffer({ length: N, numberOfChannels: 2, sampleRate: RATE }); [L, R].forEach((c, i) => out.copyToChannel(c.map((v, k) => v * gain[k]), i));
  return out;
};
''')
