# Demostración de Microservicios con Docker

## Estructura

```text
docker-demo/
├── docker-compose.yml
├── app/
│   ├── Dockerfile
│   └── app.py
└── web/
    ├── Dockerfile
    └── web_service.py
```

## Comandos

```bash
docker-compose up -d       # levantar
docker-compose ps          # verificar
docker-compose logs -f     # ver logs
docker-compose down        # detener
docker-compose down -v     # detener + borrar volumen
```

## Acceder

- <http://localhost:8080> -> visor HTML
- <http://localhost:8080/logs> -> log raw (text/plain)
