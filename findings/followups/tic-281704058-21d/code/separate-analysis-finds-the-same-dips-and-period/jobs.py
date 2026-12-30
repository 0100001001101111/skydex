import pandas as pd
c=pd.read_csv('comp_all.csv',dtype={'ID':str}).set_index('ID').loc[['281705264','281710389','281639468','281657695','281729039']]
c=c.reset_index(); c.insert(0,'n',['A','B','C','D','E']); c.to_csv('stars.csv',index=False)
for r in c.itertuples():
    for s in(1,2,28,29,68,69,95,96,103,104,105): print(r.n,r.ra,r.dec,s)
