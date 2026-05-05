entrada = input()

# separa os nomes pela vírgula
nomes = entrada.split(',')

# remove espaços e transforma em maiúsculas
nomes_tratados = [nome.strip().upper() for nome in nomes]

# junta com "; "
saida = '; '.join(nomes_tratados)

print(saida)