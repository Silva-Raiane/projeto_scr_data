import pandas as pd

df = pd.read_csv('saida/base_consolidada_scr.csv', sep=';', encoding='utf-8')

print("Iniciando refinamento...")


df['data_referencia'] = df['arquivo_origem'].str.extract(r'(\={0,1}\d{6})')
df['data_referencia'] = pd.to_datetime(df['data_referencia'], format='%Y%m')


# Lista das colunas financeiras
colunas_valores = ['carteira_ativa', 'vencido_acima_de_90_dias', 'ativo_problematico']

for col in colunas_valores:
    if col in df.columns:
        
        df[col] = df[col].astype(str).str.replace('.', '', regex=False).str.replace(',', '.', regex=False)
        
        df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)
        
    
        df[col] = df[col] / 100


df = df.drop(columns=['arquivo_origem'])

df.to_csv('saida/base_final_powerbi.csv', index=False, sep=';', encoding='latin-1')
print("Refinamento concluído com correção de decimais!")

arquivo_saida_final = 'saida/base_final_powerbi.csv'
df.to_csv(arquivo_saida_final, index=False, sep=';', encoding='latin-1')

print(f"Refinamento concluído! O arquivo '{arquivo_saida_final}' está pronto.")

