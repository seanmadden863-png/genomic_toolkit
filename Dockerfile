FROM python:3.12-slim
WORKDIR /app
COPY pyproject.toml ./
COPY src/ ./src/
COPY sample_data/ ./sample_data/
RUN pip install --no-cache-dir .
ENTRYPOINT ["genomic-toolkit"]
CMD ["--help"]
