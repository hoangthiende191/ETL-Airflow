FROM python:3.12.4

WORKDIR /app

COPY requirements.txt .

RUN pip install -r requirements.txt

COPY . . 

CMD ["python","-m","src.pipeline"]

# Build: docker build -t mini-etl . 
# Run: docker run --env-file .env -v "${PWD}/logs/pipeline.log:/app/logs/pipeline.log" mini-etl
