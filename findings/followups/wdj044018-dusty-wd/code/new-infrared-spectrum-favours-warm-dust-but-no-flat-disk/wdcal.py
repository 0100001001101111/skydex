"""AllWISE brightness of the comparison white dwarfs"""
import pandas as pd
from tap import tap
g=pd.read_csv('wdg.csv',dtype={'source_id':str}); ids=','.join(g.source_id)
tap(f"SELECT x.source_id, x.angular_distance, w.w1mpro, w.w1mpro_error, w.w2mpro, w.w2mpro_error, w.cc_flags, w.ext_flag FROM gaiadr3.allwise_best_neighbour AS x JOIN gaiadr1.allwise_original_valid AS w ON w.designation=x.original_ext_source_id WHERE x.source_id IN ({ids})",'wdw.csv',60)
