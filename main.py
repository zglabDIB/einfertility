#!/usr/bin/env python
# coding: utf-8

# In[1]:


import os


# In[2]:


select_type=int(input('Select platform type of Input:: \n 1=>"Affymetrix"\n 2=>Illumina\n'))


# In[5]:


if ((select_type==1)|(select_type==2)):

    if (select_type==1):
        print('\n--------------------------Generating Affymetrix Expression Values-----------------------------------\n')
        select_affy=input('Select Affymetrix platform type of Input:: \n A=>"Affymetrix Human Genome U133 Plus 2.0 Array"\n B=>Affymetrix Human Gene 2.1 ST Array\n')
        if (select_affy=='A'):
            print('\n--------------------------Affymetrix Human Genome U133 Plus 2.0 Array---------------------------\n')
            os.system('Rscript 00_A_Affy_U133_Extract_Expression.r')
        elif (select_affy=='B'):
            print('\n--------------------------Affymetrix Human Gene 2.1 ST Array-------------------------------------\n')
            os.system('Rscript 00_B_Affy_HuGene_St_Extract_Expression.r')
    elif (select_type==2):
        print('\n--------------------------Generating Illumina Expression Values-----------------------------------\n')
        os.system('python 01_A_Illumina_Preproc.py')
        os.system('Rscript 01_B_Illumina_Extract_Expression.r')

    print('\n--------------------------Merging Queries-----------------------------------\n')
    os.system('python 02_Merge_Query.py')
    print('\n--------------------------Correcting Batches-----------------------------------\n')
    os.system('Rscript 03_Batch_Correction.r')
    print('\n--------------------------Executing Logistic Regression-----------------------------------\n')
    os.system('python 04_Logistic_Regression_Classification.py')
    print('\n--------------------------Generating UMAP Clustering-----------------------------------\n')
    os.system('python 05_UMAP_Clustering.py')

else:
    print('Select Either option 1 or 2')


# In[ ]:




