import pandas as pd
import json

# Simulando dados que você gerenciava como Assistente de TI (Inventário)
dados_inventario = {
    'Equipamento': ['Notebook Dell', 'Monitor LG', 'Teclado Mecânico', 'Mouse Logitech'],
    'Status': ['Ativo', 'Manutenção', 'Ativo', 'Ativo'],
    'Responsável': ['Cauã', 'Suporte', 'TI_Lab', 'RH']
}

# 1. Criando um DataFrame (Conhecimento em Pandas)
df = pd.DataFrame(dados_inventario)

# 2. Filtrando apenas equipamentos em 'Manutenção'
em_manutencao = df[df['Status'] == 'Manutenção']

# 3. Convertendo para JSON (Requisito da vaga de integração)
resultado_json = em_manutencao.to_json(orient='records', indent=4)

print("Relatório de Manutenção Gerado:")
print(resultado_json)

# Salvando o arquivo
with open('relatorio_ti.json', 'w') as f:
    f.write(resultado_json)