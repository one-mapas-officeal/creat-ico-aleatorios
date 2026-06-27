import os
import time
import random
from PIL import Image, ImageDraw

def criar_icone_aleatorio(pasta_destino):
    # Cria a pasta se ela não existir
    if not os.path.exists(pasta_destino):
        os.makedirs(pasta_destino)

    while True:
        # Define tamanho do ícone (padrão 256x256 para alta qualidade)
        tamanho = (256, 256)
        cor_fundo = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
        
        # Cria uma nova imagem
        img = Image.new("RGBA", tamanho, cor_fundo)
        draw = ImageDraw.Draw(img)
        
        # Desenha formas aleatórias para diferenciar os ícones
        for _ in range(5):
            cor_forma = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
            x0, y0 = random.randint(0, 128), random.randint(0, 128)
            x1, y1 = random.randint(128, 256), random.randint(128, 256)
            draw.rectangle([x0, y0, x1, y1], fill=cor_forma)

        # Nomeia o arquivo com o timestamp atual
        timestamp = int(time.time())
        nome_arquivo = os.path.join(pasta_destino, f"icone_{timestamp}.ico")
        
        # Salva como .ico
        img.save(nome_arquivo, format="ICO")
        print(f"Ícone salvo: {nome_arquivo}")
        
        # Aguarda 1 segundo
        time.sleep(1)

if __name__ == "__main__":
    pasta = "icones_gerados"
    print(f"Gerando ícones na pasta '{pasta}'... Pressione Ctrl+C para parar.")
    try:
        criar_icone_aleatorio(pasta)
    except KeyboardInterrupt:
        print("\nProcesso encerrado pelo usuário.")
