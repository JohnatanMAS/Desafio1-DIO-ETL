# Leitura da linha de entrada
entrada = input().strip()

# TODO: Separe os campos da entrada e calcule o valor total da venda (quantidade * valor unitário)
produto, quantidade, valor = entrada.split(',')
# Dica: Use split(',') para separar os valores e int() para converter para inteiro
quantidade = int(quantidade)
valor = int(valor)

total = quantidade * valor
# print(f"{produto}: {total}")  # Exemplo de saída formatada
print(f"{produto}: {total}")
