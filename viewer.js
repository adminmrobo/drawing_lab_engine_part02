/* 연구소 작화 인형 보기 — 외부 라이브러리 없음 */
(function(){
var cv=document.getElementById('gl'),gl=cv.getContext('webgl',{antialias:true,alpha:true,preserveDrawingBuffer:true});if(!gl){document.getElementById('err').hidden=false;return}
gl.getExtension('OES_standard_derivatives');
var VS=`attribute vec3 p;attribute vec4 n,bi,bw;uniform vec4 bn[48];uniform mat4 M;uniform float back,lb;uniform vec2 wy;
float W1(float y){return y<8.5?y:y<48.5?8.5+(y-8.5)*(wy.x-8.5)/40.:y<84.?wy.x+(y-48.5)*(wy.y-wy.x)/35.5:y<131.?wy.y+(y-84.)*(131.-wy.y)/47.:y;}
uniform float bk,sd,ml,ol,part,fit,hout,h2;uniform vec3 wind;varying vec3 P,N,W;varying float w;
void main(){P=p/150.;N=normalize(n.xyz);w=n.w/127.;if(bk>.5&&bk<1.5){W=N;gl_Position=M*vec4(P,1.);return;}float nk=length(vec3(P.x/6.6,(P.y-133.3)/6.6,(P.z-1.2)/8.4));vec3 q=P;
 float aw=0.;for(int i=0;i<4;i++)if(bi[i]>2.5&&bi[i]<8.5)aw+=bw[i]/255.;q.y=mix(W1(q.y),q.y,aw);
 if(ml>0.&&true){float ax=abs(P.x),tr=1.-aw,bd=(part<.5||part>4.5&&part<14.5||part>17.5&&part<18.5||part>28.5&&part<31.5)?1.:0.;float hd=part>1.5&&part<2.5?1.:max(aw,smoothstep(4.,12.,ax)*smoothstep(102.,120.,P.y)*bd);q.x+=sign(P.x)*2.3*ml*hd;if(bd>.5){q.x*=1.+ml*tr*(-.07*exp(-pow((P.y-86.)/11.,2.))+.08*exp(-pow((P.y-103.)/8.,2.)));if(q.z>5.6)q.z=5.6+(q.z-5.6)*(1.-.82*ml*tr*smoothstep(101.,109.,P.y)*smoothstep(130.,122.,P.y));q+=N*ml*(.7*aw+.55*smoothstep(78.,66.,P.y)*tr*smoothstep(8.,14.,P.y));q.xz*=1.+.13*ml*tr*smoothstep(138.,131.,P.y)*smoothstep(124.,130.,P.y)*smoothstep(9.,5.,ax);}}if(part>27.5&&part<28.5&&q.y<98.&&aw<.1)q+=N*.55;if(part>4.5&&part<14.5||part>17.5&&part<18.5||(part>20.5&&part<22.5||part>26.5&&part<28.5))q+=N*fit*smoothstep(1.2,1.7,nk);
 bool hr=part>3.5&&part<4.5;if(hr){float k=smoothstep(141.,126.,P.y)*hout*smoothstep(15.,11.,abs(P.x));q.z+=-k*smoothstep(0.,-6.,P.z)+k*.8*smoothstep(3.,7.,P.z);q.x+=sign(P.x)*k*.2;q.z-=sd*4.6*smoothstep(4.2,6.6,abs(P.x))*smoothstep(-1.,5.,P.z)*smoothstep(153.,147.,P.y)*smoothstep(100.,132.,P.y);}
 vec3 o=vec3(0.),m=vec3(0.);float fl=0.;vec4 h=vec4(q,1.);
 for(int i=0;i<4;i++){float c=bw[i]/255.;int b=int(bi[i]+.5)*3;vec4 A=bn[b],B=bn[b+1],C=bn[b+2];o+=c*vec3(dot(A,h),dot(B,h),dot(C,h));m+=c*vec3(dot(A.xyz,N),dot(B.xyz,N),dot(C.xyz,N));if(b==45)fl+=c;}
 if(hr){float d=max(0.,(141.-P.y)/62.);o+=wind*fl*d*d*30.+wind*fl*d*sin(P.x*.5+P.y*.06)*2.5;o.y=max(o.y,.5+.05*fract(P.x*3.));}
 W=normalize(m);gl_Position=M*vec4(o+W*ol*(hr&&h2>.5&&w>.02&&w<.97?1.8:1.),1.);float bb=back+(part<.5&&w<.5&&P.y<90.?lb*smoothstep(14.,34.,P.y):0.);if(bb>0.){float d=gl_Position.w+bb;gl_Position.z=(1.0060181*d-24.0722168)/d*gl_Position.w;}}`;
var FS=`#extension GL_OES_standard_derivatives : enable
precision highp float;varying vec3 P,N,W;varying float w;uniform float side,back;const vec3 AS=vec3(12.1,124.6,-1.6),AU=vec3(.648,-.761,-.028);uniform float bk,xf;uniform vec3 sk,ac,ik;uniform vec2 dr;float gli=0.,gk=0.;uniform float ol,mode,part,px,fit,cut,shoeTop,h2,tx,cy,ex,my,cz,nz;uniform vec2 bw;uniform sampler2D tex;uniform vec4 er;uniform float ec;uniform vec4 cov;uniform vec3 col;uniform vec4 F[6];uniform vec3 pl[10];uniform vec3 lg;uniform vec3 L,V;
float ln(float d,float s){return 1.-smoothstep(s*.6,s*1.4,abs(d)/max(fwidth(d),1e-4)/px);}
vec3 rgb(float r,float g,float b){return vec3(r,g,b)/255.;}
bool hide(float nk){float y=P.y;if(side*P.x<0.)return true;
 if(part<.5){if(mode>.5&&mode<1.5)return false;if(F[5].y>2.5&&y>93.5)return nk>1.05&&abs(P.x)<9.9-.16*(y-118.)*step(118.,y);bool arm=w>=.5;if(arm)return dot(vec3(abs(P.x),P.y,P.z)-AS,AU)<cov.y;return (y>cov.x&&nk>1.05&&!(F[5].y>.5&&F[5].y<1.5&&P.z>0.&&abs(P.x)<(y-119.)*.5+.9))||(y<=93.5&&y>cov.w);}
 if(part>4.5&&part<5.5&&cut<-.5&&abs(P.x)>10.4-.16*(P.y-118.)*step(118.,P.y))return true;if(part>4.5&&P.y<cut&&(part<15.5||part>17.5))return true;if(part>15.5&&part<17.5&&P.y>shoeTop)return true;return false;}
void paint(){vec3 ink=ik;float nk=length(vec3(P.x/6.6,(P.y-133.3)/6.6,(P.z-1.2)/8.4));if(hide(nk))discard;
 if(cy>.5){if(ol>0.)discard;vec3 n=normalize(N);if(!gl_FrontFacing)n=-n;vec3 l=normalize(L+vec3(0.,.25,0.));float d=dot(n,l),k=smoothstep(-.55,.95,d),r=pow(max(dot(n,normalize(l-V)),0.),22.);vec3 g=vec3(.16+.66*k+.10*r)*(.86+.14*smoothstep(-.9,.3,n.y));
  if(cy>1.5&&part>.5&&part<1.5&&P.z>2.){float ax=abs(P.x),es=F[5].z,ln0=0.;vec2 e=vec2(ax-ex,P.y-144.9-F[5].w)/1.19/es;   /* 점토 위에 눈꺼풀 선·눈동자 테두리·눈썹·코·입 선만 긋는다 */
   ln0=max(ln0,smoothstep(.56,.66,w)*smoothstep(.97,.86,w));
   if(w>.75){float b=length(vec2(e.x+.12,e.y-.08)/(vec2(1.36,1.72)*1.22));ln0=max(ln0,smoothstep(.09,.04,abs(b-1.)));ln0=max(ln0,.8*smoothstep(.42,.36,b));}
   vec2 q=vec2(ax-ex,P.y-144.9-F[5].w-3.7*es-bw.x);if(abs(q.x)<1.75)ln0=max(ln0,smoothstep(.10,.05,abs(q.y+.09*q.x*q.x-.10*q.x)));
   if(abs(P.x)<1.45)ln0=max(ln0,smoothstep(.08,.04,abs(P.y-my+.22-.2*P.x*P.x/2.1)));
   if(abs(P.x-.1)<.06&&abs(P.y-nz+.05)<.2)ln0=1.;
   g=mix(g,vec3(.12),ln0*.9);}
  gl_FragColor=vec4(g,1.);return;}
 if(ol>0.&&mode<1.5&&(part>8.5&&part<10.5||(part>21.5&&part<22.5||part>26.5&&part<28.5))&&P.y<92.&&(N.y<-.3||dot(N.xz,P.xz)<0.||dot(normalize(W),V)>.1||part>21.5)){gl_FragColor=vec4(col*.6*vec3(.94,.93,1.),1.);return;}if(ol>0.){gk=1.;gl_FragColor=vec4(mode>1.5&&mode<2.5?rgb(45.,50.,78.):ink,1.);return;}
 bool inn=back>0.||((part>8.5&&part<10.5||(part>21.5&&part<22.5||part>26.5&&part<28.5))&&P.y<90.&&(dot(N.xz,P.xz)<0.||N.y<-.45));if(inn){gl_FragColor=vec4(col*(back>0.?1.:.6)*vec3(.94,.93,1.),1.);return;}
 vec3 n=normalize(N),c;float x=P.x,y=P.y,z=P.z,ax=abs(x),li=0.;bool arm=w>.45;vec3 skin=sk;
 if(mode>1.5&&mode<2.5){gl_FragColor=vec4(rgb(45.,50.,78.),1.);return;}bool cl=mode<.5||mode>2.5;
 float df=dot(normalize(W),L)*.5+.5;
 if(part>3.5&&part<4.5){bool nv=w>.47;float tt=w<.47?clamp((w-.04)/.41,0.,1.):w<.97?clamp((w-.54)/.41,0.,1.):0.;c=nv?pl[2]:pl[0];if(h2>.5&&w>.02&&w<.97){c*=mix(.90,1.05,smoothstep(.0,.55,tt));float zz=tt+.03*sin(x*2.3+z*1.7);c=mix(c,nv?pl[3]:pl[1],smoothstep(150.,145.,y)*smoothstep(137.,143.,y)*(.8*smoothstep(.04,.0,abs(zz-.30)-.035)+.5*smoothstep(.03,.0,abs(zz-.39)-.01)));c*=mix(1.,.86,smoothstep(.62,.95,tt));}float th=atan(x,z+1.2),zg=abs(fract(th*3.1)-.5)*2.,by=(y-(155.2+.55*zg+.25*sin(th*17.)))*(h2>.5?.6:.8);if(ax<8.3&&y>150.)c=mix(c,nv?pl[3]:pl[1],(h2>.5?.75:.6)*(1.-smoothstep(.3,.62,abs(by)))*smoothstep(.1,.45,zg));
  if(y<146.&&z<-3.){float q=x*(lg.z>0.?.36:.62)+.35*sin(y*.06)+lg.z*.36*smoothstep(136.,118.,y)*sin(y*.27+x*.2);li=max(li,.14*ln(fract(q)-.5,.6)*step(.2,abs(n.z)));}if(mode>.5&&mode<1.5)c=mix(c,vec3(.93),.45);}
 else if(part>4.5){c=col;float hy=cut>0.?cut:0.;bool fr=z>0.;
  if(part<5.5||part>17.5&&part<18.5){ /* 티셔츠·블라우스 */
   if(fr&&part<5.5){float a1=y-(107.5+.32*(ax-4.)+.05*(ax-4.)*(ax-4.)),a2=y-(98.+.22*x-.02*x*x),a3=y-(94.6-.16*x-.012*x*x),a4=y-(118.6+.9*(ax-9.));
    li=max(li,.42*ln(a1,.6)*step(3.4,ax)*step(ax,8.6));li=max(li,.42*ln(a2,.6)*step(-1.,x)*step(x,8.));li=max(li,.42*ln(a3,.6)*step(-8.,x)*step(x,1.5));li=max(li,.5*ln(a4,.6)*step(9.,ax)*step(ax,11.4));}
   if(part<5.5)li=max(li,.7*max(ln((nk-1.17)*6.,.7),ln(y-92.7-.012*z*z,.7)*step(ax,14.)));else if(fr&&y<124.){li=max(li,.45*ln(x,.7));if(abs(fract((y-94.)/6.)-.5)<.07&&ax<.45)c=mix(c,vec3(.75),.8);}}
  else if(part<6.5){li=max(li,.6*ln(y-max(73.2,hy+1.4),.7)*step(3.,ax));if(fr)li=max(li,.8*ln(x,.8)*step(76.,y));li=max(li,.45*ln(z-.5-.12*(y-80.),.7)*step(10.,ax));}
  else if(part<7.5){if(y<87.4&&ax<17.5)c*=.94;li=max(li,.7*ln(y-87.4,.8)*step(ax,17.5));if(fr&&ax<17.){float sl=(y-99.)+2.*(ax-5.6);li=max(li,.75*ln(y-99.2,.8)*step(ax,5.6));li=max(li,.75*ln(sl,.8)*step(5.6,ax)*step(ax,8.4));li=max(li,.75*ln(ax-8.4,.8)*step(y,93.4)*step(87.4,y));
     float sx=ax-(2.1+.03*(125.-y));if(abs(sx)<.36&&y>112.&&y<125.5){c=vec3(.98);if(abs(sx)>.24)li=.5;}}}
  else if(part<8.5){if(y<17.4&&hy<13.)c=mix(c,vec3(.93,.95,1.),.5);if(fr)li=max(li,.75*ln(x,.8)*step(79.,y));li=max(li,.4*ln(z-.4,.7)*step(3.,ax)*step(17.5,y));if(fr)li=max(li,.6*ln(length(vec2(ax-13.6,y-93.)/vec2(5.4,8.))-1.,.8));if(hy<13.)li=max(li,.6*ln(y-17.4,.8));else li=max(li,.6*ln(y-hy-1.4,.7));li=max(li,.5*ln(y-90.4,.7));}
  else if(part<9.5){li=max(li,.7*ln(y-93.4,.8));li=max(li,.6*ln(y-hy-1.3,.7));}
  else if(part<10.5){if(y>98.2&&y<101.4){c=mix(c,rgb(236.,128.,150.),.85);if(fr&&ax<1.7){c=vec3(.97);if(ax<1.&&abs(y-99.8)<.8)c=rgb(236.,128.,150.);}}li=max(li,.6*max(ln(y-98.2,.8),ln(y-101.4,.8)));li=max(li,.55*ln(y-hy-1.3,.7));li=max(li,.6*ln((nk-1.13)*6.,.7));}
  else if(part<11.5){li=max(li,.7*ln(y-109.8,.8));}
  else if(part<12.5){li=max(li,.6*ln(y-max(14.6,hy+1.6),.7));li=max(li,.6*ln(y-91.2,.7));if(fr&&abs(ax-.9-.05*(91.-y))<.22&&y>82.&&y<91.)c=vec3(.95);if(fr)li=max(li,.55*ln(ax-11.8-.25*(y-86.),.8)*step(80.,y));}
  else if(part<14.5){float pk=max(abs(ax-12.4)-3.6,abs(y-(part<13.5?77.:82.))-5.2);if(fr&&N.z>.15)li=max(li,.7*ln(pk,.8));if(part>13.5&&fr&&abs(ax-5.6)<.62&&abs(fract((y-74.)/12.)-.5)<.055&&y<112.)c=rgb(226.,190.,120.);if(N.z*z<0.&&ax<14.&&N.y<.7)c*=.86;}
  else if(part<15.5){float gx=abs(fract(x*.34+z*.2)-.5),gy=abs(fract(y*.34)-.5);c=mix(vec3(.97),col,.5*step(.25,gx)+.5*step(.25,gy));}
  else if(part<16.5){if(y<2.15)c=vec3(.98);else if(z>13.2&&y<4.6)c=vec3(.97);li=max(li,.7*ln(y-2.15,.8));li=max(li,.6*ln(z-13.2,.8)*step(y,4.7)*step(2.15,y));if(y>4.4&&z>3.4&&z<12.&&abs(fract(z*.62)-.5)<.17&&abs(ax-10.6)<1.7)c=vec3(1.);}
  else if(part>31.5){c=part<32.5||part>33.5&&part<34.5||part>35.5?ac:pl[0];if(part<32.5)li=max(li,.55*ln(length(vec2(x+2.2,y-161.2))-1.9,.8));else if(part>32.5&&part<33.5)li=max(li,.35*max(ln(fract(atan(x-1.2,z+1.6)*2.6)-.5,.6)*step(158.,y),ln(y-155.6-.13*(x-1.2),.7)));else if(part>34.5&&part<35.5){li=max(li,.5*ln(length(vec2(x/7.9,(y-144.8)/8.9))-1.06,.7)*step(0.,z));if(z>1.&&y>159.&&ax>6.)c=mix(c,vec3(1.),.10*smoothstep(1.7,.9,abs(ax-6.4-(y-157.)*.23)));}}
  else if(part>28.5){
   if(part<29.5){c=w<.09?rgb(226.,128.,132.):w<.15?rgb(178.,184.,196.):w<.84?rgb(246.,184.,52.):w<.94?rgb(236.,200.,156.):rgb(52.,50.,60.);}
   else if(part<30.5){if(!arm){if(z>0.&&ax<1.5&&y<120.5){li=max(li,.5*ln(x-1.2,.7));if(abs(x)<.38&&abs(fract((y-99.)/6.)-.5)<.065)c=vec3(.93);}li=max(li,.35*ln(z+3.5-(y-126.)*.2,.6)*step(112.,y));}else{float d=dot(vec3(ax,y,z)-AS,AU);li=max(li,.65*max(ln(d-19.8,.8),ln(d-23.4,.8)));}if(y>126.)li=max(li,.0);}
   else{if(y>96.5&&(z<0.||ax>2.0))c*=.62;if(y>96.4&&z>0.&&ax<2.){c=rgb(206.,210.,220.);if(ax<1.2&&abs(y-98.)<.8)c=col*.6;}li=max(li,.5*ln(y-96.5,.7));if(z>0.){li=max(li,.45*ln(ax-7.4+(y-95.)*.02,.6)*step(y,80.));li=max(li,.55*ln(ax-9.6-(96.-y)*.42,.7)*step(86.,y)*step(y,96.));li=max(li,.55*ln(x,.7)*step(80.,y)*step(y,96.));}li=max(li,.6*ln(y-11.2,.7));}if(mode>2.5&&part>29.5){float g=w*6.+fit;c=mix(rgb(230.,84.,120.),mix(rgb(250.,212.,160.),rgb(200.,224.,244.),smoothstep(1.4,3.6,g)),smoothstep(.75,1.5,g));}
  }
  else if(part>25.5){
   if(part<26.5){c=mix(rgb(150.,154.,168.),rgb(250.,251.,255.),smoothstep(-.3,.7,N.x*sign(x)*.4+N.y*.7+N.z*.4));}
   else if(part<27.5){li=max(li,.5*ln(y-hy-2.2,.7));if(z>0.&&y>101.)li=max(li,.4*ln(x,.6));}
   else{float a=atan(x,z);if(y<96.){float ed=min((1.02-.10*clamp((y-60.)/38.,0.,1.)-abs(a))*16.,y-(36.+7.*pow(clamp((abs(a)-.55)/.5,0.,1.),2.)));if(z>-2.){li=max(li,.55*ln(ed-3.,.7));if(ed<3.)li=max(li,.3*ln(fract(a*9.5+y*.23)-.5,.6));}}
    else if(abs(y-99.6)<2.2)li=max(li,.55*max(ln(y-98.,.7),ln(y-101.2,.7)));else if(z>0.&&ax<5.6&&y<120.)li=max(li,.4*ln(y-118.,.6));}
  }
  else if(part>24.5){c=rgb(196.,150.,98.);if(w>.5){c=rgb(178.,126.,78.);if(abs(abs(x)-11.)<1.1)c=rgb(92.,98.,120.);li=max(li,.4*ln(fract(z*.22+y*.03)-.5,.6));}}
  else if(part>18.5){
   if(part<19.5){float a=atan(x,y-149.6),rr=length(vec2(x,y-149.6))-1./sqrt(pow(sin(a)/10.5,2.)+pow(cos(a)/11.3,2.));li=max(li,.45*ln(rr-.75,.7));li=max(li,.3*ln(fract(a*24./6.2832*1.)-.5,.6)*step(.9,rr));}
   else if(part<20.5)li=max(li,.35*ln(length(vec3(x-10.9,y-147.4,z-2.2))-1.1,.7));
   else if(part<21.5){li=max(li,.7*ln(y-82.4,.8));if(y<82.4||w<0.)li=max(li,.22*ln(fract((ax+z*.7)*.55)-.5,.5));bool fr2=z>0.&&N.z>.1;float op=2.+4.4*pow(clamp((118.-y)/39.,0.,1.),.8);if(fr2)li=max(li,.6*ln(ax-op-1.5,.8));if(fr2&&x>0.&&abs(ax-op-.75)<.42&&abs(fract((y-86.)/8.)-.5)<.055&&y<118.)c=rgb(122.,78.,50.);if(N.z*z<0.&&ax<14.&&N.y<.7)c*=.86;}
   else if(part<22.5){li=max(li,.6*max(ln(y-97.4,.8),ln(y-101.,.8)));li=max(li,.6*ln(y-hy-5.6,.7));if(y<hy+5.6)li=max(li,.25*ln(fract(atan(x,z)*34./6.2832)-.5,.6));if(z>0.&&y>101.){li=max(li,.5*ln(ax-5.2-.05*(y-101.),.7));if(ax<.4&&abs(fract((y-101.)/5.)-.5)<.08)c=vec3(.72);}li=max(li,.6*ln((nk-1.08)*6.,.7));}
   else if(part<23.5){float gx=abs(fract(x*.8)-.5),gy=abs(fract(y*.8)-.5);float pd=step(col.b*1.3,col.r);c=mix(col,rgb(38.,42.,74.),pd*(.55*step(.36,gx)+.45*step(.36,gy)));if(pd>.5&&min(abs(gx-.2),abs(gy-.2))<.03)c=mix(c,rgb(226.,170.,90.),.5);li=max(li,.6*ln(ax-1.05,.8));}
   else {if(y<1.7)c*=.55;li=max(li,.7*ln(y-1.75,.8));li=max(li,.6*ln(length(vec2((ax-lg.x-.4)/3.6,(z-4.6)/5.2))-1.,.8)*step(3.,y));if(abs(z-5.2)<1.1&&y>3.)c*=.88;}
  }
  else {if(y<2.15)c=rgb(60.,48.,46.);li=max(li,.7*ln(y-2.15,.8));li=max(li,.55*ln(y-(shoeTop<30.?shoeTop:28.),.8));}
  if(N.y<-.75&&(part>8.5&&part<10.5||part>12.5&&part<14.5||(part>20.5&&part<22.5||part>26.5&&part<28.5)))c*=.5;
  if(mode>2.5&&(part<15.5||part>17.5&&part<18.5||(part>20.5&&part<22.5||part>26.5&&part<28.5))){float g=w*6.+fit;c=mix(rgb(230.,84.,120.),mix(rgb(250.,212.,160.),rgb(200.,224.,244.),smoothstep(1.4,3.6,g)),smoothstep(.75,1.5,g));}
 }
 else if(cl){c=skin;
  if(xf>.5&&part<.5){float d=dot(vec3(ax,y,z)-AS,AU);if(arm?abs(d-38.6)<.85:abs(y-12.6)<.8)c=ac;if(F[5].y>1.5&&F[5].y<2.5&&!arm){float u=y>87.&&z>0.?ax-.26:9.;if(y<130.&&u<0.||abs(y-99.)<.3)c=ac;}}
  if(xf<.5&&part<.5&&z>0.){li=max(li,.4*ln(y-49.4-.25*(ax-lg.y)*(ax-lg.y),.6)*step(abs(ax-lg.y),1.3));li=max(li,.35*ln(y-129.4-.10*(ax-1.),.6)*step(1.2,ax)*step(ax,3.8));}
  if(xf>.5&&part>.5&&part<1.5&&z>1.){float s=x>0.?1.:-1.;vec3 wh=rgb(250.,251.,255.);vec2 e0=vec2(ax-ex,y-144.9),e=e0-vec2(F[1].x*s*.75,F[1].y*.5);float op=x>0.?F[0].x:F[0].y,big=max(op-1.,0.);
   float ck=length(vec2(ax-5.75,y-141.3)/vec2(1.0,.62));if(ck<1.)c=mix(c,rgb(238.,112.,142.),.62+.38*F[3].z);
   if(F[4].x>0.)c=mix(c,rgb(96.,104.,190.),F[4].x*.5*smoothstep(146.5,150.,y));
   if(F[4].z>.5){float t=clamp((e0.x+1.6)/3.2,0.,1.);if(abs(abs(e0.y+.1)-t*1.15)<.27&&abs(e0.x)<1.7)c=wh;}
   else if(F[5].x>.5){if(length(e0)<.5)c=wh;}
   else if(op>.12){vec2 r=vec2(1.15,1.7)*mix(.55,1.,clamp(F[0].w,0.,1.))+big*vec2(.9,1.);float up=mix(-.6,1.,clamp(op,0.,1.));if(length(e/r)<1.&&e.y/r.y<up){c=wh;if(F[4].y>.5){vec2 h=abs(e/r.y);if(sqrt(h.x)+sqrt(h.y)<.86)c=ac;}}}
   else {float q=e0.y-(F[0].z>=0.?-.5:.5)-F[0].z*1.35*(1.-e0.x*e0.x/2.9);if(abs(q)<.27&&abs(e0.x)<1.65)c=wh;}
   if(abs(F[1].z)+abs(F[1].w)+abs(F[2].x)>.5&&F[5].x<.5){float by=3.05+F[2].x*s*.55+F[1].w*.75+.38*F[1].z*e0.x;if(abs(e0.x)<1.45&&abs(e0.y-by)<.2)c=rgb(176.,182.,228.);}
   if(F[3].w>.7){if(abs(e0.x-.2)<.55&&e0.y<-1.1&&e0.y>-8.)c=rgb(150.,208.,250.);}else if(F[3].w>.2){vec2 d=(e0-vec2(1.3,-2.5-1.3*F[3].w))/vec2(.36,.52);d.x*=1.+.7*max(d.y,0.);if(length(d)<1.)c=rgb(150.,208.,250.);}
   float hw=1.2*F[2].z,u=(x/1.2-F[3].x)/hw,u2=u*u,yy=139.05+(y-my)/1.2,yb=138.9+F[2].w*.5*u2*max(hw,.8)+F[3].y*.15*sin(u*8.5),mo=F[2].y;if(abs(u)<1.){float r=sqrt(1.-u2),yu=yb+mo*(.75-.55*clamp(F[2].w,-.6,1.))*r,yl=yb-mo*2.25*r;if(mo>.06&&yy<yu&&yy>yl)c=rgb(236.,120.,140.);float d=mo>.06?min(abs(yy-yu),abs(yy-yl)):abs(yy-yb);if(d<.13)c=wh;}
  }
  if(xf<.5&&part>.5&&part<1.5&&z>3.){float s=x>0.?1.:-1.;vec2 e=vec2(ax-ex,y-144.9-F[5].w)/1.19/F[5].z;float q=clamp(1.-e.x*e.x/5.3,0.,1.),op=x>0.?F[0].x:F[0].y,o1=min(op,1.),big=max(op-1.,0.),q5=pow(q,.55);
   float cl=-.35+F[0].z*.95*(q-.35),up=mix(cl,1.62*q5+.03*e.x,o1)+big*.75*q5,lo=mix(cl,-1.5*pow(q,.7),smoothstep(0.,.6,op))-big*.45*q5+F[4].w*.75*q;vec3 ink2=rgb(44.,34.,56.),sk0=c;
   if(F[4].x>0.)c=mix(c,rgb(122.,134.,186.),F[4].x*.72*smoothstep(141.4,147.,y));
   float ck=length(vec2(e.x-.5,e.y+2.7)/vec2(1.7+.7*F[3].z,.9+.25*F[3].z));c=mix(c,rgb(255.,mix(188.,150.,F[3].z),mix(176.,150.,F[3].z)),(.45+.4*F[3].z+(bw.y<.99?.22:0.))*smoothstep(1.,.2,ck));
   if(ck<.8){float hs=abs(fract(e.x*1.15+e.y*.55)-.5);if(hs<.06&&abs(e.y+2.65)<.40)c=mix(c,rgb(224.,104.,110.),mix(bw.y<.99?.55:.30,.75,F[3].z));}
   vec3 cb=c;
   if(F[4].z>.5){float t=clamp((e.x+1.5)/3.1,0.,1.);if(abs(abs(e.y+.1)-t*1.05)<.23&&e.x>-1.6&&e.x<1.6)c=ink2;}
   else if(F[5].x>.5){if(length(e+vec2(.1,.1))<.42)c=ink2;}
   else{
   if(op>.12&&abs(e.x)<2.3&&e.y<up&&e.y>lo&&(w<.25||w>.75)){c=vec3(1.);vec2 k=vec2(e.x+.12-F[1].x*s*.95,e.y-.08-F[1].y*.62)/F[0].w;float b=length(k/(vec2(1.36,1.72)*(h2>.5?1.22:1.)));if(b<1.){
      float t=clamp(.5-k.y*.36,0.,1.);c=mix(pl[4],pl[5],smoothstep(.22,.92,t));
      float cr=length((k-vec2(0.,-.62))/vec2(1.02,.95));c=mix(c,mix(pl[5],vec3(1.),.42),.85*smoothstep(1.,.5,cr)*smoothstep(-.15,-.95,k.y));
      float an=atan(k.x,k.y);c*=1.-.09*smoothstep(.28,.5,abs(fract(an*5.1)-.5))*smoothstep(.4,.8,b);
      c=mix(c,pl[6],smoothstep(.80,.90,b));
      float pp=length(k/(vec2(.50,.72)*(h2>.5?1.18:1.)));c=mix(c,pl[7],.5*smoothstep(1.45,1.1,pp));if(pp<1.)c=pl[7];
      c=mix(c,pl[7],.50*smoothstep(.2,1.25,k.y));
      if(F[4].y>.5){vec2 h=abs(k-vec2(0.,.1));if(sqrt(h.x)+sqrt(h.y)<1.02)c=rgb(255.,250.,214.);if(length((k-vec2(.6*s,-.85))/vec2(.24,.26))<1.)c=vec3(1.);}
      else{if(length((k-vec2(-.46*s,.66))/vec2(.43,.50))<1.||length((k-vec2(.50*s,-.70))/vec2(.21,.24))<1.)c=vec3(1.);if(length((k-vec2(-.12*s,-1.10))/vec2(.13,.12))<1.)c=mix(c,vec3(1.),.8);}}
      c*=mix(1.,.80,smoothstep(up-.8,up-.15,e.y));
      if(F[3].w>.15&&e.y<lo+.42)c=mix(c,rgb(190.,228.,255.),.85);}
    float lt=((.22+.20*smoothstep(-1.5,1.9,e.x))*smoothstep(-2.3,-1.4,e.x)+.05)*(h2>.5?1.45:1.);if(e.x>-2.1&&e.x<2.55&&abs(e.y-(e.x>2.2?mix(cl,.2,o1)+(e.x-2.2)*mix(-.3,.55,o1):up)-lt*.3)<lt)c=ink2;
    if(op>.5&&e.x>1.1&&e.x<2.4){float fr=fract((e.x-1.1)*1.55),v=e.y-up-lt*.3;if(v>0.&&v<lt+.34*fr*smoothstep(1.1,1.45,e.x))c=ink2;}
   if(op>.12&&F[0].w<.5&&abs(e.x)<2.3&&abs(e.y-lo)<.09)c=ink2;
   if(op>.2&&e.x>-.6&&e.x<2.1&&abs(e.y-lo)<.04+.06*smoothstep(.6,2.,e.x))c=mix(rgb(150.,100.,112.),ink2,smoothstep(.5,1.6,e.x));if(op>.35&&e.x>-1.5&&e.x<1.9&&abs(e.y-up-.60)<.05)c=rgb(204.,128.,120.);}
   if(tx>.5&&F[4].z<.5&&F[5].x<.5&&F[4].y<.5&&op>.2&&abs(F[1].x)+abs(F[1].y)<.03){vec2 uv=(vec2(ax,y)-er.xy)/(er.zw-er.xy);float cyv=(ec-er.y)/(er.w-er.y);uv.y=cyv+(uv.y-cyv)/min(op,1.35);if(uv.x>0.&&uv.x<1.&&uv.y>0.&&uv.y<1.){vec4 t=texture2D(tex,uv);t.a*=smoothstep(.30,.55,normalize(N).z);c=mix(w>.75?sk0:cb,t.rgb,t.a);}}   // 그려 둔 눈 그림을 입힌다. 눈을 덜 뜨면 그림을 위아래로 줄인다(감은 눈과 시선 이동은 수식으로 그린다)
   if(F[3].w>.7){float w0=.62+.10*sin(e.y*3.),d=abs(e.x-.35);if(d<w0&&e.y<lo+.1&&e.y>-7.8){c=mix(rgb(150.,208.,250.),rgb(232.,247.,255.),smoothstep(.1,.5,abs(e.x-.2)));if(d>w0-.1)c=rgb(88.,150.,214.);}}
   else if(F[3].w>.2){vec2 d=(e-vec2(1.05,-2.35-1.6*F[3].w))/vec2(.3,.44);d.x*=1.+.7*max(d.y,0.);if(length(d)<1.)c=length(d)>.72?rgb(98.,160.,220.):rgb(206.,236.,255.);}
   float by=2.95+F[2].x*s*.55+F[1].w*.95+(-.10+.36*F[1].z+.2)*e.x-.09*e.x*e.x;if(abs(e.x-.1)<1.9&&abs(e.y-by)<(.18+.05*abs(F[1].z))*mix(1.,.38,smoothstep(-.6,2.,e.x)))c=pl[8];
   /* 입: 벌림, 폭, 꼬리, 치우침, 떨림 */
   float mx0=x,my0=y;x/=1.3;y=139.05+(y-my)/1.3;float hw=1.25*F[2].z,u=(x-F[3].x)/hw,u2=u*u,wv=F[3].y*.15*sin(u*8.5),yb=138.9+F[2].w*.45*u2*max(hw,.8)+wv,mo=F[2].y;
   if(abs(u)<1.){float r=sqrt(1.-u2),yu=yb+mo*(.75-.55*clamp(F[2].w,-.6,1.))*r,yl=yb-mo*2.25*r;
    if(mo>.06&&y<yu&&y>yl){c=rgb(142.,44.,62.);if(length(vec2(u*1.15,(y-(yb-mo*2.25))/(mo*1.25)))<1.)c=rgb(238.,122.,128.);if(F[2].w>.4&&mo>.35&&y>yu-mo*.5)c=vec3(1.);}
    float d=mo>.06?min(abs(y-yu),abs(y-yl)):abs(y-yb);if(d<(bw.y<.99?.06:.095))c=bw.y<.99?rgb(122.,52.,56.):rgb(150.,58.,70.);}x=mx0;y=my0;
   float ny=nz;if(bw.y<.99){if(abs(x-.1)<.05&&abs(y-ny+.05)<.2)c=rgb(150.,92.,84.);c=mix(c,vec3(1.,.98,.95),.7*smoothstep(1.,.5,length((vec2(x,y)-vec2(-.05,ny+.85))/vec2(.13,.45))));}else if(length((vec2(x,y)-vec2(.12,ny))/vec2(.2,.3))<1.)c=rgb(226.,160.,142.);}
 }else{ /* 구조: 덩어리마다 한 가지 색 */
  vec3 H=rgb(255.,226.,168.),R=rgb(158.,196.,238.),Wt=rgb(226.,232.,240.),Pv=rgb(244.,170.,158.),U=rgb(188.,220.,190.),F=rgb(222.,238.,206.);
  if(part>.5&&part<1.5){c=y>135.6?H:Wt;li=max(li,ln(y-145.1,.8)*step(135.6,y));}
  else if(part>1.5&&part<2.5)c=H;else if(part>2.5)c=H;
  else if(arm){float as=dot(vec3(ax,y,z)-AS,AU);c=as<21.2?U:F;li=max(li,ln(as-21.2,1.2));li=max(li,ln(as-40.6,1.));li=max(li,ln(w-.45,1.2));}
  else{c=y>129.5?Wt:y>106.?R:y>96.5?Wt:y>76.?Pv:y>48.5?U:F;li=max(li,max(ln(y-129.5,1.),max(ln(y-106.,1.2),ln(y-96.5,1.2))));li=max(li,max(ln(y-76.,1.2),ln(y-48.5,1.2)));li=max(li,ln(w-.45,1.2));
   li=max(li,.45*max(ln(y-116.8,.7),max(ln(y-84.5,.7),max(ln(y-33.,.7),ln(y-62.,.7)))));}
  if(part<1.5&&!arm&&y>76.&&ax<3.&&abs(z)>1.){float q=ln(x,1.5);c=mix(c,rgb(217.,45.,96.),q);}
  if(part<.5&&!arm&&y<76.){float cx=y>48.?mix(lg.y,7.6,(y-48.)/28.):mix(lg.x,lg.y,y/48.);c=mix(c,rgb(217.,45.,96.),ln(ax-cx,1.1)*step(.35,abs(n.z)));}
 }
 if(cl&&xf<.5&&part>.5&&z>3.&&(part<1.5||(part>3.5&&part<4.5))){vec2 e=vec2((ax-ex),y-144.9-F[5].w-3.7*F[5].z-bw.x-F[1].w*1.0-F[2].x*(x>0.?.6:-.6));if(abs(e.x)<1.75&&abs(e.y+.09*e.x*e.x-(.10+.36*F[1].z)*e.x)<(.20+.05*abs(F[1].z))*bw.y*mix(1.,.38,smoothstep(-.6,1.75,e.x)))c=mix(c,bw.y<.99?mix(pl[9],ik,.55):pl[9],part>1.5?.85:.95);}
 gli=li;if(bk>.5&&bk<1.5){gl_FragColor=vec4(mix(c,ink,li*.85),1.);return;}if(bk>3.5&&part>.5&&part<1.5)gli=max(gli,smoothstep(.62,.4,dot(c,vec3(.3,.6,.1))));
 bool skn=cl&&xf<.5&&part<3.5,fc=skn&&part>.5&&part<1.5;float s=fc?smoothstep(.46,.42,df):smoothstep(.50,.44,df);vec2 g=gl_FragCoord.xy/px;float h=smoothstep(.25,.75,abs(fract((g.x+g.y*1.15)/5.2)-.5)*2.);if(skn&&part<1.5&&(part>.5||w<.45)&&P.z>-1.5&&abs(P.x)<5.2&&P.y>129.){float cs=smoothstep(134.7,135.2,P.y+cz-.07*P.x*P.x)*smoothstep(136.9,136.3,P.y+cz+.02*P.x*P.x);if(bw.y<.99){float cy0=135.4-cz;cs=smoothstep(cy0-3.6,cy0-1.9,P.y-.09*P.x*P.x-.25*max(0.,1.5-P.z))*smoothstep(cy0+1.2,cy0+.2,P.y)*smoothstep(4.8,3.8,P.z)*smoothstep(-2.2,.3,P.z);}if(cs>s){s=cs;h=1.;}}if(fc)h=1.;bool hf=cl&&h2>.5&&part>3.5&&part<4.5&&w>.02&&w<.97;if(hf){s=smoothstep(.58,.53,df);h=1.;}
 c=mix(c,c*(skn?vec3(.94,.80,.80):hf?(w>.47?vec3(.58,.60,.78):vec3(.78,.61,.68)):vec3(.80,.78,.88)),s*(.62+.38*h));float s2=smoothstep(.27,.21,df);c=mix(c,c*(skn?vec3(.95,.86,.88):vec3(.86,.84,.92)),s2);
 if(hf){float rm=1.-abs(dot(normalize(N),V));c=mix(c,c*vec3(.42,.40,.52),.85*smoothstep(.62,.86,rm));}c+=.03*smoothstep(.80,.92,df);c=mix(c,ink,li*.85);gl_FragColor=vec4(c,1.);}
void main(){paint();if(bk<1.5)return;if(bk<2.5)gl_FragColor=vec4(vec3(clamp((dr.y-1./gl_FragCoord.w)/(dr.y-dr.x),.04,1.)),1.);else if(bk<3.5)gl_FragColor=vec4(1.);else gl_FragColor=vec4(vec3(1.-max(gk,gli)*.9),1.);}`;
function sh(t,s){var o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw gl.getShaderInfoLog(o);return o}
var pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,VS));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,FS));gl.bindAttribLocation(pr,0,'p');gl.bindAttribLocation(pr,1,'n');gl.bindAttribLocation(pr,2,'bi');gl.bindAttribLocation(pr,3,'bw');gl.linkProgram(pr);gl.useProgram(pr);
var TX={};function loadTex(who){var wh=WHO[who];if(!wh.eyeTex||TX[who]!==undefined)return;TX[who]=null;var im=new Image();im.onload=function(){var t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,true);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,im);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);TX[who]=t;S.one=true;draw()};im.src=wh.eyeTex}
var U={};['bk','lb','sd','ml','xf','sk','ac','ik','dr','F','pl','lg','wy','bn','back','wind','side','M','ol','mode','part','px','L','V','fit','cut','cov','col','hout','shoeTop','h2','tx','tex','er','ec','cy','ex','my','cz','bw','nz'].forEach(function(k){U[k]=gl.getUniformLocation(pr,k)});
function buf(t,d){var b=gl.createBuffer();gl.bindBuffer(t,b);gl.bufferData(t,d,gl.STATIC_DRAW);return b}
/* 식구: 색과 관절 자리. pl = 머리, 윤기, 줄무늬 가닥, 그 윤기, 눈동자 어두운 색·밝은 색·테두리·동공, 눈썹, 머리 위 눈썹 */
var WHO={haru:{h2:1,bw:[1.15,.5],es:.613,ex:3.95,my:139.6,nz:142.36,cz:.71,eyeTex:'tex/haru_eye.png',er:[2.069,142.846,6.242,146.889],ec:144.75,pl:[243,132,152,255,192,200,58,76,150,110,132,204,28,62,140,96,196,240,30,52,112,18,30,74,128,56,84,118,36,72],ax:9.65,kx:7.6,knee:48.5,hip:84,lg:[9.8,7.7]},
 moa:{h2:1,bw:[1.15,.5],es:.677,ex:3.95,my:141.03,nz:143.42,cz:-2.23,eyeTex:'tex/moa_eye.png',er:[1.535,143.141,6.191,146.983],ec:144.8,pl:[203,168,143,240,212,188,184,147,122,226,194,168,132,66,18,240,176,74,92,46,22,54,26,14,132,88,66,120,76,56],ax:6.52,kx:6.6,knee:46.6,hip:81.2,lg:[6.6,6.6,1.7]},
 sia:{h2:1,bw:[1.15,.5],es:.604,ex:3.95,my:140.53,nz:143.0,cz:-1.54,eyeTex:'tex/sia_eye.png',er:[1.646,143.2,5.87,146.592],ec:144.8,pl:[74,66,80,150,138,156,56,49,62,122,112,128,58,60,72,164,170,186,44,46,56,26,26,34,70,58,68,30,24,34],ax:6.4,kx:7.4,knee:46.4,hip:82,lg:[6.5,7.4],eye:.93},
 teacher:{pl:[52,56,86,112,120,164,40,43,70,90,96,136,56,62,72,158,166,178,40,44,54,24,26,34,44,44,66,22,24,46],ax:6.95,kx:7.5,knee:46.6,hip:82,lg:[7.1,7.5],h2:1,eye:1,es:.654,ey:.7,ex:3.4,my:139.3,nz:141.5,cz:.5,bw:[.15,.8],eyeTex:'tex/teacher_eye.png',er:[1.486,144.511,5.908,146.887],ec:145.6},
 x1:{base:'haru',xf:1,ac:[238,112,150],pl:[40,42,72,78,82,130,34,36,64,70,74,120,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],ax:9.65,kx:7.6,knee:48.5,hip:84,lg:[9.8,7.7]},
 x2:{base:'haru',xf:1,ml:1,ac:[44,190,186],pl:[40,42,72,78,82,130,34,36,64,70,74,120,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],ax:9.65,kx:7.6,knee:48.5,hip:84,lg:[9.8,7.7]},
 x3:{base:'haru',xf:1,ac:[240,184,60],pl:[40,42,72,78,82,130,34,36,64,70,74,120,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],ax:9.65,kx:7.6,knee:48.5,hip:84,lg:[9.8,7.7]}};
var GC={};var G={},PT={body:0,head:1,hand:2,fist:2,open:2,foot:3,hairL:4,hairS:4,tee:5,shorts:6,hoodie:7,jeans:8,skirt:9,dress:10,sport:11,jogger:12,labcoat:13,coat:14,scarf:15,sneaker:16,boots:17,blouse:18,band:19,ribbon:20,cardigan:21,maid:22,tie:23,loafers:24,maidb:27,apron:28,pencil:29,shirt:30,slacks:31,trim:28,ear:2,drop:26,bow:32,beret:33,glass:34,hood:35,cord:36};
async function load(who){if(!GC[who]){var bs=WHO[who].base,b0=bs?GC[bs]||await fetchDoll(bs):null,g0=await fetchDoll(who);if(b0){GC[bs]=b0;var g1=Object.assign({},b0);delete g1.hairL;delete g1.hairS;delete g1.ear;g0=Object.assign(g1,g0)}GC[who]=g0}G=GC[who];RIG.use(WHO[who]);RC={};FC={};S.who=who;ready=true;draw()}
async function fetchDoll(who){var DOLL=window.DOLLS&&DOLLS[who];if(!DOLL){await new Promise(function(ok,no){var t=document.createElement('script');t.src=who+'_doll.js';t.onload=ok;t.onerror=no;document.head.append(t)});DOLL=DOLLS[who]}var G1={};var b=atob(DOLL.z),a=new Uint8Array(b.length);for(var i=0;i<b.length;i++)a[i]=b.charCodeAt(i);var r=await new Response(new Blob([a]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer();DOLL.z='';
 for(var k in DOLL.h){var h=DOLL.h[k],o=h[0],n=h[1],m=h[2],d=new Int16Array(r,o,n*3),P=new Int16Array(n*3),q=new Int8Array(r,o+n*6,n*4),N=new Int8Array(n*4),x,y,s=0;
  for(x=0;x<3;x++)for(s=0,y=0;y<n;y++){s+=d[x*n+y];P[y*3+x]=s}for(x=0;x<4;x++)for(y=0;y<n;y++)N[y*4+x]=q[x*n+y];
  var e=new Int16Array(r,o+n*10+(n*10)%2,m),I=new Uint16Array(m);for(s=0,y=0;y<m;y++){s=(s+e[y])&65535;I[y]=s}
  var bw=RIG.weights(k,P,n);G1[k]={b:buf(gl.ARRAY_BUFFER,bw[0]),w:buf(gl.ARRAY_BUFFER,bw[1]),p:buf(gl.ARRAY_BUFFER,P),n:buf(gl.ARRAY_BUFFER,N),i:buf(gl.ELEMENT_ARRAY_BUFFER,I),c:m,P:P,N:N,I:I}}return G1}
var ready=false;
gl.enableVertexAttribArray(0);gl.enableVertexAttribArray(1);gl.enableVertexAttribArray(2);gl.enableVertexAttribArray(3);gl.enable(gl.DEPTH_TEST);gl.enable(gl.CULL_FACE);
/* 옷마다: 몸을 가릴 높이, 소매 끝, 하의 끝과 길이 범위 */
var TOP={tee:[93.5,7.5],hoodie:[90,37],blouse:[93.5,14],dress:[98,14],sport:[999,-99],maid:[98,14],maidb:[98,35],shirt:[97,19],tank:[93.5,.4],suit:[999,-99]},BOT={shorts:[71,79,4],jeans:[11,66,3.5],skirt:[63.8,74,0],jogger:[10,66,3.5],dress:[63.8,74,0],maid:[37.5,74,0],maidb:[24.2,74,0],slacks:[9.6,66,3.5]};
var S=window.VIEW={who:'haru',band:true,ribbon:true,tie:true,drop:true,apron:true,pencil:true,bow:true,beret:true,glass:true,top:'tee',bot:'shorts',outer:'',scarf:false,shoes:'foot',fit:0,len:0,col:{top:'#c8c6d4',bot:'#60616a',outer:'#f7f8fb',scarf:'#3a3b46',shoes:'#b9a3dc',tie:'#8d2b3b'},yaw:0,pitch:0,mode:0,hair:'hairL',one:true,pose:'stand',seq:null,t:0,grid:true,cam:{yaw:0,pitch:0,dist:3,roll:0,shot:'full'}};
var F0={ol:1,or:1,ar:0,ir:1,gx:0,gy:0,bt:0,bh:0,ba:0,mo:0,mw:1,mc:.6,mx:0,wv:0,bl:0,te:0,sh:0,sp:0,sq:0,ll:0,dt:0,ht:0,hn:0,hr:0};S.F0=F0;S.face=Object.assign({},F0);
function ff(){var f=Object.assign({},S.face),ey=WHO[S.who].eye||1;f.ol*=ey;f.or*=ey;return new Float32Array([f.ol,f.or,f.ar,f.ir,f.gx,f.gy,f.bt,f.bh,f.ba,f.mo,f.mw,f.mc,f.mx,f.wv,f.bl,f.te,f.sh,f.sp,f.sq,f.ll,f.dt,S.top==='shirt'?1:S.top==='suit'||S.mode===1?2:S.top==='tank'?3:0,WHO[S.who].es||1,WHO[S.who].ey||0])}
/* 얼굴과 가슴 위는 카메라를 얼굴 높이로 옮겨 찍는다 */
function near(J,c,asp){var pts=c.shot==='face'?[[J.top,7],[J.hd,11],[J.nose,6],[J.n,0]]:[[J.top,7],[J.hd,12],[J.n,4],[J.sL,8],[J.sR,8],[J.bunL,6],[J.bunR,6]],mn=[1e9,1e9,1e9],mx=[-1e9,-1e9,-1e9];if(c.shot==='face')pts.push([J.bunL,4],[J.bunR,4]);
 pts.forEach(function(p){for(var i=0;i<3;i++){mn[i]=Math.min(mn[i],p[0][i]);mx[i]=Math.max(mx[i],p[0][i])}});var t=[0,1,2].map(function(i){return (mn[i]+mx[i])/320}),R=Math.PI/180,y=c.yaw*R,p=c.pitch*R,D=Math.max(c.dist,.45),f=[-Math.sin(y)*Math.cos(p),-Math.sin(p),-Math.cos(y)*Math.cos(p)],r=[Math.cos(y),0,-Math.sin(y)],u=[r[1]*f[2]-r[2]*f[1],r[2]*f[0]-r[0]*f[2],r[0]*f[1]-r[1]*f[0]],w=(c.roll||0)*R,C=Math.cos(w),N=Math.sin(w),r2=r.map(function(q,i){return q*C+u[i]*N}),u2=u.map(function(q,i){return q*C-r[i]*N}),e=t.map(function(q,i){return q-f[i]*D}),a=1e9,b=-1e9,d=1e9,h=-1e9;
 pts.forEach(function(p){var v=[0,1,2].map(function(i){return p[0][i]/160-e[i]}),o=function(k){return v[0]*k[0]+v[1]*k[1]+v[2]*k[2]},z=o(f),g=p[1]/160/z;a=Math.min(a,o(r2)/z-g);b=Math.max(b,o(r2)/z+g);d=Math.min(d,o(u2)/z-g);h=Math.max(h,o(u2)/z+g)});
 return {e:e,f:f,r:r2,u:u2,D:D,ox:(a+b)/2,oy:(d+h)/2,s:Math.max((h-d)/2*1.05,(b-a)/2/asp*1.05)}}
/* 바닥 격자와 그림자 */
var gp=gl.createProgram();gl.attachShader(gp,sh(gl.VERTEX_SHADER,'attribute vec2 a;uniform mat4 M;varying vec2 v;void main(){v=a;gl_Position=M*vec4(a.x,0.,a.y,1.);}'));gl.attachShader(gp,sh(gl.FRAGMENT_SHADER,`#extension GL_OES_standard_derivatives : enable
precision highp float;varying vec2 v;uniform vec4 s[7];uniform float g,px;void main(){vec2 q=abs(fract(v/40.+.5)-.5)*40.,f=fwidth(v)*px*.75;float l=max(1.-smoothstep(f.x*.5,f.x*1.4,q.x),1.-smoothstep(f.y*.5,f.y*1.4,q.y)),e=smoothstep(230.,90.,length(v));vec3 c=mix(vec3(1.),vec3(.80,.84,.92),l*e*g);float a=0.;for(int i=0;i<7;i++){float d=length((v-s[i].xy))/(s[i].w+s[i].z*.22);a=max(a,smoothstep(1.,.25,d)*.42/(1.+s[i].z*.035));}gl_FragColor=vec4(mix(c,vec3(.50,.52,.64),a),1.);}`));gl.bindAttribLocation(gp,0,'a');gl.linkProgram(gp);
var GU={};['M','s','g','px'].forEach(function(k){GU[k]=gl.getUniformLocation(gp,k)});var gb=buf(gl.ARRAY_BUFFER,new Float32Array([-260,-260,260,-260,-260,260,260,260]));
function lens(C,asp,s){var e=C.e.map(function(q){return q*160}),n=12,z=4000,A=(z+n)/(z-n),B=-2*z*n/(z-n),d=function(q){return -(q[0]*e[0]+q[1]*e[1]+q[2]*e[2])},R=[0,1,2].map(function(i){return (C.r[i]-C.ox*C.f[i])/(s*asp)}),Up=[0,1,2].map(function(i){return (C.u[i]-C.oy*C.f[i])/s}),m=[];for(var i=0;i<3;i++)m.push(R[i],Up[i],A*C.f[i],C.f[i]);m.push(d(R),d(Up),A*d(C.f)+B,d(C.f));return new Float32Array(m)}
var GP=null,GS=null;
/* 나무 망치: 자루 길이 74, 머리는 둥근 통. 두 손목을 지나는 선에 자루를 맞춘다 */
function mkProp(st){var P=[],N=[],I=[],n=20;function cyl(ax,r,a,b,c){var s=P.length/3;for(var e=0;e<2;e++)for(var i=0;i<n;i++){var t=i/n*2*Math.PI,x=Math.cos(t),y=Math.sin(t),h=e?b:a,p=ax?[h,c+y*r,x*r]:[x*r,h,y*r],m=ax?[0,y,x]:[x,0,y];P.push(p[0]*150,p[1]*150,p[2]*150);N.push(m[0]*127,m[1]*127,m[2]*127,c?127:0)}for(i=0;i<n;i++){var j=(i+1)%n;I.push(s+i,s+n+i,s+j,s+j,s+n+i,s+n+j)}
  [[a,-1],[b,1]].forEach(function(q){var s2=P.length/3;for(var i=0;i<n;i++){var t=i/n*2*Math.PI,x=Math.cos(t),y=Math.sin(t),p=ax?[q[0],c+y*r,x*r]:[x*r,q[0],y*r],m=ax?[q[1],0,0]:[0,q[1],0];P.push(p[0]*150,p[1]*150,p[2]*150);N.push(m[0]*127,m[1]*127,m[2]*127,c?127:0)}for(i=1;i<n-1;i++)I.push(s2,s2+i,s2+i+1)})}
 if(st){cyl(0,18.5,56.8,60,0);st=[[12,12],[-12,12],[12,-12],[-12,-12]];st.forEach(function(q){var s=P.length/3;cyl(0,1.7,19.6,57,0);for(var i=s;i<P.length/3;i++){P[3*i]+=q[0]*150;P[3*i+2]+=q[1]*150}})}else{cyl(0,1.7,-9,56,0);cyl(1,9.5,-15,15,56)}
 /* 바깥을 보도록 삼각형 방향을 맞춘다 */
 for(var i=0;i<I.length;i+=3){var a=I[i],b=I[i+1],c=I[i+2],u=[0,1,2].map(function(k){return P[3*b+k]-P[3*a+k]}),w=[0,1,2].map(function(k){return P[3*c+k]-P[3*a+k]}),d=(u[1]*w[2]-u[2]*w[1])*N[4*a]+(u[2]*w[0]-u[0]*w[2])*N[4*a+1]+(u[0]*w[1]-u[1]*w[0])*N[4*a+2];if(d<0){I[i+1]=c;I[i+2]=b}}
 return mk1(P,N,I)}function mk1(P,N,I){var m=P.length/3,bi=new Uint8Array(m*4),bw=new Uint8Array(m*4);for(i=0;i<m;i++)bw[4*i]=255,bi[4*i]=3;return {p:buf(gl.ARRAY_BUFFER,new Int16Array(P)),n:buf(gl.ARRAY_BUFFER,new Int8Array(N)),b:buf(gl.ARRAY_BUFFER,bi),w:buf(gl.ARRAY_BUFFER,bw),i:buf(gl.ELEMENT_ARRAY_BUFFER,new Uint16Array(I)),c:I.length,P:new Int16Array(P),N:new Int8Array(N),I:new Uint16Array(I)}}
function PG(){return POSES[S.pose].dir?GP:GS}
function propM(A){var J=A.J;if(!POSES[S.pose].dir){var M0=new Float32Array(192);[[1,0,0,J.pel[0]],[0,1,0,J.seat[1]-61.5],[0,0,1,J.pel[2]-1]].forEach(function(r,i){M0.set(r,36+4*i)});return M0}var s=function(a,b){return [a[0]-b[0],a[1]-b[1],a[2]-b[2]]},nz=function(a){var l=Math.hypot(a[0],a[1],a[2]);return a.map(function(q){return q/l})},cr=function(a,b){return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]};var a=[0,1,2].map(function(i){return (J.gL[i]+J.gR[i])/2}),u=nz(POSES[S.pose].dir),x=nz(cr(u,[1,.0,.05])),l=nz(cr(x,u)),o=a,M=new Float32Array(192);
 /* 자루 y축 = 두 손을 잇는 선, 머리 x축 = 옆에서 볼 때 앞뒤 */
 for(var r=0;r<3;r++){M[36+r*4]=x[r];M[36+r*4+1]=u[r];M[36+r*4+2]=l[r];M[36+r*4+3]=o[r]}return M}
var RC={};function rigOf(){var k=S.pose,o,hk='|'+[S.face.ht,S.face.hn,S.face.hr].join();if(S.seq){var q=S.seq,t=Math.max(0,Math.min(q.length-1,S.t)),i=Math.min(q.length-2,Math.floor(t));k=q.join()+t.toFixed(3)+hk;if(RC.k===k)return RC.v;var a=RIG.solve(q[i]),b=RIG.solve(q[i+1]),u=t-i;u=u*u*(3-2*u);o=RIG.blend(a,b,u)}else{k+=hk;if(RC.k===k)return RC.v;o=RIG.solve(S.pose)}var pv=RIG.place(o,{head:[S.face.ht,S.face.hn,S.face.hr]}),dr=!S.seq&&POSES[S.pose].dir;if(dr){[[56,12,'wq1'],[56,-12,'wq2']].forEach(function(h){pv.J[h[2]]=[0,1,2].map(function(i){return (pv.J.gL[i]+pv.J.gR[i])/2+dr[i]*h[0]+[0,-dr[2],dr[1]][i]*h[1]})})}RC={k:k,v:pv};return RC.v}
var FC={};function frameOf(A){if(!S.seq)return unit(A.J);var k=S.seq.join();if(FC.k===k)return FC.v;var o={};S.seq.forEach(function(q,i){var J=RIG.place(RIG.solve(q),{}).J;for(var j in J)o[j+(i?'#'+i:'')]=J[j]});FC={k:k,v:unit(o)};return FC.v}
function unit(J){var o={};for(var k in J)o[k]=J[k].map(function(q){return q/160});return {J:o}}
function hex(h){return [1,3,5].map(function(i){return parseInt(h.substr(i,2),16)/255})}
function draw(){if(!ready)return;var q=Math.min(3,Math.max(2,devicePixelRatio||1)),W=cv.clientWidth*q|0,H=cv.clientHeight*q|0;if(S.size){W=S.size[0];H=S.size[1];q=Math.min(W,H)/420}if(!W)return;S.asp=W/H;if(cv.width!==W||cv.height!==H){cv.width=W;cv.height=H}
 gl.viewport(0,0,W,H);var pk=S.pass||0;if(S.clear)gl.clearColor(0,0,0,0);else if(pk===2||pk===3)gl.clearColor(0,0,0,1);else gl.clearColor(1,1,1,1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);var A=rigOf(),U1=frameOf(A),one=S.one,add=one?[0]:[0,90,180],w=W/add.length,asp=w/H,c=S.cam;
 var ne=one&&!S.fr&&(c.shot==='face'||c.shot==='bust');var Cs=ne?[near(A.J,c,S.ar||asp)]:add.map(function(a){return RIG.cam(U1,one?{yaw:c.yaw,pitch:c.pitch,dist:c.dist,roll:c.roll,shot:c.shot==='full'||S.fr||S.seq?'':c.shot,asp:S.ar||Math.min(asp,.6667),pad:1.13}:{yaw:S.yaw+a,pitch:S.pitch,dist:4.6,asp:asp,pad:1.13})}),fr=one&&S.fr;if(fr){var c0=Cs[0],a0=S.ar||asp;c0.s*=fr[0];c0.ox-=fr[1]*c0.s*a0;c0.oy-=fr[2]*c0.s}var s=Math.max.apply(0,Cs.map(function(C){return C.s}));S.s0=s;if(S.lock)s=S.lock;if(S.zm){s*=S.zm;Cs[0].oy+=(1-S.zm)*s*.62/S.zm}Cs[0].sv=s;S.view=Cs[0];S.fov=2*Math.atan(s)*180/Math.PI;S.span=2*s*Cs[0].D*160;
 var su=S.top==='suit',bare=S.mode===1,md=S.top==='maid'||S.top==='maidb',dr=S.top==='dress'||md,bk=dr?S.top:S.bot,bt=BOT[bk],cut=bt[0]+(bt[1]-bt[0])*S.len,sk=bk==='skirt'||dr,tp=TOP[S.top],hd=function(k){return k==='fist'?'fist':k==='open'?'open':'hand'},L=[['body'],['head'],[hd(A.hand.L),'',0,0,1],[hd(A.hand.R),'',0,0,-1],[S.shoes==='foot'||bare?'foot':S.shoes,'shoes'],[S.hair]];
 if(!bare){if(su&&G.cord&&!S.outer)L.push(['cord']);if(sk&&!md&&!su)L.push(['shorts','bot',.62,72.5]);if(!dr&&!su)L.push([S.bot,'bot',1,cut]);if(!su)L.push([S.top==='tank'?'tee':S.top,'top',1,S.top==='tank'?-1:dr?cut:0]);if(S.outer)L.push([S.outer,'outer']);if(S.scarf)L.push(['scarf','scarf'])}if(G.ribbon&&S.ribbon)L.push(['ribbon','rib']);if(G.band&&S.band)L.push(['band','rib']);if(G.ear){L.push(['ear']);if(S.drop&&!bare)L.push(['drop','rib'])}if(G.bow&&S.bow)L.push(['bow']);if(G.beret&&S.beret)L.push(['beret']);if(G.glass&&S.glass)L.push(['glass']);if(G.hood)L.push(['hood']);if(G.pencil&&S.pencil&&!bare)L.push(['pencil','rib']);if(S.top==='maidb'&&!bare&&!S.outer){L.push(['trim','rib']);if(S.apron)L.push(['apron','rib',1,S.len>0?cut+11:0])}if(G.tie&&S.tie&&md&&!S.scarf&&!bare)L.push(['tie','tie']);
 Cs.forEach(function(C,i){gl.viewport(i*w,0,w,H);var m=lens(C,asp,s),ol=Math.max(.03,Math.min(.6,.17*2*s*C.D*160/184)),l=[-.42,.55,-.72],ld=[0,1,2].map(function(a){return C.r[a]*l[0]+C.u[a]*l[1]+C.f[a]*l[2]}),ln=Math.hypot(ld[0],ld[1],ld[2]);
  gl.uniform1f(U.bk,pk);var sv=Math.abs(A.M[24]*C.f[0]+A.M[28]*C.f[1]+A.M[32]*C.f[2]);gl.uniform1f(U.sd,Math.max(0,Math.min(1,(sv-.72)/.22)));if(pk){var zs=Object.keys(A.J).map(function(k){var p=A.J[k];return [0,1,2].reduce(function(a,i){return a+(p[i]-C.e[i]*160)*C.f[i]},0)});gl.uniform2f(U.dr,Math.min.apply(0,zs)-12,Math.max.apply(0,zs)+12)}
  if(S.floor!==false&&!pk&&!S.clear&&C.e[1]>.02&&S.mode!==2){gl.useProgram(gp);gl.disable(gl.DEPTH_TEST);gl.disable(gl.CULL_FACE);[1,2,3].forEach(function(a){gl.disableVertexAttribArray(a)});gl.bindBuffer(gl.ARRAY_BUFFER,gb);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);gl.uniformMatrix4fv(GU.M,false,m);gl.uniform1f(GU.g,S.grid?1:0);gl.uniform1f(GU.px,q);var J=A.J,sp=[];[[J.ballL,9,0],[J.ballR,9,0],[J.heelL,8,0],[J.heelR,8,0],[J.pel,24,14],[J.wrL,7,4],[J.wrR,7,4]].forEach(function(a){sp.push(a[0][0],a[0][2],Math.max(0,a[0][1]-a[2]),a[1])});gl.uniform4fv(GU.s,new Float32Array(sp));gl.drawArrays(gl.TRIANGLE_STRIP,0,4);gl.enable(gl.DEPTH_TEST);gl.enable(gl.CULL_FACE);[1,2,3].forEach(function(a){gl.enableVertexAttribArray(a)});gl.useProgram(pr)}
  gl.uniformMatrix4fv(U.M,false,m);gl.uniform4fv(U.bn,A.M);gl.uniform4fv(U.F,ff());var wh=WHO[S.who];gl.uniform3fv(U.pl,wh.pl.map(function(q){return q/255}));gl.uniform3f(U.lg,wh.lg[0],wh.lg[1],wh.lg[2]||0);gl.uniform2f(U.wy,wh.knee,wh.hip);gl.uniform3f(U.V,C.f[0],C.f[1],C.f[2]);gl.uniform3f(U.wind,A.wind[0],A.wind[1],A.wind[2]);gl.uniform3f(U.L,ld[0]/ln,ld[1]/ln,ld[2]/ln);gl.uniform1f(U.px,q);gl.uniform1f(U.mode,S.mode);
  gl.uniform1f(U.ml,wh.ml||0);gl.uniform1f(U.cy,S.clay|0);gl.uniform1f(U.ex,wh.ex||3.9);gl.uniform1f(U.my,wh.my||139.05);gl.uniform1f(U.cz,wh.cz||0);gl.uniform1f(U.nz,wh.nz||141.35);gl.uniform2f(U.bw,wh.bw?wh.bw[0]:0,wh.bw?wh.bw[1]:1);gl.uniform1f(U.h2,wh.h2||0);loadTex(S.who);var tt=TX[S.who];gl.uniform1f(U.tx,tt?1:0);if(tt){gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,tt);gl.uniform1i(U.tex,0);gl.uniform4fv(U.er,wh.er);gl.uniform1f(U.ec,wh.ec)}gl.uniform1f(U.xf,wh.xf||0);[['sk',wh.sk||(wh.xf?[56,59,96]:[255,224,202])],['ac',wh.ac||[0,0,0]],['ik',wh.xf?[122,128,184]:[38,40,62]]].forEach(function(q){gl.uniform3f(U[q[0]],q[1][0]/255,q[1][1]/255,q[1][2]/255)});gl.uniform1f(U.lb,sk&&!bare&&!su?md?11:5:0);gl.uniform4f(U.cov,bare?999:tp[0],bare?-99:Math.max(tp[1],S.outer?33:-99),0,bare||su?999:md?52:sk?76.5:cut+bt[2]);gl.uniform1f(U.hout,bare?0:(S.outer?4.6:S.top==='hoodie'?3.6:0)+S.fit*.8+(S.scarf?1.6:0));gl.uniform1f(U.shoeTop,!sk&&(S.bot==='jeans'||S.bot==='jogger')&&S.len<.25?16:99);
  var DL=L.filter(function(it){return G[it[0]]}).concat(!S.seq&&POSES[S.pose].prop&&!bare?[['prop','prop']]:[]);S.DL=DL;S.par={bare:bare,cov:[bare?999:tp[0],bare?-99:Math.max(tp[1],S.outer?33:-99),0,bare||su?999:md?cut+2:sk?76.5:cut+bt[2]],hout:bare?0:(S.outer?4.6:S.top==='hoodie'?3.6:0)+S.fit*.8+(S.scarf?1.6:0),shoeTop:!sk&&(S.bot==='jeans'||S.bot==='jogger')&&S.len<.25?16:99};
  DL.forEach(function(it){var k=it[0],g=k==='prop'?PG():G[k],under=it[2]===.62,co=hex(S.col[it[1]]||'#ffffff');if(under)co=co.map(function(z){return z*.6});gl.uniform1f(U.back,under?4:0);gl.uniform3f(U.col,co[0],co[1],co[2]);gl.uniform1f(U.cut,it[3]||0);gl.uniform1f(U.side,it[4]||0);
   gl.uniform1f(U.fit,under?0:it[1]==='outer'?S.fit*1.1:it[1]==='top'&&S.top!=='blouse'&&S.top!=='sport'?S.fit*1.05:S.fit*(S.top==='blouse'&&it[1]==='top'?.8:S.top==='sport'&&it[1]==='top'?.15:1));
   gl.bindBuffer(gl.ARRAY_BUFFER,g.p);gl.vertexAttribPointer(0,3,gl.SHORT,false,0,0);gl.bindBuffer(gl.ARRAY_BUFFER,g.n);gl.vertexAttribPointer(1,4,gl.BYTE,false,0,0);gl.bindBuffer(gl.ARRAY_BUFFER,g.b);gl.vertexAttribPointer(2,4,gl.UNSIGNED_BYTE,false,0,0);gl.bindBuffer(gl.ARRAY_BUFFER,g.w);gl.vertexAttribPointer(3,4,gl.UNSIGNED_BYTE,false,0,0);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,g.i);
   gl.uniform1f(U.part,k==='prop'?25:PT[k]);if(k==='prop')gl.uniform4fv(U.bn,propM(A));gl.uniform1f(U.ol,0);gl.cullFace(gl.BACK);gl.drawElements(gl.TRIANGLES,g.c,gl.UNSIGNED_SHORT,0);gl.uniform1f(U.ol,ol);gl.cullFace(gl.FRONT);gl.drawElements(gl.TRIANGLES,g.c,gl.UNSIGNED_SHORT,0)})})}
/* 저장용: 그리는 데 쓴 값과 천 그림(텍스처)을 굽는 길 */
S.raw={gl:gl,U:U,pr:pr,PT:PT,mesh:function(k){return k==='prop'?PG():G[k]},rig:rigOf,prop:propM,who:function(){return WHO[S.who]},ff:ff,hex:hex,fitOf:function(it){return it[2]===.62?0:it[1]==='outer'?S.fit*1.1:it[1]==='top'&&S.top!=='blouse'&&S.top!=='sport'?S.fit*1.05:S.fit*(S.top==='blouse'&&it[1]==='top'?.8:S.top==='sport'&&it[1]==='top'?.15:1)}};
window.redraw=draw;addEventListener('resize',draw);S.load=load;GP=mkProp();GS=mkProp(1);load(S.who);
})();
