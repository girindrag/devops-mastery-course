# Track 6 Lab (Day 30): Containerize app.py
# Build: docker build -t devops-health:1.0 exercises/06_docker
# Run:   docker run --rm -p 8080:8080 devops-health:1.0
FROM python:3.13-slim

WORKDIR /app
COPY app.py .

ENV PORT=8080
EXPOSE 8080

# TODO: Add a non-root USER instruction (`useradd` / `USER`) for production hardening.
CMD ["python", "app.py"]
