FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY setup.cfg pyproject.toml README.md ./
COPY src src/

RUN pip install .

ENTRYPOINT ["device_analysis"]
