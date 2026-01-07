library(limma)
library(dplyr)
library(tibble)

x1 <- read.ilmn("expr_data/illumina_unnormalized.txt",expr='AVG_Signal',probeid="TargetID")
y1 <- neqc(x1)

eset_data_frame_1=as.data.frame(y1$E)%>%tibble::rownames_to_column("PROBEID")

out_1=read.csv('data_library/GPL2507_Human_WG-6.csv')%>%select(c(Target,Symbol))%>%rename('PROBEID'='Target','SYMBOL'='Symbol')

eset_data_frame_1=merge(out_1,eset_data_frame_1,by='PROBEID')%>%
dplyr::select(-c(PROBEID))%>%
group_by(SYMBOL)%>%
summarise(across(everything(),~ mean(.x, na.rm = TRUE)))%>%
rename('GENE'='SYMBOL')%>%
dplyr::filter(GENE!='')
 
write.table(eset_data_frame_1,'expr_data/query_expression.txt',row.names=FALSE,quote=FALSE,sep='\t')



