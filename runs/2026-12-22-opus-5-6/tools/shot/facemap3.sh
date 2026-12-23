#!/bin/zsh
# 屋上の1人の顔の画素が、頭の座標のどこかを取り出す: facemap3.sh 出力.json 人(0-4) コマ…（ver/）
S=/private/tmp/claude-501/s/787324840394/scratchpad; o=$1; w=$2; shift 2; cd $S/shot; export URL_=file://$S/ver/index.html; L="[${(j:,:)@}]"
PRE="$(sed -e "s/__FRAMES__/$L/" -e "s/__WHO__/$w/" facemap3.js)" node shoot.mjs fm_$$ 1914x1076 > $o.txt; rm -rf fm_$$; python3 -I - $o <<'P'
import sys,json; t=open(sys.argv[1]+'.txt').read(); i=t.find('PRE '); s=t[i+4:].split('\n')[0]
if not s.startswith('{'): print(t[:1500]); sys.exit(1)
d=json.loads(s); json.dump(d,open(sys.argv[1],'w')); print({n:len(L) for n,L in d.items()})
P
rm -f $o.txt
