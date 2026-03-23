def valida_request(request: str):
    headers = request.split("\n")
    
    if not headers:
        return None, "HTTP/1.1 400 Bad Request\r\n\r\n".encode()
    #verifica se o método é aceito pelo servidor
    if headers[0].split()[0] not in ["GET","POST"]:
        return None, "HTTP/1.1 405 METHOD NOT ALLOWED\r\n\r\n".encode()
    #verifica se a versão do http é aceita
    if headers[0].split()[2] != "HTTP/1.1":
        return None, "505 HTTP Version Not Supported\r\n\r\n".encode()
    
    return headers, None


    #define os grupos e probabilidade de cada elemento do grupo
    #grupos = ["cara","coroa"]
    #pesos = [cara,coroa]
    #escolhe aleatóriamente um elemento de "grupos", com base nos pesos de "weights=pesos", já k define o número de sorteios a ser feito
    #resultado = random.choices(grupos, weights=pesos, k=num)