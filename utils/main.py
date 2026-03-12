import pandas as pd 

excel_file = '230815_Final Gene List.xlsx'
df_genes = pd.read_excel(excel_file  , sheet_name='FINAL LIST')
# df_causal = pd.read_excel(excel_file  , sheet_name='Causal BC Genes')
df_pubs = pd.read_excel(excel_file  , sheet_name='Literatures with Pubmed Link')

df_pubs = df_pubs.drop_duplicates()

df_genes = df_genes.join(df_pubs.set_index('Literatures'), on='Literatures')å-øæåæå'
df_genes = df_genes.sort_values(by=['Gene', 'SNP Identifiers', 'SNP location'])

df_genes['Allele Frequency (GnomAD)'] = \
    df_genes['Allele Frequency (GnomAD)'].str.replace('>', '&gt;').replace('<', '&lt;')

html = ""
for index, ele in df_genes.iterrows():
    string = """
          <tr>
            <td>{gene}</td>
            <td>{snp_id}</td>
            <td>{snp_loc}</td>
            <td>{locus}</td>
            <td>{disease}</td>
            <td>{af}</td>
            <td><a href="{pubmed}" target="_blank" rel="noopener noreferrer">{literature}</a></td>
          </tr>
          """.format(gene=ele['Gene'],
               snp_id=ele['SNP Identifiers'],
               snp_loc=ele['SNP location'],
               locus=ele['Genomic loci'],
               disease=ele['Disease or Protective allele'],
               af=ele['Allele Frequency (GnomAD)'],
               pubmed=ele['Pubmed Links'],
               literature=ele['Literatures'])

    html += string

with open('genes_body.html', 'w', encoding='utf-8') as f:
    f.write(html)
