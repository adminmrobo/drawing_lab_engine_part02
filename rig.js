/* 하루 인형의 관절 — 쉬는 자세(팔 벌림)의 꼭짓점마다 따라갈 뼈를 정하고, 자세에 맞춰 옮긴다. 단위 cm */
(function(G){
var P3=G.POSE3D,V=P3.v3,add=V.add,sub=V.sub,mul=V.mul,dot=V.dot,nz=V.nz,crs=V.crs,mix=V.mix,H=160,DEG=Math.PI/180;
/* 하루의 마디 길이를 키 1로 바꿔 넣는다. 자세 값은 18편 것을 그대로 쓴다 */
var B=P3.B;B.ua=.132;B.fa=.129;B.hand=.08;B.th=.222;B.sh=.25;B.ank=.0531;B.sw=.0756;B.hw=.046;B.foot=.13;
var R={hip:[7.4,84,-.4],knee:[7.6,48.5,-.8],ank:[9.65,8.5,-1.2],sh:[12.1,124.6,-1.6],el:[25.8,108.5,-2.2],wr:[39.8,93.5,.5],waist:[0,99,0],neck:[0,131,-1.8],pel:[0,83,0],fall:[0,143,-5]};
var UA=nz(sub(R.el,R.sh)),LUA=Math.hypot.apply(0,sub(R.el,R.sh)),FA=nz(sub(R.wr,R.el)),LFA=Math.hypot.apply(0,sub(R.wr,R.el)),TH=nz(sub(R.knee,R.hip)),SH=nz(sub(R.ank,R.knee));
/* 식구마다 다른 관절 자리. wy는 무릎과 고관절의 높이 */
function wy(y){var a=R.knee[1],b=R.hip[1];return y<8.5?y:y<48.5?8.5+(y-8.5)*(a-8.5)/40:y<84?a+(y-48.5)*(b-a)/35.5:y<131?b+(y-84)*(131-b)/47:y}
var SH0=[12.1,124.6,-1.6];
/* 남자 몸: 어깨를 넓히고 골반을 좁힌다. 셰이더의 male과 같은 값 */
var bob=false;function use(c){var ml=c.ml||0;R.sh=[12.1+2.3*ml,124.6,-1.6];R.el=[25.8+2.3*ml,108.5,-2.2];R.wr=[39.8+2.3*ml,93.5,.5];bob=c.ey>0;R.hip=[7.4*(1-.07*ml),c.hip,-.4];R.knee=[c.kx,c.knee,-.8];R.ank=[c.ax,8.5,-1.2];R.waist=[0,wy(99),0];R.pel=[0,wy(83),0];TH=nz(sub(R.knee,R.hip));SH=nz(sub(R.ank,R.knee));B.th=Math.hypot.apply(0,sub(R.knee,R.hip))/H;B.sh=Math.hypot.apply(0,sub(R.ank,R.knee))/H}
function m3(v,p){return [v[0]*p[0]+v[1]*p[1]+v[2]*p[2],v[3]*p[0]+v[4]*p[1]+v[5]*p[2],v[6]*p[0]+v[7]*p[1]+v[8]*p[2]]}
function mm(a,b){var o=[];for(var i=0;i<3;i++)for(var j=0;j<3;j++)o.push(a[3*i]*b[j]+a[3*i+1]*b[3+j]+a[3*i+2]*b[6+j]);return o}
function basis(l,u,f){return [l[0],u[0],f[0],l[1],u[1],f[1],l[2],u[2],f[2]]}
function T3(m){return [m[0],m[3],m[6],m[1],m[4],m[7],m[2],m[5],m[8]]}
/* a 방향을 b 방향으로 옮기는 가장 작은 회전 */
function align(a,b){var v=crs(a,b),c=dot(a,b);if(c<-.9995){var p=nz(crs(a,Math.abs(a[0])<.8?[1,0,0]:[0,0,1]));return [2*p[0]*p[0]-1,2*p[0]*p[1],2*p[0]*p[2],2*p[0]*p[1],2*p[1]*p[1]-1,2*p[1]*p[2],2*p[0]*p[2],2*p[1]*p[2],2*p[2]*p[2]-1]}var k=1/(1+c);return [v[0]*v[0]*k+c,v[0]*v[1]*k-v[2],v[0]*v[2]*k+v[1],v[1]*v[0]*k+v[2],v[1]*v[1]*k+c,v[1]*v[2]*k-v[0],v[2]*v[0]*k-v[1],v[2]*v[1]*k+v[0],v[2]*v[2]*k+c]}
function face(u,f){u=nz(u);f=sub(f,mul(u,dot(f,u)));if(Math.hypot.apply(0,f)<.05)f=Math.abs(u[2])>.8?[0,1,0]:[0,0,1];f=nz(sub(f,mul(u,dot(f,u))));return basis(crs(u,f),u,f)}
/* 뼈: 0 골반 1 가슴 2 머리 3·4·5 왼팔(위, 아래, 손) 6·7·8 오른팔 9·10·11 왼다리 12·13·14 오른다리 15 늘어지는 머리카락 */
function place(o,opt){var M=[],J={},b=o.bones;function set(i,m,rest,to){M[i]=[m,sub(to,m3(m,rest))]}function go(i,p){return add(m3(M[i][0],p),M[i][1])}
 if(opt.head&&(opt.head[0]||opt.head[1]||opt.head[2])){var n0=o.N,rt=function(v,k,d){var c=Math.cos(d*DEG),s=Math.sin(d*DEG);return add(add(mul(v,c),mul(crs(k,v),s)),mul(k,dot(k,v)*(1-c)))},n1={l:n0.l,u:n0.u,f:n0.f},tn=function(k,d){n1={l:rt(n1.l,k,d),u:rt(n1.u,k,d),f:rt(n1.f,k,d)}};tn(n0.f,-opt.head[2]);tn(n0.l,opt.head[1]);tn(n0.u,opt.head[0]);o=Object.assign({},o,{N:n1})}
 var P=basis(o.P.l,o.P.u,o.P.f),K=basis(o.K.l,o.K.u,o.K.f),N=basis(o.N.l,o.N.u,o.N.f);set(0,P,R.pel,[0,0,0]);
 var w=add(go(0,R.waist),mul(sub(o.K.u,o.P.u),1.5));set(1,K,R.waist,w);J.w=w;J.n=go(1,R.neck);var hn=J.n;set(2,N,R.neck,hn);J.pel=[0,0,0];
 /* 뒷머리는 아래로 늘어지되, 앞으로 숙이면 등을 따라 눕는다 */
 var hf=[o.N.f[0]*.4+o.K.f[0]*.6,0,o.N.f[2]*.4+o.K.f[2]*.6];if(Math.hypot(hf[0],hf[2])<.15)hf=[o.K.u[0],0,o.K.u[2]];var lean=Math.max(0,Math.min(1,-o.K.f[1]*1.9)),fu=nz(add(mul([0,1,0],1-lean),mul(o.K.u,lean))),fall=face(fu,lean>.5?o.K.f:nz(hf));var wd=o.wind||[0,0,0],bk=opt.wind||0;
 set(15,fall,R.fall,go(2,R.fall));
 [['L',1,3,9],['R',-1,6,12]].forEach(function(s){var S=s[0],k=s[1],a=s[2],l=s[3],f=function(p){return [p[0]*k,p[1],p[2]]},ua=nz(b['ua'+S]),fa=nz(b['fa'+S]),ha=nz(b['ha'+S]);
  var up=Math.max(0,dot(ua,o.K.u)),sh=add(go(1,f(R.sh)),add(mul(o.K.u,5.2*up),mul(o.K.l,-k*2.6*up)));
  var r0=m3(K,f(UA)),m1=mm(align(nz(r0),ua),K);set(a,m1,f(R.sh),sh);var e=go(a,f(R.el));var m2=mm(align(nz(m3(m1,f(FA))),fa),m1);
  /* 손바닥이 몸이나 상대를 보게 아래팔을 조금 비튼다 */
  set(a+1,m2,f(R.el),e);var wr=go(a+1,f(R.wr));var m3h=mm(align(nz(m3(m2,f(FA))),ha),m2);set(a+2,m3h,f(R.wr),wr);J['s'+S]=sh;J['e'+S]=e;J['wr'+S]=wr;J['g'+S]=add(wr,mul(ha,6));
  var th=nz(b['th'+S]),sn=nz(b['sh'+S]),hp=go(0,f(R.hip)),ft=nz(b['ft'+S]);
  var fw=sub(mul(sn,-1),mul(th,-dot(sn,th)));var bend=Math.hypot.apply(0,crs(th,sn)),n=add(mul(o.P.f,1-Math.min(1,bend*2.2)),mul(nz(add(fw,[0,0,1e-5])),Math.min(1,bend*2.2)));if(bend<.12)n=add(mul(o.P.f,.5),[ft[0],0,ft[2]]);
  var t0=T3(face(mul(f(TH),-1),[0,0,1])),mt=mm(face(mul(th,-1),n),t0);set(l,mt,f(R.hip),hp);var kn=go(l,f(R.knee));
  var ff=[ft[0],ft[1],ft[2]],ms=mm(face(mul(sn,-1),add(mul(n,.5),mul(nz(ff),.8))),T3(face(mul(f(SH),-1),[0,0,1])));set(l+1,ms,f(R.knee),kn);var an=go(l+1,f(R.ank));
  var fh=Math.hypot(ft[0],ft[2])||1e-3,uu=nz(sub(mul(sn,-1),mul(ft,dot(mul(sn,-1),ft))));if(o.ft[S])uu=nz(sub([0,1,0],mul(ft,ft[1])));var toe=nz([k*.16,0,1]),mf=mm(basis(crs(uu,ft),uu,ft),T3(basis(crs([0,1,0],toe),[0,1,0],toe)));set(l+2,mf,f(R.ank),an);
  J['h'+S]=hp;J['k'+S]=kn;J['a'+S]=an;J['t'+S]=go(l+2,[k*(R.ank[0]+1.55),1,11.5]);J['heel'+S]=go(l+2,[k*(R.ank[0]-.35),.5,-5.6]);J['ball'+S]=go(l+2,[k*(R.ank[0]+.95),.2,7]);});
 J.hd=go(2,[0,147,0]);J.top=go(2,[0,163,0]);J.nose=go(2,[0,141.4,8.7]);J.bunL=go(2,[14,157,-2]);J.bunR=go(2,[-14,157,-2]);J.seat=go(0,[0,wy(76),-9]);
 /* 바닥에 맞춘다: 가장 낮은 곳이 0, 뛰는 자세는 그만큼 위로 */
 var low=1e9;['L','R'].forEach(function(S){low=Math.min(low,J['heel'+S][1],J['t'+S][1]-1,J['ball'+S][1],J['k'+S][1]-4.6,J['wr'+S][1]-5)});low=Math.min(low,J.seat[1]-3);var c=[-(J.aL[0]+J.aR[0]+J.pel[0]*2)/4,-low+(o.air||0)*H,-(J.aL[2]+J.aR[2]+J.pel[2]*2)/4];
 M.forEach(function(m){m[1]=add(m[1],c)});for(var q in J)J[q]=add(J[q],c);
 var F=new Float32Array(16*12);M.forEach(function(m,i){for(var r=0;r<3;r++){F[i*12+r*4]=m[0][3*r];F[i*12+r*4+1]=m[0][3*r+1];F[i*12+r*4+2]=m[0][3*r+2];F[i*12+r*4+3]=m[1][r]}});
 return {M:F,J:J,look:o.N.f,wind:wd,hand:o.hand,air:(o.air||0)*H}}
function ss(a,b,x){x=Math.max(0,Math.min(1,(x-a)/(b-a)));return x*x*(3-2*x)}
var EX={body:0,tee:1,sport:0,blouse:2,dress:1,hoodie:2,labcoat:3.4,coat:3.6,cardigan:3,maid:1.4,maidb:2,apron:2.6,trim:2.6,shirt:2.2},LOW={skirt:[8,.92,0],dress:[8,.92,0],labcoat:[9,.8,0],coat:[9,.8,0],cardigan:[8,.8,0],maid:[9,.92,.8],maidb:[10,.92,.85],apron:[10,.92,.85]};
/* 꼭짓점 하나가 따라갈 뼈 네 개와 몫 */
function weights(k,p,n){var I=new Uint8Array(n*4),W=new Uint8Array(n*4),q=[],D=[0,1,2,0];
 for(var i=0;i<n;i++){var x=p[3*i]/150,y=p[3*i+1]/150,z=p[3*i+2]/150,ax=Math.abs(x),L=x>=0,w=new Float32Array(16),j;
  if(k==='hand'||k==='fist'||k==='open')w[L?5:8]=1;
  else if(k==='foot'||k==='sneaker'||k==='boots'||k==='loafers'){var f=1-ss(6.5,11.5,y),s2=k==='boots'?1:1;w[L?11:14]=f;w[L?10:13]=1-f}
  else if(k==='cord')w[1]=1;else if(k==='bow'||k==='beret'||k==='glass'||k==='hood'||k==='band'||k==='ribbon'||k==='ear'||k==='drop'||k==='pencil')w[2]=1;
  else if(k==='head'){var nk=Math.hypot(x,z+1.5)<4.9?ss(129,138.5,y):1;w[2]=nk;w[1]=1-nk}
  else if(k==='hairL'||k==='hairS'){var h=ss(k==='hairL'?(bob?112:126):120,bob?138:144,y);if(z>-1&&y>139)h=Math.max(h,.8);w[2]=h;w[15]=1-h}
  else if(k==='scarf'){var c=ss(127,134,y)*.5;w[2]=c;w[1]=1-c}
  else{var arm=0,s0=0;if(EX[k]!=null&&ax>8.5&&y>80){var dx=ax-SH0[0],dy=y-SH0[1],dz=z-SH0[2];s0=dx*UA[0]+dy*UA[1]+dz*UA[2];var d=Math.sqrt(Math.max(0,dx*dx+dy*dy+dz*dz-s0*s0)),g=EX[k],far=ss(9,17,s0);arm=ss(-4,5,s0)*(1-ss(3.3+g*.7+far*(1.3+g*.3),5.6+g*.9+far*(2.8+g*.1),d));if(k==='sport')arm*=.4}
   var body=1-arm;if(arm>0){var e=ss(LUA-3,LUA+3,s0);w[L?3:6]=arm*(1-e);w[L?4:7]=arm*e}
   var ch=ss(91,107,y),nk2=k==='body'?ss(129,137.5,y):0,yc=81.5+.26*z,lw=LOW[k],th=1-ss(yc-8.5,yc+8,y),lr=lw?ss(-lw[0],lw[0],x):ss(-1.6,1.6,x);if(lw)th*=lw[1];if(k==='tee'||k==='hoodie'||k==='blouse'||k==='sport')th*=.55;
   var kn=lw?lw[2]*(1-ss(40,58,y)):1-ss(43,54,y),fo=k==='body'?1-ss(5,9,y):0;body*=1;w[2]+=body*nk2;var b1=body*(1-nk2);w[1]+=b1*ch*(1-th);w[0]+=b1*(1-ch)*(1-th);var t=b1*th;
   [[9,lr],[12,1-lr]].forEach(function(a){var u=t*a[1];w[a[0]]+=u*(1-kn);w[a[0]+1]+=u*kn*(1-fo);w[a[0]+2]+=u*kn*fo})}
  for(j=0;j<4;j++){var b=0;for(var m=1;m<16;m++)if(w[m]>w[b])b=m;q[j]=[b,Math.max(0,w[b])];w[b]=-1}var S=q[0][1]+q[1][1]+q[2][1]+q[3][1]||1,sum=0;for(j=3;j>=0;j--){I[4*i+j]=q[j][0];var z1=j?Math.round(q[j][1]/S*255):255-sum;W[4*i+j]=z1;sum+=z1}}
 return [I,W]}
G.RIG={R:R,use:use,place:place,weights:weights,solve:function(k){return P3.solve(POSES[k])},blend:P3.blend,cam:P3.cam,sh:R.sh,ua:UA};
})(window);
