import urllib.request
import json
import sys

def disparar_requisicao(payload_dict=None, string_bruta=None):
    url = "http://localhost:8001"
    
    # Define se enviará um JSON correto ou uma string malformada para o teste de erro
    if string_bruta is not None:
        data = string_bruta.encode('utf-8')
    else:
        data = json.dumps(payload_dict).encode('utf-8')
        
    req = urllib.request.Request(
        url, 
        data=data, 
        headers={'Content-Type': 'application/json'}, 
        method='POST'
    )
    
    try:
        with urllib.request.urlopen(req) as response:
            status_code = response.getcode()
            response_body = response.read().decode('utf-8')
            print(f"Status HTTP Recebido: {status_code}")
            print(f"Payload de Resposta: {response_body}")
    except urllib.error.HTTPError as e:
        # Captura as respostas controladas de erro vindas do servidor (ex: 400)
        print(f"Status HTTP Recebido: {e.code}")
        print(f"Payload de Resposta (Erro): {e.read().decode('utf-8')}")
    except Exception as e:
        print(f"Erro inesperado de comunicação: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Como usar: python modulo_a.py [1|2|3]")
        print("1 = Cenário Normal | 2 = Cenário Crítico | 3 = Tratamento de Erro")
        sys.exit(1)
        
    cenario = sys.argv[1]
    
    if cenario == "1":
        print("\n>>> Executando Cenário 1: Integração Normal")
        payload = {"id_estacao": "EST-JH7", "temperatura": 35, "status": "carregando"}
        disparar_requisicao(payload_dict=payload)
        
    elif cenario == "2":
        print("\n>>> Executando Cenário 2: Integração Crítica (Superaquecimento)")
        payload = {"id_estacao": "EST-JH7", "temperatura": 85, "status": "carregando"}
        disparar_requisicao(payload_dict=payload)
        
    elif cenario == "3":
        print("\n>>> Executando Cenário 3 (Parte A): Campo Obrigatório Vazio")
        payload = {"id_estacao": "EST-JH7", "temperatura": "", "status": "carregando"}
        disparar_requisicao(payload_dict=payload)
        
        print("\n>>> Executando Cenário 3 (Parte B): JSON com Formato Quebrado")
        json_quebrado = '{"id_estacao": "EST-JH7", "temperatura": 35, "status": ' # String malformada de propósito
        disparar_requisicao(string_bruta=json_quebrado)