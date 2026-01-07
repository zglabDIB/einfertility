<h1>E-InFertilityTest</h1>
<b>E-InFertilityTest</b> is a predictive model designed to estimate the risk of infertility in unknown sperm samples. It uses a specific feature set of significantly expressed genes between fertile and infertile samples associated with conditions such as <b>Asthenozoospermia</b>, <b>Teratozoospermia</b>, and <b>Asthenoteratozoospermia</b>, based on microarray data. The model employs <b>logistic regression</b> to calculate the probability of the fertility status corresponding to a given sample. Moreover, it incorporates explainable AI generated using the <b>SHAP (SHapley Additive exPlanations)</b> (https://shap.readthedocs.io/en/latest/index.html) package to identify the causative genetic features behind the fertility status of given sample. Finally, it uses a <b>UMAP (Uniform Manifold Approximation and Projection)</b> based clustering algorithm to visualize the grouping of unknown samples according to their predicted fertility status, based on their gene expression patterns.

<h2>Pre-requisite:</h2>
<h3>Allowable Dataset Platform:</h3> 
The model has been trained upon both microarray and RNAseq dataset corresponding to Affymetrix and Illumina technologies respectively. The Affymetrix dataset includes the following platforms:
<ul>
    <li>GPL570: [HG-U133_Plus_2] Affymetrix Human Genome U133 Plus 2.0 Array.</li>
    <li>GPL17692: [HuGene-2_1-st] Affymetrix Human Gene 2.1 ST Array [transcript (gene) version].</li>
</ul>
The Illumina dataset belongs to the following platforms:
<ul>
    <li>GPL2507: Sentrix Human-6 Expression BeadChip</li>
    <li>GPL2700: Sentrix HumanRef-8 Expression BeadChip</li>
</ul>
<br/>

<h3>Git Clone:</h3> 
<ul>
    <li>Install the <b>git</b> application in order to clone the tool from github(<a href='https://git-scm.com/downloads'>git</a>)</li>
    <li>Clone the whole application using following command</li>
    <pre>git clone https://github.com/zglabDIB/einfertility.git</pre>
</ul>

<h3>Software:</h3>
The model can be executed in both windows and linux operating systems. It has been developed using both R and Python programming language. The set up of programming environment associated with both the languages is described as follows:
<h3>R programming Environment setup:</h3>
<ul>
<li>Download the R programming tools from (<a href='https://cran.r-project.org/'>R Programing</a>). Then run the following command to install the libraries required to perform the prediction task:</li>
    <pre>install.packages("dplyr")</pre>
    <pre>install.packages("tibble")</pre>
    <pre>install.packages("BiocManager")</pre>
    <pre>BiocManager::install("genefilter")</pre>
    <pre>BiocManager::install("limma")</pre>
    <pre>BiocManager::install("affy")</pre>
    <pre>BiocManager::install("affycoretools")</pre>
    <pre>BiocManager::install("oligo")</pre>
    <pre>BiocManager::install("hgu133plus2.db")</pre>
    <pre>BiocManager::install("hgu133plus2cdf")</pre>
    <pre>BiocManager::install("sva")</pre>
    <pre>BiocManager::install("hugene20sttranscriptcluster.db")</pre>
</ul>
<h4>Python programming Environment setup:</h4>
<ul>
<li>Download anaconda distribution from their official website (<a href='https://www.anaconda.com/download'>Anaconda</a>)</li>
<li>Create a conda environment named viz. einfertility using the following command in order to install python 3.8</li>
<pre>conda create -n einfertility -c bioconda -c conda-forge python=3.8 -y</pre>
<li>Activate the conda environment using</li>
<pre>conda activate einfertility or source activate einfertility</pre>
<li>Move to that downloaded einfertility directory using</li>
<pre>cd "downloaded_path"/einfertility/</pre>
<li>Download the necessary python packages from the requirement.txt file provided here using</li>
<pre>pip  install -r requirement.txt</pre>
</ul>


<h2>Code Execution Procedure:</h2>
<ul>
<li>The <b>“example”</b> folder includes sample datasets for both <b>Affymetrix</b> and <b>Illumina</b> technologies. The <b>“affy”</b> folder contains the Affymetrix microarray data corresponding to two platforms <b>HG-U133_Plus_2</b> and <b>HuGene-2_1-st</b>, provided as probe intensity files, along with a <b>“pheno_data.txt”</b> file that specifies the phenotype information for the input datasets. The file format should be kept exactly as shown in the example folder. The <b>“illumina”</b> folder contains the input dataset corresponding to the Illumina technology.</li>
<li>Before executing copy the dataset into the <b>“input_data”</b> folder. Prior to the execution <b>placeholder</b> file should be deleted.</li>
<li>Then execute by running following command:</li>
<pre>python main.py</pre>
<li>In the first step it gives a select options whether input dataset belongs to affymetrix (select 1) or Illumina (select 2) [Both type of dataset can’t be selected in a single time]. Corresponding to the affymetrix platform user can select either HG-U133_Plus_2 (choose A) or HuGene-2_1-st (choose B). Based on your dataset proceed with required selection.</li>
<li>Once everything gets executed, the final output has been placed <b>“output”</b> where it generates multiple files including the text file containing Prediction score generated by Logistic Regression. Gene specific Shapely values deriving the explanation about the sample specific fertility status along with the waterfall plot and a UMAP based scatter plot shows the positioning of input sample corresponding to given cluster.</li>
<li> It is advisable to execute the program on more than one sample as for rma and neqc, normalization across multiple samples produces more valid and interpretable results than single-sample normalization when samples are to be compared, because it removes between-array technical variation that single-sample normalization cannot estimate.</li>
</ul>