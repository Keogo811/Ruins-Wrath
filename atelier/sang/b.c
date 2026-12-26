// Cuit les images du sang : des filets de liquide qui s'étirent, se pincent et se brisent en gouttes (metaballs éclairées).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define N 1024
#define O 256
static float F[N*N],M[N*N];static unsigned s=7;
static float u(){s=s*1664525u+1013904223u;return (s>>8)/16777216.f;}static float al(float a,float b){return a+(b-a)*u();}
static float hs(int x,int y,int k){unsigned h=x*374761393u+y*668265263u+k*2147483647u;h=(h^(h>>13))*1274126177u;return ((h^(h>>16))&0xffffff)/16777216.f;}
static float ns(float x,float y,int k){int i=floorf(x),j=floorf(y);float a=x-i,b=y-j;a=a*a*(3-2*a);b=b*b*(3-2*b);return (hs(i,j,k)*(1-a)+hs(i+1,j,k)*a)*(1-b)+(hs(i,j+1,k)*(1-a)+hs(i+1,j+1,k)*a)*b;}
static void st(float x,float y,float r){if(r<.35)return;float w=1;if(r<.9){w=r/.9;r=.9;}float R=r*2;int x0=fmaxf(0,x-R),x1=fminf(N-1,x+R+1),y0=fmaxf(0,y-R),y1=fminf(N-1,y+R+1);for(int j=y0;j<=y1;j++)for(int i=x0;i<=x1;i++){float d=((i-x)*(i-x)+(j-y)*(j-y))/(R*R);if(d<1){d=1-d;F[j*N+i]=fmaxf(F[j*N+i],0)+0;float f=d*d*w*1.0f;/* union douce */float g=F[j*N+i];F[j*N+i]=g>f?g+.25f*f:f+.25f*g;}}}
// éclairage et réduction vers O×O, écrit RGBA
static void sortie(unsigned char*A,int W,int cx,int cy,float ep,float br,float fade){const float T=.38f;static float H[N*N];for(int i=0;i<N*N;i++){float f=F[i];H[i]=f>T?sqrtf(fminf(f-T,.62f)/.62f):0;}
 int k=N/O;for(int Y=0;Y<O;Y++)for(int X=0;X<O;X++){float r=0,g=0,b=0,a=0;for(int j=0;j<k;j++)for(int i=0;i<k;i++){int x=X*k+i,y=Y*k+j,p=y*N+x;float h=H[p];float al_=0,cr=0,cg=0,cb=0;if(h>0){int xm=x>1?p-2:p,xp=x<N-2?p+2:p,ym=y>1?p-2*N:p,yp=y<N-2?p+2*N:p;float nx=(H[xm]-H[xp])*ep,ny=(H[ym]-H[yp])*ep,nz=1,l=1/sqrtf(nx*nx+ny*ny+1);nx*=l;ny*=l;nz*=l;float d=nx*-.45f+ny*-.72f+nz*.53f;d=d<0?0:d;float hx=-.25f,hy=-.42f,hz=.87f,sp=nx*hx+ny*hy+nz*hz;sp=sp>0?powf(sp,60):0;float fr=1-nz;float m=.26f+.60f*d;cr=.44f*m+.04f*fr+sp*.50f;cg=.012f*m+sp*.30f;cb=.018f*m+sp*.29f;al_=1;}
   else if(M[p]>0){al_=M[p];cr=.20f;cg=.006f;cb=.010f;}r+=cr*al_;g+=cg*al_;b+=cb*al_;a+=al_;}
  unsigned char*q=A+4*((cy*O+Y)*W+cx*O+X);float kk=k*k;if(a>0){r/=a;g/=a;b/=a;}a=a/kk*fade;
  float e=fminf(fminf(X,O-1-X),fminf(Y,O-1-Y))/10.f;if(e<1)a*=e;q[0]=255*powf(fminf(r*br,1),1/2.2f);q[1]=255*powf(fminf(g*br,1),1/2.2f);q[2]=255*powf(fminf(b*br,1),1/2.2f);q[3]=255*fminf(a,1);}}
typedef struct{float th,v,r,cu,ph,k,w,off,tb,len;}Fil;
int main(){
 // ---- gerbes : 12 images x 4 variantes. Origine à 12 % du bord gauche, au milieu
 {const int NF=12,NV=4,W=O*NF;unsigned char*A=calloc(W*O*NV,4);
  for(int v=0;v<NV;v++){s=101+v*77;int nf=v==2?64:v==3?90:104;Fil L[128];float ouv=v==2?.34f:v==3?1.25f:.86f;
   for(int i=0;i<nf;i++){Fil*f=L+i;float a=(i+al(-.45,.45))/(nf-1)-.5f;/* des paquets, pas un éventail régulier */a+=.16f*sinf(i*.9f+v*2)*.35f;f->th=a*ouv*(v==3?1.6f:1)+(v==1?.12f:0);float c=1-fabsf(a)*1.1f;f->v=(.30f+.85f*u()*u()+.25f*c)*(v==3?.62f:1);if(u()<.12)f->v*=1.25f;f->r=(.55f+1.5f*u()*u())*(u()<.07?1.7f:1);f->cu=al(-.5,.5);f->ph=al(0,6.28);f->k=al(9,26);f->w=al(.6,1.4);f->off=al(-1,1);f->tb=al(.10,.55);f->len=al(.25,.8);}
   int ng=v==2?1300:2100;static float G[2200][5];for(int i=0;i<ng;i++){float a=(u()+u()+u())/1.5f-1;G[i][0]=a*ouv*(v==3?1.2f:.78f);G[i][1]=al(.15,1.5)*(.6f+.4f*u())*(v==3?.62f:1);G[i][2]=.42f+1.15f*u()*u()+(u()<.03?.9f:0);G[i][3]=al(0,.18);G[i][4]=al(-1,1);}
   for(int n=0;n<NF;n++){memset(F,0,sizeof F);memset(M,0,sizeof M);float t=(n+.6f)/NF;/* freinage de l'air */float av=(1-expf(-2.6f*t))/2.6f*1.9f,ox=.12f*N,oy=.5f*N;
    for(int i=0;i<nf;i++){Fil*f=L+i;int P=150;float ouvre=t<f->tb?0:(t-f->tb)/.35f;for(int p=0;p<P;p++){float q=p/(P-1.f),sp=f->v*((1-f->len)+f->len*q);/* la queue du filet quitte la plaie avec un retard */float d=sp*av-(1-q)*.03f;if(d<0)continue;d-=fmaxf(0,t-.35f)*.10f*(1-q);
       float th=f->th+f->cu*.16f*(q-.5f)*av*2+.035f*sinf(q*7+f->ph)*t*f->w;float x=ox+cosf(th)*d*N*1.02f,y=oy+sinf(th)*d*N*1.02f+.16f*t*t*N;
       float et=1/sqrtf(1+5.5f*t*f->len*f->v*1.6f);float pr=1+ (.25f+1.7f*fminf(1,t*1.7f))*sinf(q*f->k+f->ph+2*sinf(q*3+f->off*5))*.62f;if(ouvre>0)pr-=ouvre*1.1f*(.5f+.5f*sinf(q*f->k*.5f+f->ph*2));float r=f->r*et*pr*1.f*(1.25f-.45f*t)*(.55f+.6f*q);if(t<.16f)r*=1.7f;st(x,y,r*1.55f);}}
    // la nappe : une membrane trouée entre les filets, seulement au tout début
    if(t<.20f){float R=av*(v==3?.40f:.60f)*N;int x1=fminf(N-1,ox+R+4);for(int y=0;y<N;y++)for(int x=ox-20>0?ox-20:0;x<x1;x++){float dx=x-ox,dy=y-oy,d=sqrtf(dx*dx+dy*dy);if(d>R)continue;float a=atan2f(dy,dx);if(fabsf(a)>ouv*(v==3?.75f:.44f))continue;float q=d/R,nz=.62f*ns(a*9+v*9,q*3.2f+t*2,v)+.38f*ns(a*26,q*6,v+9);float f=.62f+.25f*(1-q)-t*1.9f-.65f*nz+.12f;f-=.3f*fmaxf(0,q-.75f)*4*ns(a*22,0,v+3);if(f>0){float g=.38f+fminf(.25f,f*.9f);int p=y*N+x;if(F[p]<g)F[p]=g;}}}
    for(int i=0;i<ng;i++){if(t<G[i][3])continue;float tt=t-G[i][3]*.5f,dv=(1-expf(-2.6f*tt))/2.6f*1.9f,d=G[i][1]*dv;float x=ox+cosf(G[i][0])*d*N,y=oy+sinf(G[i][0])*d*N+.18f*t*t*N;float r=G[i][2]*(1-.35f*t);float cq=cosf(G[i][0]),sq=sinf(G[i][0]);int kt=2+6*(1-t);for(int p=0;p<kt;p++)st(x-cq*p*1.4f,y-sq*p*1.4f,r*1.3f*(1-.5f*p/kt));}
    // fine bruine
    float br=fmaxf(0,.22f*(1-t*1.2f))*fminf(1,t*6);if(br>0)for(int y=0;y<N;y++)for(int x=0;x<N;x++){float dx=(x-ox)/N,dy=(y-oy)/N-.16f*t*t,d=sqrtf(dx*dx+dy*dy)/(av*.85f+.02f),a=atan2f(dy,dx)/(ouv*(v==3?.95f:.60f));float q=(1-d)*(1-a*a);if(d<1&&fabsf(a)<1&&q>0)M[y*N+x]=br*q*2*(.35f+.9f*ns(x*.03f,y*.03f+n,v+20));}
    sortie(A,W,n,v,7,1.0f,t>.70f?1-(t-.70f)/.34f:1);}}
  FILE*f=fopen("gerbe.raw","wb");fwrite(A,4,W*O*NV,f);fclose(f);}
 // ---- taches : 8 variantes (4 projetées vers la droite, 2 chutes, 2 flaques)
 {const int NV=8,W=O*4;unsigned char*A=calloc(W*O*2,4);for(int v=0;v<NV;v++){s=900+v*31;memset(F,0,sizeof F);memset(M,0,sizeof M);
   if(v<4){float ox=.16f*N,oy=.5f*N;int n=v==0?26:v==1?40:18;for(int i=0;i<n;i++){float a=al(-.42,.42),d=(.04f+.80f*powf(u(),.8f))*N,r=al(3,13)*(1.15f-d/N*.8f),l=r*al(1.2,5)*(d/N+.35f);float x=ox+cosf(a)*d,y=oy+sinf(a)*d;for(int p=0;p<40;p++){float q=p/39.f;st(x+cosf(a)*l*q*2.2f,y+sinf(a)*l*q*2.2f,r*(1-q)*(1-q)+.9f*(1-q));}}
     for(int i=0;i<460;i++){float a=al(-.6,.6)*(.5f+.5f*u()),d=powf(u(),.7f)*.84f*N,r=al(.7,3.0);float x=ox+cosf(a)*d,y=oy+sinf(a)*d;for(int p=0;p<5;p++)st(x+cosf(a)*r*p*.7f,y+sinf(a)*r*p*.7f,r*(1-p*.16f));}
     if(v==3||v==0)for(int i=0;i<30;i++){float a=al(0,6.28),d=al(0,34);st(ox+30+cosf(a)*d*1.7f,oy+sinf(a)*d,al(10,24));}}
   else if(v<6){for(int i=0;i<34;i++){float d=powf(u(),.6f)*.40f*N,a=al(0,6.28),r=al(3,15)*(1.2f-d/N*1.8f),x=N/2+cosf(a)*d,y=N/2+sinf(a)*d;st(x,y,r);int c=6+u()*7;for(int k=0;k<c;k++){float b=al(0,6.28);st(x+cosf(b)*r*1.25f,y+sinf(b)*r*1.25f,r*al(.15,.34));if(u()<.4)st(x+cosf(b)*r*2.2f,y+sinf(b)*r*2.2f,al(.8,1.8));}}for(int i=0;i<260;i++){float d=powf(u(),.6f)*.44f*N,a=al(0,6.28);st(N/2+cosf(a)*d,N/2+sinf(a)*d,al(.7,2.6));}}
   else{for(int y=0;y<N;y++)for(int x=0;x<N;x++){float dx=(x-N/2.f)/N,dy=(y-N/2.f)/N,a=atan2f(dy,dx),d=sqrtf(dx*dx+dy*dy);float R=.27f+.16f*(ns(cosf(a)*1.7f+9,sinf(a)*1.7f+9,v)-.5f)+0.05f*(ns(cosf(a)*4+9,sinf(a)*5+9,v+5)-.5f)+.0f;float f=(R-d)*13;if(f>0)F[y*N+x]=.38f+fminf(.62f,f*.62f);}for(int i=0;i<160;i++){float a=al(0,6.28),d=al(.26,.46)*N;st(N/2+cosf(a)*d,N/2+sinf(a)*d,al(.8,4.2)*(u()<.1?1.8f:1));}}
   sortie(A,W,v%4,v/4,v<6?5:4,.60f,.96f);}
  FILE*f=fopen("tache.raw","wb");fwrite(A,4,W*O*2,f);fclose(f);}
}
