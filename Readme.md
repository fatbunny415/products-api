
# Products API

Microservicio desarrollado con **FastAPI** para la gestión de productos dentro del sistema DIDIFOOD. Este servicio forma parte de una arquitectura modular que incluye también los microservicios de usuarios y órdenes.

## 🚀 Descripción

Este microservicio permite consultar y administrar productos disponibles en el sistema. Está diseñado para ser desplegado fácilmente en plataformas como **Render**, y puede integrarse con otros servicios mediante peticiones HTTP.

## 📁 Estructura del proyecto

```
products/
├── database.py
├── main.py
├── models.py
├── routes.py
├── schemas.py
├── products.db
├── requirements.txt
```

## 🧪 Endpoints disponibles

- `GET /`  
  Retorna un mensaje de bienvenida del microservicio.

- `GET /products/{product_id}`  
  Retorna los datos simulados de un producto según su ID.

*(Puedes añadir más endpoints según lo que tengas en `routes.py`)*

## 📦 Requisitos

El archivo `requirements.txt` incluye todas las dependencias necesarias:

```txt
fastapi==0.121.3
uvicorn==0.38.0
sqlalchemy==2.0.44
sqlmodel==0.0.27
pydantic==2.12.4
httpx==0.28.1
PyJWT==2.10.1
# ...otras dependencias necesarias
```

## 🛠️ Cómo ejecutar localmente

1. Clona el repositorio:
   ```bash
   git clone https://github.com/Fatbunny415/products-api.git
   cd products-api
   ```

2. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

3. Ejecuta el servidor:
   ```bash
   uvicorn main:app --reload --port 8002
   ```

## 🌐 Despliegue en Render

Para desplegar este microservicio en [Render](https://render.com):

- Tipo de servicio: **Web Service**
- Build Command:
  ```bash
  pip install -r requirements.txt
  ```
- Start Command:
  ```bash
  uvicorn main:app --host 0.0.0.0 --port 8000
  ```
- Python version: detectada automáticamente o definida en `render.yaml`

Una vez desplegado, Render te proporcionará una URL pública para consumir los endpoints.

## 👨‍💻 Autor

**Daniel Cardona**  
📧 fatush415@sena.edu.co  
📱 3004444444  
🎓 SENA — Proyecto académico modular con FastAPI

---
```

