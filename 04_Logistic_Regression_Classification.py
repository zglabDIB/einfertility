import pandas as pd 
import numpy as np
import pickle
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler,MinMaxScaler,MaxAbsScaler
from sklearn.linear_model import LogisticRegression
import shap

gene_feat=pd.read_csv('data_library/Selected_Genes.txt')
test_df=pd.read_csv('expr_data/batch_corrected_query.txt',sep='\t')
test_df=test_df[test_df.index.isin(gene_feat.Gene.values)]
test_df.index.name=None
test_df=test_df.transpose()
test_df.reset_index(inplace=True)
test_df.rename({'index':'File'},axis=1,inplace=True)

gene_list=list(gene_feat.Gene.values)
col_list=['File']+gene_list
test_df=test_df[col_list]

test_np=test_df.values
X_test=test_np[:,1:]

stdscaler=pickle.load(open('model/Infertility_StandardScaler.sav', 'rb'))
X_test=stdscaler.transform(X_test)
model=pickle.load(open('model/Infertility_LR.sav', 'rb'))

PRED=model.predict(X_test)
Final_Predict=model.predict_proba(X_test)

test_df['Predict']=model.predict(X_test)
test_df['Predict_Proba']=model.predict_proba(X_test)[:,1]
test_df=test_df[['File','Predict','Predict_Proba']]
test_df.to_csv('output/Logistic_Regression_Prediction.txt',index=False,sep='\t')

explainer = pickle.load(open('model/SHAP_Explainer.sav', 'rb'))
shap_values = explainer(X_test)  

arr = shap_values.values  # e.g., shape = (2, n_genes)

df_shap = pd.DataFrame(
    data=arr.T,                     # transpose: now shape = (n_genes, 2)
    index=gene_list,            # row labels = gene names
    columns=[f"sample_{i}" for i in test_df.File.values]  # or some meaningful sample IDs
)
df_shap.reset_index(inplace=True)
df_shap.rename({'index':'Gene'},axis=1,inplace=True)
df_shap.to_csv('output/SHAP_Values.txt',index=False,sep='\t')


for ind in test_df.index.values:
    sample_name=test_df.loc[ind,'File']


    # --- Create a figure with white background ---
    fig = plt.figure(facecolor="white")
    ax = fig.add_subplot(111, facecolor="white")

    # --- Draw the SHAP waterfall plot ---
    shap.waterfall_plot(
        shap.Explanation(
            values = shap_values[ind],
            base_values = explainer.expected_value,
            feature_names = gene_list
        ),
        max_display=20,
        show=False    # <<< required so we keep control of the figure
    )

    # --- Add title ---
    title='Important Genetic Features of:'+sample_name
    ax.set_title(title, fontsize=16, color="black")

    # --- Ensure full white background everywhere ---
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")

    # --- Save plot ---
    fig.savefig(f"output/{sample_name}.png", dpi=300, bbox_inches="tight", facecolor="white")

