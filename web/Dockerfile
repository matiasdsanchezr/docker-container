FROM python:3.11-slim
WORKDIR /app
RUN pip install --no-cache-dir flask requests
COPY web_service.py .
EXPOSE 8080
CMD ["python", "web_service.py"]
