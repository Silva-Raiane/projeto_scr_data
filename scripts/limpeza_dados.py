import pandas as pd
import glob
import os

pasta_dados = 'dados/'
arquivo_saida = 'saida/base_consolidada_scr.csv'

if not os.path.exists('saida'):
    os.makedirs('saida')

arquivos_csv = glob.glob(os.path.join(pasta_dados, 'scrdata_*.csv'))

print(f"Encontrados {len(arquivos_csv)} arquivos. Iniciando consolidação...")

lista_df = []

for arquivo in arquivos_csv:
    
    df = pd.read_csv(arquivo, sep=';', encoding='latin-1')
    
    
    df['arquivo_origem'] = os.path.basename(arquivo)
    
    lista_df.append(df)


df_final = pd.concat(lista_df, ignore_index=True)


df_final.columns = df_final.columns.str.strip()

df_final.to_csv(arquivo_saida, index=False, sep=';', encoding='utf-8')

print(f"Sucesso! Arquivo consolidado salvo em: {arquivo_saida}")
print(f"Total de linhas processadas: {len(df_final)}")