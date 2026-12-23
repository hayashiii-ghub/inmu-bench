#!/bin/zsh
# 読み込み直後に、各場面の最初の1コマと2コマ目の時間を測る。単独で動かす
cd /private/tmp/claude-501/s/787324840394/scratchpad/shot; [[ -n $APP ]] && export URL_=file://$APP/index.html
node ui.mjs ../frames/sp 1280x720@1 "!(()=>{const g=stage.gl.getContext(),px=new Uint8Array(4),o=[],T=b=>{const s=performance.now();show(b);g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,px);return performance.now()-s};T(1);for(const b of [2,4.06,8.05,9.68,11.52,19.6,21.2,27.85,31.84,33.7,35.8,52,59.6,62,64])o.push(b+': '+T(b).toFixed(0)+'→'+T(b+.01).toFixed(0));return o.join(' / ')})()" | grep -E "→|ERR|準備"
