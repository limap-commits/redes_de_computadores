import random
import matplotlib.pyplot as plt
from uuid import uuid4

def buscar_arquivo(filename):

        #verifica qual arquivo está sendo solicitado e envia a resposta para o cliente
        if filename == "/":
            filename = "/home.html"
        
        
        #try e except para tratamento de erro quando um arquivo solicitado não existir
        try:
            #abrir o arquivo para enviar ao cliente
            fin = open("htdocs" + filename, "rb")
            #leio o conteúdo do arquivo para uma variável
            content = fin.read()
            #fecho o arquivo
            fin.close()

            #vamos dar encode no response ao invés de usar str diretamente. Pois abrir arquivo css diretamente com open(htdocs + filename) falha
            #devido a caracteres especiais, então foi necessário trabalha com as informações diretamente em bytes
            if ".png" in filename:
                header = "HTTP/1.1 200 OK\r\nContent-Type: image/png\r\n\r\n"
            elif ".gif" in filename:
                header = "HTTP/1.1 200 OK\r\nContent-Type: image/gif\r\n\r\n"
            else:
                header = "HTTP/1.1 200 OK\r\n\r\n"

            #envia resposta, headers termina com linha em branco, por isso dois "\n".
            return header.encode() + content
        except FileNotFoundError:
            #caso o arquivo solicitado não exista no servidor, gera uma resposta de erro
            return ("HTTP/1.1 404 NOT FOUND\n\n<h1>ERROR 404!<br>File Not Found!</h1>").encode()
        
def tratamento_de_request(request):
    request = request.split("\r\n\r\n")
    
    heards = request[0].split("\n")
    #garante que body não é vazio
    if len(request) > 1:
        body = request[1].split("&")
    else:
        body = None

    return heards, body

def body_form_to_dict(body: str) -> dict:
    #Ex body: pagina_atual=/pag_experimentos&face=coroa&experimentos=1000

    #cria dicionário para armazenar de forma mais simples as informações. Ex de elementos_body = {"face": "coroa"}
    elementos_body = {}

    #constroi o dicionário
    for termo in body:
        termo = termo.split("=")
        elementos_body[str(termo[0])] = str(termo[1])
    print(elementos_body)
    return elementos_body

def gerenciador_de_request(method, filename, body):
    if method == "GET":
        return buscar_arquivo(filename)
    
    elif method == "POST":
        #gera dicionário com elementos do body separados termo a termo
        elementos_body = body_form_to_dict(body)
        #pega o elemento do body que possui qual a página atual do cliente no momento em que fez a requisição
        new_filename = elementos_body["pagina_atual"]

        if new_filename in ["%2pag_experimentos","/pag_experimentos","%2Fpag_experimentos"]:
            #AQUI VAI FICAR A LOGICA PARA OS GRAFICOS
            name_grafico = experimentos(elementos_body)

            #AQUI FICA A EDIÇÂO DO NOVO HTML
            new_file_response = response_com_html_formatado(name_grafico)

            return new_file_response

        else: 
            return buscar_arquivo(new_filename)
        
    else:
         return "HTTP/1.1 405 METHOD NOT ALLOWED\r\n\r\n".encode()
    


def experimentos(dados: dict):
    #gera indentificar único e aleatório para nomear as fotos
    UUID = str(uuid4())
    #pagina_atual=%2Fpag_experimentos&face=coroa&probabilidade=89&experimentos=100000
    print("Iniciando Experimentos")
    #número de repetições
    num = int(dados["experimentos"])
    #probabilidade do elemento escolhido sair
    probabilidade = (int(dados["probabilidade"]))/100
    total_sorteado = 0

    media_amostral = [0]
    experimentos_totais = [0]
    
    for n in range(1, num):
        resultado = random.random()
        if resultado < probabilidade:
            total_sorteado += 1
            media_amostral.append(total_sorteado/n)
            experimentos_totais.append(n)

    plt.figure(figsize=(8, 4), dpi=150)

    plt.plot(experimentos_totais, media_amostral, label="Média Amostral")

    plt.axhline(y=probabilidade, linestyle='--', color='red', label="Probabilidade Real")

    plt.xlabel("Número de Experimentos")
    plt.ylabel("Média Amostral")

    plt.title(
        f"Média Amostral por Número de Experimentos "
        f"para moeda {dados['face']} (escala log)"
    )

    plt.xscale("log")
    plt.legend()
    plt.grid(True)

    #fazer gerar nomes aleatorios.
    name_grafico = f"grafico{UUID}.png"
    caminho_grafico = f"htdocs/img/{name_grafico}"
    plt.savefig(caminho_grafico, bbox_inches="tight")
    plt.close()

    print("Imagem gerada e salva com sucesso.")

    return name_grafico

def response_com_html_formatado(nome_imagem="img/grafico.png"):
    try:

        #content = content.replace('src="img/grafico.png"', f'src="{nome_imagem}"')
        content = new_html(nome_imagem)
        header = "HTTP/1.1 200 OK\r\n\r\n"

        #envia resposta, headers termina com linha em branco, por isso dois "\n".
        return header.encode() + content
    
    except FileNotFoundError:
            #caso o arquivo solicitado não exista no servidor, gera uma resposta de erro
            return ("HTTP/1.1 404 NOT FOUND\n\n<h1>ERROR 404!<br>File Not Found!</h1>").encode()
    

def new_html(nome_imagem):
    html = open("htdocs/pag_experimentos.html", "rb")
    content = html.read()
    html.close()

    new = content.replace(b'src="img/grafico.png"', f'src="img/{nome_imagem}"'.encode("utf-8"))
    return new