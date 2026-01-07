import pandas as pd 
import numpy as np
import pickle
from sklearn.preprocessing import StandardScaler,MinMaxScaler,MaxAbsScaler
import matplotlib.pyplot as plt
from umap import UMAP
import matplotlib.patches as mpatches
from adjustText import adjust_text

gene_feat=pd.read_csv('data_library/Selected_Genes.txt')
all_df=pd.read_csv('expr_data/batch_corrected_train_query.txt',sep='\t')
all_df=all_df[all_df.index.isin(gene_feat.Gene.values)]
all_df.index.name=None
all_df=all_df.transpose()
all_df.reset_index(inplace=True)
all_df.rename({'index':'File'},axis=1,inplace=True)

train_df=all_df[:33]
train_df['Type']= train_df['File'].apply(lambda x: 0 if 'Control' in x else 1)
train_df.Type=train_df.Type.astype(np.int8)
gene_list=['File','Type']+list(gene_feat.Gene.values)
train_df=train_df[gene_list]
train_df=train_df.sort_values(['Type'])

test_df=all_df[33:]
gene_list=['File']+list(gene_feat.Gene.values)
test_df=test_df[gene_list]

train_np=train_df.values
X_train=train_np[:,2:]
Y_train=train_np[:,1].astype(np.int8)

test_np=test_df.values
X_test=test_np[:,1:]

stdscaler=pickle.load(open('model/Infertility_StandardScaler.sav', 'rb'))
X_train=stdscaler.transform(X_train)
X_test=stdscaler.transform(X_test)

umap1 = pickle.load(open('model/Infertility_UMAP.sav', 'rb'))

X_train_umap=umap1.transform(X_train)

X_test_umap=umap1.transform(X_test)

X_all_umap=np.concatenate([X_train_umap,X_test_umap])

df=pd.DataFrame(columns=['Samples','UMAP_X','UMAP_Y'])
df['Samples']=test_df.File.values.tolist()
df['UMAP_X']=X_test_umap[:,0]
df['UMAP_Y']=X_test_umap[:,1]


label_val=['green']*19+['red']*14+['blue']*test_df.shape[0]
classes=['Normal','Infertile','Query']
fig, ax = plt.subplots(1, figsize=(12, 12))
plt.scatter(*X_all_umap.T, s=50,c=np.array(label_val), alpha=1.0)

class_colours = ['g','r','b']
recs = []


for i in range(0,len(class_colours)):
    recs.append(mpatches.Rectangle((0,0),1,1,fc=class_colours[i]))
plt.legend(recs,classes,loc=1,fontsize=20)
plt.title('UMAP Plotting on Query Data',fontsize=24)
annotations=df.apply(lambda p: plt.text(p['UMAP_X'],p['UMAP_Y'],p['Samples']),axis=1).to_list()
adjust_text(annotations, arrowprops={'arrowstyle':'->', 'color':'blue'})

plt.savefig('output/umap_plot.png')  # Save as PNG file
