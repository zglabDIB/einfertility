library(oligo)
library(affycoretools)
library(limma)
library(genefilter)
library(dplyr)
library(tibble)
library(affy)
library(sva)

merge_expr=read.delim('expr_data/merged_expression_train_query.txt',sep='\t')
merge_expr=merge_expr%>%tibble::column_to_rownames("GENE")%>%as.matrix()

pheno=read.AnnotatedDataFrame('expr_data/batch_pheno_train_query.txt',header=TRUE,row.names=1,sep='\t')
pheno=pData(pheno)
type = pheno$Type
batch = pheno$Batch

modcombat = model.matrix(~1, data=pheno)
merge_expr = ComBat(dat=merge_expr, batch=batch, mod=modcombat, par.prior=TRUE,mean.only = FALSE,ref.batch='Train')
merge_expr_query=merge_expr[,34:dim(merge_expr)[2], drop = FALSE]

write.table(as.data.frame(merge_expr),'expr_data/batch_corrected_train_query.txt',row.names=TRUE,quote=FALSE,sep='\t')
write.table(as.data.frame(merge_expr_query),'expr_data/batch_corrected_query.txt',row.names=TRUE,quote=FALSE,sep='\t')




