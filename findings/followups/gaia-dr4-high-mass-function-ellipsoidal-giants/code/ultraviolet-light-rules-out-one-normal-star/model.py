"""Light curve of a giant filling (part of) its Roche lobe plus a round companion that may shine. Both eclipses are included.
Giant: tidal (Roche) shape, spinning with the orbit, gravity darkening and limb darkening. Companion: sphere. Circular orbit.
The inner loops are a small C routine, compiled on first use (gcc)."""
import numpy as np,ctypes,subprocess,os,hashlib,tempfile
C=r'''
#include <math.h>
#define NB 44
#define NA 64
#define NT 48
#define NR 10
#define ND 20
double curve(int n,const double*ph,double q,double inc,double fill,double r2,const double*sb,const double*u1,const double*u2,const double*yy,double*out,double*lt){
 static double P[NB*NA][3],N[NB*NA][3],W[3][NB*NA];double a=.01,b=.99,xl,x0,O,s3=0,gs=0,as=0;static double g0[NB*NA],dA[NB*NA];
 for(int k=0;k<50;k++){double x=(a+b)/2,f=-1/(x*x)+q*(1/((1-x)*(1-x))-1)+(1+q)*x;if(f<0)a=x;else b=x;}
 xl=(a+b)/2;x0=fill*xl;O=1/x0+q*(1/(1-x0)-x0)+.5*(1+q)*x0*x0;
 for(int i=0;i<NB;i++)for(int j=0;j<NA;j++){int k=i*NA+j;double m=(i+.5)/NB*2-1,s=sqrt(1-m*m),p=(j+.5)/NA*2*M_PI,d[3]={m,s*cos(p),s*sin(p)},lo=.02,hi=x0*1.0001,r;
  for(int t=0;t<24;t++){r=(lo+hi)/2;double x=d[0]*r,y=d[1]*r,z=d[2]*r,V=1/r+q*(1/sqrt((x-1)*(x-1)+y*y+z*z)-x)+.5*(1+q)*(x*x+y*y);if(V>O)lo=r;else hi=r;}
  double x=d[0]*r,y=d[1]*r,z=d[2]*r,d3=pow((x-1)*(x-1)+y*y+z*z,1.5),r3=r*r*r,g[3]={x/r3+q*((x-1)/d3+1)-(1+q)*x,y/r3+q*y/d3-(1+q)*y,z/r3+q*z/d3},G=sqrt(g[0]*g[0]+g[1]*g[1]+g[2]*g[2]),cb=0;
  P[k][0]=x;P[k][1]=y;P[k][2]=z;for(int c=0;c<3;c++){N[k][c]=g[c]/G;cb+=N[k][c]*d[c];}
  g0[k]=G;dA[k]=r*r/cb;s3+=r3;gs+=G*dA[k];as+=dA[k];}
 int M=NB*NA;double rv=cbrt(s3/M),gm=gs/as;for(int j=0;j<3;j++)for(int k=0;k<M;k++)W[j][k]=dA[k]*pow(g0[k]/gm,yy[j])*4*M_PI/M;
 double si=sin(inc),ci=cos(inc);
 for(int h=0;h<n;h++){double f=2*M_PI*ph[h]+M_PI,o[3]={si*cos(f),-si*sin(f),ci},e1[3]={sin(f),cos(f),0},e2[3]={o[1]*e1[2]-o[2]*e1[1],o[2]*e1[0]-o[0]*e1[2],o[0]*e1[1]-o[1]*e1[0]},cx=e1[0],cy=e2[0],cz=o[0],F[3]={0,0,0},R[NT];
  int near=hypot(cx,cy)<rv*1.6+r2;for(int t=0;t<NT;t++)R[t]=1e-3;
  for(int k=0;k<M;k++){double mu=N[k][0]*o[0]+N[k][1]*o[1]+N[k][2]*o[2],v=1;if(near){double X=P[k][0]*e1[0]+P[k][1]*e1[1]+P[k][2]*e1[2],Y=P[k][0]*e2[0]+P[k][1]*e2[1]+P[k][2]*e2[2];
    if(cz>0){double u=(hypot(X-cx,Y-cy)-r2)/.004;v=u>40?1:u<-40?0:1/(1+exp(-u));}
    else{double r=hypot(X,Y);int t=(int)((atan2(Y,X)+M_PI)/2/M_PI*NT)%NT;if(r>R[t])R[t]=r;}}
   if(mu>0)for(int j=0;j<3;j++)F[j]+=W[j][k]*v*mu*(1-u1[j]*(1-mu));}
  double L[3]={0,0,0},L0[3]={0,0,0};
  for(int i=0;i<NR;i++)for(int d=0;d<ND;d++){double r=sqrt((i+.5)/NR),t=(d+.3)/ND*2*M_PI,m=sqrt(1-r*r),fr=1;
   if(near&&cz<=0){double x=cx+r2*r*cos(t),y=cy+r2*r*sin(t),p=(atan2(y,x)+M_PI)/2/M_PI*NT-.5;int a0=(int)floor(p);double w=p-a0,lim=R[(a0+NT)%NT]*(1-w)+R[(a0+1)%NT]*w,u=(lim-hypot(x,y))/.004;fr=u>40?0:u<-40?1:1-1/(1+exp(-u));}
   for(int j=0;j<3;j++){double l=sb[j]*M_PI*r2*r2*(1-u2[j]*(1-m))/(NR*ND);L[j]+=l*fr;L0[j]+=l;}}
  for(int j=0;j<3;j++){out[j*n+h]=F[j]+L[j];double s=L0[j]/(F[j]+L0[j]);if(!h||s<lt[j])lt[j]=s;}}
 return rv;}
'''
_so=os.path.join(tempfile.gettempdir(),'roche_'+hashlib.md5(C.encode()).hexdigest()[:10]+'.so')
if not os.path.exists(_so):
    with tempfile.TemporaryDirectory() as d:
        open(d+'/a.c','w').write(C);subprocess.run(['gcc','-O3','-ffast-math','-march=native','-shared','-fPIC','-o',d+'/a.so',d+'/a.c','-lm'],check=True);b=open(d+'/a.so','rb').read();open(_so+str(os.getpid()),'wb').write(b);os.replace(_so+str(os.getpid()),_so)
_l=ctypes.CDLL(_so);_d=ctypes.c_double;_p=np.ctypeslib.ndpointer(np.float64,flags='C');_l.curve.restype=_d;_l.curve.argtypes=[ctypes.c_int,_p]+[_d]*4+[_p]*6
A=lambda *x:np.array(x,float)
def curve(ph,q,inc,fill,r2,sb,u1=(.8,.65,.55),u2=(.6,.5,.4),y=(.55,.42,.35)):
    """ph: phase, 0 = giant in front. sb: companion/giant surface brightness (BP,G,RP). Returns bands x phases, light share of the companion, mean radius of the giant"""
    ph=np.ascontiguousarray(ph,float);o=np.empty((3,len(ph)));l=np.empty(3);rv=_l.curve(len(ph),ph,q,inc,fill,r2,A(*sb),A(*u1),A(*u2),A(*y),o,l);return o,l,rv
if __name__=='__main__':
    import time,model_np;ph=np.linspace(0,.5,46);t=time.time()
    for _ in range(20):F,l,rv=curve(ph,1.,np.radians(85),.8,.1,(1,2,1))
    print('ms',(time.time()-t)*50);G,m,rw=model_np.curve(ph,1.,np.radians(85),.8,.1,(1,2,1));print('largest difference to the plain python version (mag)',np.abs(-2.5*np.log10(F/F.mean(1)[:,None]/(G/G.mean(1)[:,None]))).max().round(4),l,m)
