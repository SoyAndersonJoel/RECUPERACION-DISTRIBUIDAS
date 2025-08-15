from flask import Flask
import os
import socket

app = Flask(__name__)

# Obtener información del servidor
server_name = os.environ.get('SERVER_NAME', socket.gethostname())
server_port = os.environ.get('PORT', '5000')

@app.route('/')
def home():
    return f"""
    <html>
    <head>
        <title>Servidor Web - {server_name}</title>
        <style>
            body {{ 
                font-family: Arial, sans-serif; 
                text-align: center; 
                padding: 50px;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
            }}
            .container {{ 
                background: rgba(255,255,255,0.1); 
                padding: 30px; 
                border-radius: 10px; 
                max-width: 600px; 
                margin: 0 auto;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🚀 Servidor Web Distribuido</h1>
            <h2>Servidor: {server_name}</h2>
            <p><strong>Puerto:</strong> {server_port}</p>
            <p><strong>Dirección IP:</strong> {socket.gethostbyname(socket.gethostname())}</p>
            <p>¡Balanceador de carga funcionando correctamente!</p>
        </div>
    </body>
    </html>
    """

@app.route('/health')
def health():
    return {
        'status': 'healthy',
        'server': server_name,
        'port': server_port
    }

@app.route('/info')
def info():
    return {
        'server_name': server_name,
        'server_port': server_port,
        'host_ip': socket.gethostbyname(socket.gethostname()),
        'message': 'Aplicación distribuida con balanceador de carga'
    }

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(server_port), debug=True)
