# Scam Awareness Portugal - Starter Scaffold

## Local (Raspberry Pi) setup

1. Copy `.env.example` to `.env` and set real values.
2. `docker compose up -d --build`
3. Visit `http://<pi-ip>` (Caddy is configured for plain HTTP on port 80 for local testing).

## Structure

- `app/main.py` - FastAPI entrypoint, mounts routers
- `app/routers/` - articles, reports, alerts endpoints (stubbed, TODO markers included)
- `app/templates/` - Jinja2 templates, base layout with fixed footer disclaimer
- `app/disclaimer_template.py` - fixed, non-editable disclaimer generator for company-impersonation cases
- `.github/workflows/deploy-pi.yml` - self-hosted runner deploy on push to `dev`
- `.github/workflows/deploy-prod.yml` - SSH deploy to Hetzner on push to `main`

## Next steps (not yet implemented, marked with TODO)

- SQLAlchemy models: users, reports, evidence, alerts, articles
- FastAPI Users integration for registration + email verification
- SQLAdmin panel wiring for moderation
- CNCS/ASAE scraper job (APScheduler)
- Evidence upload + SHA-256 hashing on intake
