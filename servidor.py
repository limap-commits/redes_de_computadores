a = b'POST / HTTP/1.1\r\nHost: 127.0.0.1:8090\r\nConnection: keep-alive\r\nContent-Length: 28\r\nCache-Control: max-age=0\r\nsec-ch-ua: "Not(A:Brand";v="8", "Chromium";v="144", "Google Chrome";v="144"\r\nsec-ch-ua-mobile: ?0\r\nsec-ch-ua-platform: "Windows"\r\nUpgrade-Insecure-Requests: 1\r\nUser-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36\r\nOrigin: null\r\nContent-Type: application/x-www-form-urlencoded\r\nAccept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7\r\nSec-Fetch-Site: cross-site\r\nSec-Fetch-Mode: navigate\r\nSec-Fetch-User: ?1\r\nSec-Fetch-Dest: document\r\nAccept-Encoding: gzip, deflate, br, zstd\r\nAccept-Language: pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7\r\n\r\nface=coroa&experimentos=1000'

a = a.decode().splitlines()
print(a)


import socket
from validador_request import valida_request
import utils

#define o endereço IP do host, se estiver apenas '' indica que o host é local, ou seja, 127.0.0.1
SERVER_HOST = ''

#define por qual porta o servidor vai ouvir as requisições. Se for local é interessante colocar números de 1024 à cerca de 49.151. Se for web é port 80
SERVER_PORT = 8090

#cria o socket
#o primerio parâmetro identifica que o socket usará endereços IPv4, já o segundo é o tipo de protocolo(HTTP em nosso caso)
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

#o primeira parâmetro diz que será uma mudança aplicada em nível do socket, o segundo que o socket poderá usar uma porta em 
# "espera" e o terceiro ativa nossa mudança
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

#atrela o socket ao IP da máquina e o número da porta.
server_socket.bind((SERVER_HOST, SERVER_PORT))

#faz com que o servidor passe a escutar conexões
server_socket.listen(1)

#mensagem inicial do servidor
print("Servidor em execução...")
print("Escutando por conexões na porta %s" % SERVER_PORT)

#cria o while que receberá as requisições
while True:
    #espera por conexão
    #cliente_connection cria um socket dedicado para trocar dados com o cliente
    #cliente_addres: tupla (IP cliente, Porta do cliente)
    client_connection, cliente_addres = server_socket.accept()

    #pega solicitação do cliente
    """Implementar o recebimento de mais de 1024 bytes"""
    request = client_connection.recv(1024).decode()
    request_valida = False
    headers = None
    erro_response = None

    if request:
        headers, erro_response = valida_request(request)
    
    if erro_response:
        response = erro_response
    if headers:
        #imprime a requisição do cliente
        print(request)

        #Separa body do cabeçalho
        headers, body = utils.tratamento_de_request(request)

        #impreme o cabeçalho
        print(headers)
        #imprime body
        print(body)
   
        #pega a primeira linha de headers
        headers_fist_line = headers[0].split()

        #pega o nome do arquivo que está sendo solicitado
        filename = headers_fist_line[1]
        print(f"file:{filename}")

        #checa o tipo de solicitação
        if headers_fist_line[0] == "GET":
            response = utils.gerenciador_de_request("GET", filename, body)
        elif headers_fist_line[0] == "POST":
            response = utils.gerenciador_de_request("POST", filename, body)

    #envia a resposta HTTP
    client_connection.sendall(response)

    client_connection.close()

#server_socket.close()



