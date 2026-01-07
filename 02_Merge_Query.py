import pandas as pd
import numpy as np
from functools import reduce

full_df=pd.read_csv('data_library/Expression_train_ONLY.txt',sep='\t')
train_pheno=pd.read_csv('data_library/train_pheno.txt',sep='\t')
query_df=pd.read_csv('expr_data/query_expression.txt',sep='\t')

final_df=reduce(lambda x,y: pd.merge(x,y, on='GENE', how='inner'), [full_df, query_df])
final_df.to_csv('expr_data/merged_expression_train_query.txt',sep='\t',index=False)

batch_pheno=pd.DataFrame(np.array(final_df.columns[1:]),columns=['File'])
batch_pheno['Type']=''
batch_pheno['Batch']=''
batch_pheno.loc[batch_pheno.File.str.contains('Control'),'Type']='Control'
batch_pheno.loc[batch_pheno.File.str.contains('Test'),'Type']='Test'
batch_pheno.loc[batch_pheno.File.isin(train_pheno.File.values),'Batch']='Train'
batch_pheno.loc[batch_pheno.index>32,'Batch']='Query'
batch_pheno.loc[batch_pheno.index>32,'Type']='NA'

test_pheno=batch_pheno[33:]
batch_pheno.to_csv('expr_data/batch_pheno_train_query.txt',sep='\t',index=False)
test_pheno.to_csv('expr_data/query_pheno.txt',sep='\t',index=False)



