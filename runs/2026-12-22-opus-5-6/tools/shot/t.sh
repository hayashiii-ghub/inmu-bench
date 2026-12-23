#!/bin/zsh
# 1コマの時間を CPU と全体に分けて測る: [APP=フォルダ] [PRE='先に実行する式'] t.sh 拍…   単独で動かす
cd /private/tmp/claude-501/s/787324840394/scratchpad/shot; [[ -n $APP ]] && export URL_=file://$APP/index.html
node ui.mjs ../frames/sp ${SIZE:-1280x720@1} "!(async()=>{${PRE:-}; const g=stage.gl.getContext(),px=new Uint8Array(4),o=[];for(const b of [${(j:,:)@}]){const t=[];for(let i=0;i<9;i++){const s=performance.now();show(b+i*.004);const c=performance.now()-s;g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,px);t.push([performance.now()-s,c])}t.sort((x,y)=>x[0]-y[0]);o.push(b+': 全体 '+t[4][0].toFixed(1)+' CPU '+t[4][1].toFixed(1))}return o.join(' / ')})()" | grep -E "→|ERR|EVAL" | sed 's/^.*→//'
