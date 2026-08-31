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

#Etapa