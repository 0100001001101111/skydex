"""Adds a routine to the entry's three-body program that gives the path of the third body; writes path.c."""
s=open('ent/three_body_model.c').read(); s=s[:s.index('// out:')]
open('path.c','w').write(s+r'''// path of the third body relative to the pair's centre of mass (AU; x sky, z line of sight) at n sorted times before t0
int path(double t0,int n,const double*tt,double m12,double q3,double P1,double h1,double k1,double L1,double P2,double h2,double k2,double L2,double dt0,double*ox,double*oz){
 double m[3]={m12/2,m12/2,q3*m12},ra[2],va[2],rb[2],vb[2];kep(G*m12,P1,h1,k1,L1,ra,va);kep(G*(m12+m[2]),P2,h2,k2,L2,rb,vb);
 const double w1=1/(2-cbrt(2.)),w0=1-2*w1;double C[4]={w1/2,(w0+w1)/2,(w0+w1)/2,w1/2},D[3]={w1,w0,w1};double r[3][2],v[3][2],a[3][2],f=m[2]/(m12+m[2]);
 for(int k=0;k<2;k++){r[2][k]=(1-f)*rb[k];v[2][k]=(1-f)*vb[k];r[0][k]=-f*rb[k]-ra[k]/2;r[1][k]=-f*rb[k]+ra[k]/2;v[0][k]=-f*vb[k]-va[k]/2;v[1][k]=-f*vb[k]+va[k]/2;}
 double t=t0,h=-dt0;int j=n-1;
 while(j>=0){while(j>=0&&tt[j]>=t+h){double d=tt[j]-t;double q[2];for(int k=0;k<2;k++){double p0=r[2][k]-(r[0][k]+r[1][k])/2,s0=v[2][k]-(v[0][k]+v[1][k])/2;q[k]=p0+s0*d;}ox[j]=q[0];oz[j]=q[1];j--;}
  for(int q=0;q<4;q++){for(int i=0;i<3;i++)for(int k=0;k<2;k++)r[i][k]+=C[q]*h*v[i][k];if(q<3){acc(m,r,a);for(int i=0;i<3;i++)for(int k=0;k<2;k++)v[i][k]+=D[q]*h*a[i][k];}}t+=h;}
 return 0;}
''')
