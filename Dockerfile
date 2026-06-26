FROM python:3.9-slim

WORKDIR /app

# Installation des dépendances système si nécessaire (ex: pour certains plots)
RUN apt-get update && apt-get install -y build-essential

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Exposition du port Streamlit
EXPOSE 8501

CMD ["streamlit", "run", "src/visualization/dashboard.py", "--server.address=0.0.0.0"]