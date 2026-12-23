#!/bin/zsh
# 指定の区間を小さく続けて撮る: strip.sh 始め 終わり 間隔 → frames/strip/<秒>.jpg (ver/ を撮る。3本同時)
S=/private/tmp/claude-501/s/787324840394/scratchpad; cd $S/shot; export URL_=file://$S/ver/index.html; mkdir -p ../frames/strip; T=($(python3 -c "import sys; a,b,d=map(float,sys.argv[1:]); n=int(round((b-a)/d))+1; print(*[f'{a+i*d:.2f}' for i in range(n)])" $1 $2 $3)); k=$(( (${#T}+2)/3 ))
for p in 1 2 3; do (u=(${T[$(( (p-1)*k+1 )),$(( p*k ))]}); d=st_$$_$p; [[ ${#u} -gt 0 ]] && { node shoot.mjs $d 638x359 $u | grep -v 画面 | grep -v エラーなし; i=0; for t in $u; do mv $d/$(printf %03d $i).jpg ../frames/strip/$t.jpg; i=$((i+1)); done; rm -rf $d; }) & done; wait
