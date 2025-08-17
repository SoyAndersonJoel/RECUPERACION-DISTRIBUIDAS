# NOMBRE : ANDERSON VILATUÑA

# Balanceador de Carga con Nginx y Docker

Un proyecto simple que muestra cómo funciona un balanceador de carga.

## 📺 Video
🎥 **[Ver en YouTube](https://youtu.be/iSckc3ji9SE)**

## ¿Qué hace?
Distribuye peticiones web entre 3 servidores:
- Servidor 1: recibe 50% del tráfico
- Servidor 2: recibe 33% del tráfico  
- Servidor 3: recibe 17% del tráfico

## Archivos principales
- `app.py` → Aplicación web
- `nginx.conf` → Configuración del balanceador
- `docker-compose.yml` → Organiza todo
- `Dockerfile` → Crea los servidores
- `requirements.txt` → Dependencias

## Cómo usar
1. Instalar Docker
2. Ejecutar: `docker-compose up --build`
3. Abrir: http://localhost
4. Recargar la página varias veces

## ¿Funciona?
Si cada vez que recargas ves servidores diferentes, ¡funciona!

## Resultados
```
WEB-SERVER-01: 15 peticiones (50%)
WEB-SERVER-02: 10 peticiones (33%)
WEB-SERVER-03: 5 peticiones (17%)
```

