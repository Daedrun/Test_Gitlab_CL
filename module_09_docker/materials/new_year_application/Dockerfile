FROM python:3.10

WORKDIR /app

COPY requirements.txt ./
COPY templates ./templates
COPY static ./static
RUN python -m pip install -r requirements.txt

COPY app.py ./



ENTRYPOINT ["python", "app.py"]