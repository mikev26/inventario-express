# Inventario Express

API HTTP sencilla para demostrar un flujo CI/CD gratuito con **GitHub Actions** y **Docker**.

## Requisitos
- Python 3.12 o superior
- Git
- Docker Desktop (para construir y ejecutar la imagen localmente)

## Ejecutar localmente
No se requieren paquetes externos: la API utiliza la biblioteca estándar de Python.

```bash
python -m src.app
```

La API queda disponible en `http://localhost:5000`.

## Endpoints
- `GET /`: información general.
- `GET /health`: estado del servicio.
- `GET /products`: listado de productos de ejemplo.

## Ejecutar pruebas
```bash
python -m unittest discover -s tests -v
```

## Docker
```bash
docker build -t inventario-express:local .
docker run --rm -p 5000:5000 inventario-express:local
```
Luego consulta `http://localhost:5000/health`.

## Pipeline de GitHub Actions
El flujo está en `.github/workflows/ci-cd.yml`. Se ejecuta automáticamente al hacer push a `main`, al abrir o actualizar un pull request hacia `main`, y manualmente desde la pestaña Actions.

Contiene seis trabajos ordenados mediante `needs`:
1. Validación del código.
2. Instalación de dependencias.
3. Pruebas automatizadas.
4. Construcción del proyecto.
5. Construcción y verificación de imagen Docker.
6. Despliegue simulado y carga de `deployment.txt` como artefacto.

El trabajo Docker construye la imagen dentro del runner gratuito de GitHub-hosted Actions, pero no la publica en un registro ni despliega en un servidor real. El último trabajo registra la versión del commit y el ambiente de pruebas como artefacto descargable.

## Publicar en GitHub
Crea un repositorio gratuito llamado `inventario-express`. Desde esta carpeta ejecuta:

```bash
git init
git add .
git commit -m "Version inicial de Inventario Express"
git branch -M main
git remote add origin https://github.com/USUARIO/inventario-express.git
git push -u origin main
```

Sustituye `USUARIO` por tu usuario de GitHub y usa la URL real del repositorio. Después abre la pestaña **Actions** para ver el flujo. Los runners alojados por GitHub tienen cuotas y condiciones según el tipo de cuenta y repositorio; el uso debe mantenerse dentro de los límites gratuitos vigentes.
