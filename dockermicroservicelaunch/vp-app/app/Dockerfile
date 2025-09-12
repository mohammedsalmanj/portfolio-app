FROM python:3.11-slim

WORKDIR /app

# small deps for many images; adjust if not needed
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

# run with gunicorn for a production-like server
CMD ["gunicorn", "-w", "2", "-b", "0.0.0.0:5000", "app:app"]
