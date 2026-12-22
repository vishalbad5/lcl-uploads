// tiny z-buffer rasteriser: verts in screen space (x,y,depth), normals (world), attributes u,v
#include <math.h>
#include <string.h>
void raster(int nv,const float*p,const float*nrm,const float*uv,const float*wp,int nt,const int*tr,int W,int H,float*zb,float*G){
 for(int k=0;k<nt;k++){const int*t=tr+3*k;const float*a=p+3*t[0],*b=p+3*t[1],*c=p+3*t[2];
  if(a[2]<.02f||b[2]<.02f||c[2]<.02f)continue;
  float x0=fminf(a[0],fminf(b[0],c[0])),x1=fmaxf(a[0],fmaxf(b[0],c[0])),y0=fminf(a[1],fminf(b[1],c[1])),y1=fmaxf(a[1],fmaxf(b[1],c[1]));
  if(x1<0||y1<0||x0>=W||y0>=H)continue; int X0=x0<0?0:(int)x0,X1=x1>=W?W-1:(int)x1+1,Y0=y0<0?0:(int)y0,Y1=y1>=H?H-1:(int)y1+1; if(X1>=W)X1=W-1; if(Y1>=H)Y1=H-1;
  float d=(b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1]); if(fabsf(d)<1e-6f)continue; float id=1/d;
  for(int y=Y0;y<=Y1;y++)for(int x=X0;x<=X1;x++){float px=x+.5f,py=y+.5f;
   float w1=((px-a[0])*(c[1]-a[1])-(c[0]-a[0])*(py-a[1]))*id,w2=((b[0]-a[0])*(py-a[1])-(px-a[0])*(b[1]-a[1]))*id,w0=1-w1-w2;
   if(w0<-1e-4f||w1<-1e-4f||w2<-1e-4f)continue; float iz=w0/a[2]+w1/b[2]+w2/c[2],z=1/iz; long i=(long)y*W+x; if(z>=zb[i])continue; zb[i]=z;
   float k0=w0/a[2]*z,k1=w1/b[2]*z,k2=w2/c[2]*z; float*g=G+8*i;
   for(int j=0;j<3;j++){g[j]=k0*nrm[3*t[0]+j]+k1*nrm[3*t[1]+j]+k2*nrm[3*t[2]+j]; g[5+j]=k0*wp[3*t[0]+j]+k1*wp[3*t[1]+j]+k2*wp[3*t[2]+j];}
   g[3]=k0*uv[2*t[0]]+k1*uv[2*t[1]]+k2*uv[2*t[2]]; g[4]=k0*uv[2*t[0]+1]+k1*uv[2*t[1]+1]+k2*uv[2*t[2]+1];}}}
