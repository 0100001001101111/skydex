"""Is there a second eclipse at any phase? Same measurement at 180 phases, seasons 2023 to 2026."""
from lc import *
L=pd.read_pickle('lc.pkl'); L=L[(L.s>60)&(L.s!=96)]
def job(p): A=events(L,p,half=.35,inn=.08); e=[np.median(A[(A[:,3]==n)&(abs(A[:,0])<.03),1]) for n in np.unique(A[:,3])]; return p,-100*np.median(e),100*1.2533*1.4826*np.median(abs(np.array(e)-np.median(e)))/np.sqrt(len(e)),len(e)
if __name__=='__main__':
    ph=np.arange(0,1,1/180.)
    with PE(8) as ex: R=np.array(list(ex.map(job,ph,chunksize=6)))
    print('main: %.2f+-%.2f'%tuple(R[0,1:3])); q=R[4:-3]; print('elsewhere: scatter of depth %.3f percent, deepest five:'%(1.4826*np.median(abs(q[:,1]-np.median(q[:,1])))),[(round(a,3),round(b,2),round(c,2)) for a,b,c,_ in q[np.argsort(-q[:,1])[:5]]]); pd.DataFrame(R,columns=['phase','depth','err','n']).round(4).to_csv('phases.csv',index=False)
