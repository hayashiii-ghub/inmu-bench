#!/bin/zsh
# コマ番号で撮って 上=動画 下=描画 に並べる（3本同時）: cut.sh frames/出力.jpg 幅 列数 コマ…
cd /private/tmp/claude-501/s/787324840394/scratchpad/shot; o=$1; w=$2; c=$3; shift 3; id=ct$$; F=($@); mkdir -p $id
for g in 1 2 3; do sub=(); ix=(); for ((i=g;i<=$#F;i+=3)); do sub+=($(python3 -c "print(round((${F[$i]}-1)/30,4))")); ix+=($((i-1))); done; (( $#sub )) && (node shoot.mjs $id$g 1914x1076 $sub | grep -v 画面; k=0; for q in $ix; do mv $id$g/$(printf %03d $k).jpg $id/$(printf %03d $q).jpg; k=$((k+1)); done; rm -rf $id$g) & done; wait
/usr/bin/python3 ../bin/mont.py $o $w $c "shot/$id/{i}.jpg" $F; [[ -n $KEEP ]] && rm -rf ../frames/$KEEP && mv $id ../frames/$KEEP || rm -rf $id
