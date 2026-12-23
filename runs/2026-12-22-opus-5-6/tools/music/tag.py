# 音の種類を当てるモデルに、元と再現を聞かせて比べる: tag.py 元.wav 再現.wav [始め 終わり 秒]...
import sys, glob, numpy as np, torch
from scipy.io import wavfile
from transformers import ASTForAudioClassification, ASTFeatureExtractor
d = glob.glob('/Users/hayashi/.cache/huggingface/hub/models--MIT--ast-finetuned-audioset-10-10-0.4593/snapshots/*')[0]; fe = ASTFeatureExtractor.from_pretrained(d); m = ASTForAudioClassification.from_pretrained(d).eval()
A, B = (wavfile.read(p)[1].astype(np.float32) / 32768 for p in sys.argv[1:3]); r = list(map(float, sys.argv[3:])) or [0, 10, 10, 20, 20, 30]
for a, b in zip(r[::2], r[1::2]):
    P = [torch.sigmoid(m(**fe(x[int(a * 16000):int(b * 16000)], sampling_rate=16000, return_tensors='pt')).logits[0]).detach().numpy() for x in (A, B)]; o = np.argsort(-np.maximum(*P))[:12]; print('%g-%g秒 似かた %.2f | ' % (a, b, np.corrcoef(np.log(P[0] + 1e-5), np.log(P[1] + 1e-5))[0, 1]) + ' '.join('%s %.2f/%.2f' % (m.config.id2label[i], P[0][i], P[1][i]) for i in o))
