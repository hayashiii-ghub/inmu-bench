# 人・部位ごとの、画面上の差（cm）。平均のずれと散らばり
import json,numpy as np
J=np.array(json.load(open('joints.json'))); O=np.array(json.load(open('obs.json'))); S=json.load(open('shots.json')); N=len(J); B=((np.arange(124,124+N)-1)/30-4.189)*133/60
M=np.zeros((N,5,17,2)); K=np.zeros((N,5,17))
for n in range(N):
    c=S[n]; y,p,f=np.radians(c[3]),np.radians(c[4]),360/np.tan(np.radians(c[5])/2); q=J[n]-np.array(c[:3]); x=q[...,0]*np.cos(y)-q[...,2]*np.sin(y); z=q[...,0]*np.sin(y)+q[...,2]*np.cos(y); Y=q[...,1]*np.cos(p)+z*np.sin(p); dd=np.maximum(q[...,1]*np.sin(p)-z*np.cos(p),.1); M[n]=np.stack([640+f*x/dd,360-f*Y/dd],-1); K[n]=dd/f
D=(O[...,:2]-M)*[1,-1]*K[...,None]*100; ok=O[...,2]>.35; G={'肩':(0,1),'ひじ':(2,3),'手首':(4,5),'腰':(6,7),'ひざ':(8,9),'足首':(10,11)}
import sys
for a,b,nm in [(11.5,19.3,'親指スクワット'),(19.6,22.7,'ウェーブ'),(24,27,'うしろ向き'),(32,33.6,'行進'),(35.8,39.6,'横ステップ1'),(39.6,43.5,'傾く1'),(43.5,47.5,'横ステップ2'),(52,55.4,'見守る')]:
    m=(B>=a)&(B<b); print(nm)
    for i in range(5):
        r=[]
        for g,js in G.items():
            t=[]
            for j in js:
                s=ok[m,i,j]; 
                if s.sum()>8: d=D[m,i,j][s]; t.append(f"{d[:,0].mean():+4.0f}±{d[:,0].std():2.0f},{d[:,1].mean():+4.0f}±{d[:,1].std():2.0f}")
                else: t.append('     -     ')
            r.append(g+' '+' | '.join(t))
        print(' ',i+1,'  '.join(r))
