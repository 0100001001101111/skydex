import numpy as np
def trap(h,d,t14,t23): return d*np.clip((t14/2-abs(h))/((t14-t23)/2),0,1)
