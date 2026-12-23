// 人4のひざ掛け: 動画の画素に写る位置を、奥行きを仮に決めて実寸にする
require('/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/take.js');
const D=require('/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/dance.js'),{curve}=D;
const EYE=1.19,TILT=-2.39*Math.PI/180,LENS=1725,dolly=curve([[933,3],[940,2.98],[952,2.9],[972,2.656],[983,2.529],[991,2.395],[1000,2.314],[1010,2.207],[1027,2.105]].map(([b,z])=>({b,v:[z]})));
const px=(n,u,v,z)=>{const c=dolly(n)[0],x=(u-957)/LENS,y=(538-v)/LENS,d=[x,y*Math.cos(TILT)+Math.sin(TILT),y*Math.sin(TILT)-Math.cos(TILT)],t=(z-c)/d[2];return [d[0]*t,EYE+d[1]*t,z].map(v=>+v.toFixed(3))};
const crop=(x,y)=>[1020+x/960*400,400+y/960*400];
for(const z of [-.12,-.16,-.20,-.24]) console.log('左すそ z',z,px(940,...crop(190,725),z),'右すそ',px(940,...crop(680,725),z));
for(const z of [-.25,-.32,-.40,-.48]) console.log('山の上 z',z,px(940,...crop(390,555),z),' 内布の山',px(940,...crop(390,605),z),' ひざ',px(940,...crop(370,680),z));
