# Imagen base (Python oficial)
FROM python:3.10-slim

# Establece el directorio de trabajo
WORKDIR /app

# Copia los archivos al contenedor
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

# Puerto donde corre Flask
EXPOSE 5000

# Comando que ejecuta la app
CMD ["python", "app.py"]
