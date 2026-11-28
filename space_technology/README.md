# SPACE TECHNOLOGY — sitio corporativo

Proyecto inicial de la web corporativa de SPACE TECHNOLOGY, desarrollado con Flask.

## Estructura

- `app.py`: aplicación Flask.
- `templates/index.html`: página principal.
- `static/css/style.css`: diseño adaptable.
- `static/js/main.js`: menú móvil.
- `requirements.txt`: dependencias.
- `render.yaml`: configuración de despliegue en Render.

## Ejecutar localmente (Windows)

1. Instala Python 3.10 o superior.
2. Abre CMD dentro de esta carpeta.
3. Ejecuta:

```bash
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

4. Abre `http://127.0.0.1:5000`.

## Publicar en Render

1. Sube el contenido del proyecto a un repositorio de GitHub.
2. En Render, crea un nuevo **Web Service** y conecta el repositorio.
3. Build Command: `pip install -r requirements.txt`
4. Start Command: `gunicorn app:app`
5. Selecciona un plan de alojamiento adecuado y despliega.

También se incluye `render.yaml` para despliegue mediante Blueprint.

## Antes de publicar

- Confirmar razón social/nombre comercial y datos legales que se mostrarán.
- Revisar textos, servicios y alcance real de cada producto.
- Confirmar precios y si se publicarán paquetes de información empresarial.
- Configurar política de privacidad, términos y avisos sobre tratamiento de datos.
- Verificar que la recopilación, uso y comercialización de información empresarial/personales cumpla la normativa aplicable.
- Confirmar que el enlace de Goodbotsend y el número de WhatsApp sean los definitivos.

La vista del panel Goodbotsend en esta página es una ilustración de interfaz, no una captura ni un panel conectado a datos reales.
