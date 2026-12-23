#!/bin/zsh
# 同じ顔を大きさ・表情を変えて撮り、目印の読み取りがどう変わるかを見る
cd /private/tmp/claude-501/s/787324840394/scratchpad/shot; d=sc_$$; i=2
export PRE="(()=>{const P=DANCE.pose;DANCE.pose=(b,i,l)=>{const p=P(13,i,l);p.qH=[0,0,0,1];return p};window.HCX=DANCE.pose(13,$i,true).HC;const X=[[0],[.02,0,-.006,0,0,0,0,0,.22]];const S=stage.draw;stage.draw=(b,v,l)=>{const e=X[v[3]>0?1:0];stage.crew.forEach((d,k)=>{d.head.userData.set0=d.head.userData.set0||d.head.userData.set;d.head.userData.set=()=>d.head.userData.set0(...e)});const h=HCX;S(13,[h[0],h[1]+v[1],h[2]+v[2],0,v[4],v[5]],true)};return 1})()"
node shoot.mjs $d 1914x1076 "b13@0,-.02,1.13,0,0,12.6" "b13@0,-.02,1.13,1,0,12.6" "b13@0,-.02,1.13,0,0,18" "b13@0,-.02,1.13,1,0,18" "b13@0,-.02,1.13,0,0,30" "b13@0,-.02,2.2,0,0,12" "b13@0,-.02,.94,0,0,29.8" "b13@0,-.02,2.2,0,0,30"
mkdir -p $d/r; for k in 0 1 2 3 4 5 6 7; do cp $d/00$k.jpg $d/r/000$((k+1)).jpg; done; ../pose/face2 $d/r 1 8 > ../pose/sc.jsonl 2>/dev/null; cp $d/000.jpg ../frames/sc0.jpg; rm -rf $d
