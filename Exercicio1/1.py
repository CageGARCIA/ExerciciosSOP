import pandas as pd

df = pd.read_csv("Exercicio1/acessos.log", names=["data","hora","ip","pagina"]) #Estamos criando um data frame, que vai ler o arquivo acessos.log e criar colunas para cada info(sem isso a 1 linha de conteudo é perdida)
paginaAcessada = df["pagina"].mode()[0] #mode pega um padrão que se repete muito numa coluna
ipAcessado = df[df["pagina"] == paginaAcessada]["ip"].mode()[0] #faz um mini data frame que vai pegar todas as informações da linha que tenha na coluna pagina o nome da pagina mais acessada. Depois pega o ip dessas paginas.
print(paginaAcessada)
print(ipAcessado)
    
