# Golden Bridge – AWS Architecture Diagram (Docker + Python diagrams)

This repo generates an editable AWS architecture diagram for the Golden Bridge project using the [diagrams](https://github.com/mingrammer/diagrams) Python library, entirely inside Docker (no local Python install needed).

What’s modeled:
- AWS Account: Golden Bridge
- Region (single region) spanning 3 Availability Zones
- ECS Cluster running two applications:
  - API task (fronted by API Gateway for REST)
  - Portal task (fronted by an Application Load Balancer)
- Shared Aurora PostgreSQL (Multi-AZ)
- External calls to Auth0
- Internet users accessing API and Portal

Output:
- ./out/golden_bridge.png

## Prerequisites

- Docker Desktop (or Docker Engine) with Docker Compose v2.

## Quick start

1) Build the Docker image:
   ```bash
   docker compose build
   ```

2) Generate the diagram:
   ```bash
   docker compose run --rm diagram
   ```
   The output image will be created at:
   ```
   out/golden_bridge.png
   ```

Alternatively, you can use the Makefile:
```bash
make build
make diagram
```

## Editing the diagram

- Edit `diagram.py` to adjust components, labels, layout, region/AZs, etc.
- Re-run the commands above to regenerate the image.

### Customize Region and AZs
At the top of `diagram.py`, change:
```python
REGION = "us-east-1"
AZS = ["us-east-1a", "us-east-1b", "us-east-1c"]
```

### Notes on icons
- Uses AWS icons provided by the diagrams library (e.g., API Gateway, ALB, ECS, Aurora).
- Auth0 is represented as an external internet/SaaS endpoint.

## Clean up
```bash
make clean
```
Removes the `out/` directory with generated images.

## Troubleshooting

- If the image doesn’t render, ensure graphviz is installed inside the container (the Dockerfile installs it).
- If you want a different output name or format, adjust the `OUT_DIR`, `FILENAME`, and `OUT_FORMAT` constants at the top of `diagram.py`.
