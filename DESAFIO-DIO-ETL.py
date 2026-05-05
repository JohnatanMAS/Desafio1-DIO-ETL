import random

usuarios = [
    {"nome": "João", "hobby": "tecnologia"},
    {"nome": "Maria", "hobby": "moda"},
    {"nome": "Carlos", "hobby": "esportes"},
    {"nome": "Ana", "hobby": "filmes"}
]

def gerar_mensagem(usuario):
    templates = [
        f"Oi, {usuario['nome']}! Tudo bem? Vi que você curte {usuario['hobby']}, então achei que ia gostar das novidades que chegaram.",
        
        f"Fala, {usuario['nome']}! Passando pra te avisar que tem coisa nova sobre {usuario['hobby']} que combina com você.",
        
        f"{usuario['nome']}, você que gosta de {usuario['hobby']}, dá uma olhada nas novidades — acho que vai curtir.",
        
        f"Oi {usuario['nome']}! Lembrei de você porque saíram novidades de {usuario['hobby']}. Vale a pena conferir!"
    ]
    
    return random.choice(templates)

for usuario in usuarios:
    mensagem = gerar_mensagem(usuario)
    print(mensagem)