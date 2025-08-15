from PIL import Image
import os

pasta = "imagens"

lista_arquivos = os.listdir(pasta)

for nome_arquivo in lista_arquivos:
    imagem = Image.open(os.path.join(pasta, nome_arquivo))

    imagem = imagem.convert("P", palette=Image.ADAPTIVE) # removendo essa linha, não irá reduzir tanto o tamanho, mas a qualidade será melhor

    novo_nome = os.path.join(pasta, "reduzido_" + nome_arquivo)
    imagem.save(novo_nome, optimize=True)