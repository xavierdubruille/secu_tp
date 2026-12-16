FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
# Construit la base et prépare l'image OSINT au build
RUN python seed.py && python prepare_static.py
EXPOSE 850
CMD ["python", "app.py"]
