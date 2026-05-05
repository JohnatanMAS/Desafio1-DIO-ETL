import csv

# EXTRAÇÃO: ler o arquivo CSV
usuarios = []
with open('usuarios.csv', mode='r', encoding='utf-8') as arquivo:
    leitor = csv.DictReader(arquivo)
    for linha in leitor:
        usuarios.append(linha)

# TRANSFORMAÇÃO: gerar mensagens personalizadas
def gerar_mensagem(usuario):
    return (
        f"Olá {usuario['Nome']}! "
        f"Sua conta {usuario['Conta']} está ativa. "
        f"Cartão vinculado: {usuario['Cartao']}. "
        f"Confira nossas novidades!"
    )

for usuario in usuarios:
    usuario['Mensagem'] = gerar_mensagem(usuario)

# CARREGAMENTO: salvar em novo arquivo
with open('usuarios_com_mensagem.csv', mode='w', newline='', encoding='utf-8') as arquivo:
    campos = ['Nome', 'Conta', 'Cartao', 'Mensagem']
    escritor = csv.DictWriter(arquivo, fieldnames=campos)

    escritor.writeheader()
    for usuario in usuarios:
        escritor.writerow(usuario)

print("Arquivo gerado com sucesso!")