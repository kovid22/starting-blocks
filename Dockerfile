FROM python:3.11-slim

WORKDIR /app

COPY drill_3.py .

CMD ["python", "drill_3.py"]