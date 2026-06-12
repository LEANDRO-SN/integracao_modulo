import json
from http.server import BaseHTTPRequestHandler, HTTPServer

class AlertCentralHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        # Captura o tamanho do payload recebido
        content_length = int(self.headers.get('Content-Length', 0))
        post_data = self.rfile.read(content_length)
        
        try:
            # Tenta decodificar e interpretar o JSON recebido
            data = json.loads(post_data.decode('utf-8'))
            
            # Validação do contrato do JSON (Cenário 3)
            required_fields = ['id_estacao', 'temperatura', 'status']
            if not all(field in data for field in required_fields):
                raise ValueError("Campos cruciais ausentes no payload.")
            
            temperatura = data['temperatura']
            status = data['status']
            
            # Validação de campo vazio (Cenário 3)
            if temperatura == "" or temperatura is None:
                raise ValueError("O campo 'temperatura' não pode ser vazio.")
            
            # Conversão segura para numérico
            temp_val = float(temperatura)
            
            # Aplicação da Regra de Negócio (Cenários 1 e 2)
            if temp_val > 70 or status == "manutencao":
                response_data = {"bloquear": True}
            else:
                response_data = {"bloquear": False}
                
            # Resposta de Sucesso (HTTP 200)
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(response_data).encode('utf-8'))
            
        except (json.JSONDecodeError, ValueError, TypeError) as e:
            # Tratamento controlado de erros sem derrubar o servidor (HTTP 400)
            self.send_response(400)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            response_data = {
                "error": "Bad Request",
                "detalhes": str(e)
            }
            self.wfile.write(json.dumps(response_data).encode('utf-8'))

def run(port=8001):
    server_address = ('', port)
    httpd = HTTPServer(server_address, AlertCentralHandler)
    print(f"[*] Módulo B (Servidor) aguardando dados na porta {port}...")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n[!] Desligando o servidor.")
        httpd.server_close()

if __name__ == '__main__':
    run()