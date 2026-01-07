import pandas as pd
import numpy as np
import os

dir_name='input_data/'
count=0
for i in os.listdir(dir_name):
    df=pd.read_csv(dir_name+i,sep='\t')
    old_col_1=df.columns.values[2]
    old_col_2=df.columns.values[-1]
    new_col_1='AVG_Signal-'+i.split('.')[0]
    new_col_2='Detection-'+i.split('.')[0]
    df=df[df.columns.values[[0,2,-1]]]
    
    df.rename({old_col_1:new_col_1,old_col_2:new_col_2},axis=1,inplace=True)
    if count==0:
        final_df=df
    else:
        final_df=pd.merge(final_df,df)
    count=count+1

final_df.to_csv('expr_data/illumina_unnormalized.txt',index=False,sep='\t')