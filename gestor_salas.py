#Etapa1 - Cadrasto das Empresas e seus projetos

Startup = {
"nome": "Flare Solution",
"etapa": "Aceleração",
"Início": "Abril de 2026"    
}
projetos_ativos = ["Apps Mobile", "Signal Found"]

print("STARTUP:",Startup["nome"],"Fase:",Startup["etapa"])
print("Projeto em andamento", projetos_ativos[0],"início:", Startup["Início"])

#Etapa 2 - Mapeamento de Sala
#Sala Ocupada = 1 e Sala Livre = 0
sala = ([1,0],
        [0,1]
)
print("Status da Sala A1",sala[0][0])
print("Status da Sala A2",sala[0][1])
print("Status da Sala B1",sala[1][0])
print("Status da Sala B2",sala[1][1])
print("Classificação de Status: 1 = Ocupada e 0 = Livre")

#Etapa3 - Leitura de Dados Operacionais
with open("dados.csv", "r", encoding="utf-8") as arquivo:
    cabecalho = arquivo.readline()
    linha1 = arquivo.readline()
    linha2 = arquivo.readline()
    linha3 = arquivo.readline()
    linha4 = arquivo.readline()

print("Cabeçalho:", cabecalho)
print("Linha 1:", linha1)
print("Linha 2:", linha2)
print("Linha 3:", linha3)
print("Linha 4:", linha4)

#Etapa4 Painel Consolidado da Empresa
startups = Startup["nome"]
custos = [
    float(linha.split(",")[1].strip())
    for linha in (linha1, linha2, linha3, linha4)
]
custo_total = sum(custos)

print("\nPAINEL CONSOLIDADO DA EMPRESA")
print("Empresa:", startups)
print("Sala ocupada: Sala A1")
print(f"Valor total investido/gasto: R$ {custo_total:.2f}")

