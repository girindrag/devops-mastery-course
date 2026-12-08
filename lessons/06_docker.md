# Track 6: Docker (Days 26–30)

## Mac Setup
```sh
brew install colima docker
colima start
docker run --rm hello-world
```

## Core Commands
```sh
docker build -t my-app:1.0 .
docker run --rm -p 8080:8080 my-app:1.0
docker ps
docker logs -f <container_id>
docker exec -it <container_id> sh
```

## Dockerfile Best Practices
- Use slim base images (`python:3.13-slim`).
- Copy `requirements.txt` / install dependencies *before* copying app source so Docker reuses cached layers.
- Add `.venv/`, `.git/`, and `videos/` to `.dockerignore`.
- Run as a non-root user when deploying to production.
