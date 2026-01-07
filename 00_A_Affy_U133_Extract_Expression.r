library(oligo)
library(affycoretools)
library(limma)
library(genefilter)
library(dplyr)
library(tibble)
library(hgu133plus2.db)
library(affy)

pd_1=read.AnnotatedDataFrame("input_data/pheno_data.txt",header=TRUE,row.names=1)
raw_data_1 = ReadAffy(filenames=rownames(pData(pd_1)),phenoData=pd_1)
eset_data_1=rma(raw_data_1)

##remove probesets that are Affymetrix controls
eset_data_1 <- eset_data_1[-grep("AFFX", rownames(exprs(eset_data_1))), ]
eset_data_1 <- annotateEset(eset_data_1, hgu133plus2.db)

out_1 <- data.frame(fData(eset_data_1), exprs(eset_data_1))
out_1=out_1[!is.na(out_1$SYMBOL),]
out_1=subset(out_1,select=c(PROBEID,SYMBOL))

eset_data_frame_1=as.data.frame((exprs(eset_data_1)))
eset_data_frame_1=merge(out_1,eset_data_frame_1,by='row.names')%>%
dplyr::select(-c(Row.names,PROBEID))%>%
group_by(SYMBOL)%>%
summarise(across(everything(),~ mean(.x, na.rm = TRUE)))%>%
rename('GENE'='SYMBOL')
 
write.table(eset_data_frame_1,'expr_data/query_expression.txt',row.names=TRUE,quote=FALSE,sep='\t')



