from cold import *
mh=float(next(csv.DictReader(open('g4.csv'))).get('mh') or -.1);print('mh',mh)
base2=base+[lambda q:q['mh']];k=al&np.isfinite(A['mh']);S['mh']=np.array([mh]);B,r,p,s=go('all',k,base2)
n=np.abs(r)<.2;near=(np.abs(B['c']-c0)<.05)&(np.abs(B['M']+.17)<.7)&(np.abs(B['mh']-mh)<.35)
i=np.where(n&near)[0];rng=np.random.default_rng(2);rng.shuffle(i);i=i[:32]
b=np.where(r<-.8)[0];b=b[np.argsort(r[b])][:10]
open('twins.txt','w').write('\n'.join(B['id'][i]));open('bright.txt','w').write('\n'.join(B['id'][b]))
print(len(i),'bright',[(B['id'][j],round(r[j],2),B['F'][j].round(1),B['c'][j].round(2)) for j in b])
import json;json.dump({B['id'][j]:[B['c'][j],B['M'][j],B['mh'][j],r[j]] for j in list(i)+list(b)},open('lab.json','w'))
