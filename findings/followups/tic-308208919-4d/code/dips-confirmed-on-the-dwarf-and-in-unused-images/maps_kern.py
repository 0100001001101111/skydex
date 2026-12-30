import numpy as np
def kern(fx,fy):
    yy,xx=np.mgrid[-2:3,-2:3]; p=np.exp(-((xx-fx)**2+(yy-fy)**2)/2/.75**2)/(2*np.pi*.75**2)
    G=np.stack([p.ravel(),np.ones(25)],1); return np.linalg.pinv(G)[0].reshape(5,5)
