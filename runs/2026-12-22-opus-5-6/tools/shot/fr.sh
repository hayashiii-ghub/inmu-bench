#!/bin/zsh
# 動画のコマ番号で続けて撮る: fr.sh 番号… → frames/strip/n<番号>.jpg (ver/。3本同時)
S=/private/tmp/claude-501/s/787324840394/scratchpad; cd $S/shot; export URL_=file://$S/ver/index.html; mkdir -p ../frames/strip; N=($@); k=$(( (${#N}+2)/3 ))
for p in 1 2 3; do (u=(${N[$(( (p-1)*k+1 )),$(( p*k ))]}); d=fr_$$_$p; [[ ${#u} -gt 0 ]] && { s=(); for n in $u; do s+=($(python3 -c "print(f'{($n-1)/30+.001:.4f}')")); done; node shoot.mjs $d ${SZ:-638x359} $s | grep -v 画面 | grep -v エラーなし; i=0; for n in $u; do mv $d/$(printf %03d $i).jpg ../frames/strip/n$n.jpg; i=$((i+1)); done; rm -rf $d; }) & done; wait
