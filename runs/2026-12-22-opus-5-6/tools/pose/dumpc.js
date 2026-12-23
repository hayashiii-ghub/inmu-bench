// 全コマの関節とカメラ表を書き出す
const D=require('/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/dance.js'),fs=require('fs');require('child_process').execFileSync('node',['dump.js','/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/dance.js','joints.json']);
const c=[];for(let n=124;n<=934;n++)c.push(D.camera(Math.min(Math.max(((n-1)/30-D.VIDEO_START)*D.BPM/60,0),59.99)));fs.writeFileSync('shots.json',JSON.stringify(c));
