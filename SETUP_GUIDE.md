# Scam Awareness Portugal — Full Setup Guide

This guide walks through everything from zero to a running local (Raspberry Pi) staging
environment with automated CI/CD, plus the path to production on Hetzner later.

---

## 0. What You're Building

- FastAPI backend serving articles, community reports, and official scam alerts
- PostgreSQL database, all in Docker
- Caddy reverse proxy (automatic HTTPS in production, plain HTTP locally)
- GitHub Actions CI/CD: push to `dev` -> auto-deploys to your Raspberry Pi;
  push to `main` -> auto-deploys to your Hetzner VPS (once you set that up)

---

## 1. Prerequisites

On the Raspberry Pi 5:
- Raspberry Pi OS (64-bit) installed, SSH enabled
- Docker + Docker Compose installed:
  ```
  curl -fsSL https://get.docker.com -o get-docker.sh
  sudo sh get-docker.sh
  sudo usermod -aG docker $USER
  sudo apt install -y docker-compose-plugin
  ```
  Log out/in (or reboot) after this so the group change applies.

On your dev machine:
- Git installed
- A GitHub account with a **private** repository created (e.g. `scam-awareness-pt`)

---

## 2. Push This Scaffold to GitHub

Unzip the provided archive, then from inside the folder:

```
git init
git checkout -b dev
git add .
git commit -m "Initial scaffold"
git remote add origin git@github.com:<your-username>/scam-awareness-pt.git
git push -u origin dev
```

---

## 3. Configure Environment Variables

Copy the example env file and fill in real secrets:

```
cp .env.example .env
```

Edit `.env`:
- `DB_PASSWORD` — pick a strong password
- `SECRET_KEY` — generate one with: `openssl rand -hex 32`

Never commit `.env` — it's already excluded via `.gitignore`.

---

## 4. Run It Manually on the Pi (First Test)

Clone the repo onto the Pi (or copy the unzipped folder over via `scp`), then:

```
cd scam-awareness-pt
docker compose up -d --build
```

Check containers are healthy:
```
docker compose ps
docker compose logs -f app
```

From any device on your home network, open:
```
http://<pi-ip-address>
```

You should see the homepage. If it doesn't load, check `docker compose logs caddy`
and `docker compose logs app` for errors.

---

## 5. Set Up the Self-Hosted GitHub Actions Runner (Pi)

1. On GitHub: go to your repo -> **Settings** -> **Actions** -> **Runners** -> **New self-hosted runner**
2. Choose **Linux**, architecture **ARM64**
3. GitHub shows you download + config commands specific to your repo. On the Pi, run something like:
   ```
   mkdir actions-runner && cd actions-runner
   curl -o actions-runner-linux-arm64-X.X.X.tar.gz -L <url-from-github>
   tar xzf ./actions-runner-linux-arm64-X.X.X.tar.gz
   ./config.sh --url https://github.com/<your-username>/scam-awareness-pt --token <token-from-github>
   ```
4. Install it as a persistent background service so it survives reboots:
   ```
   sudo ./svc.sh install
   sudo ./svc.sh start
   ```
5. Confirm on GitHub (Settings -> Actions -> Runners) that the runner shows as **Idle** / online.

From now on, every `git push` to the `dev` branch will trigger
`.github/workflows/deploy-pi.yml`, which runs on the Pi itself and executes:
```
docker compose down
docker compose up -d --build
```
No manual SSH needed — just push code and watch the Actions tab on GitHub.

---

## 6. Test the Auto-Deploy Loop

Make a small change (e.g. edit text in `app/templates/home.html`), then:
```
git add .
git commit -m "Test auto deploy"
git push origin dev
```
Watch the **Actions** tab on your GitHub repo — you should see the workflow run
on your self-hosted runner, and within a minute or two the change should be live
at `http://<pi-ip-address>`.

---

## 7. Project Structure Reference

```
scam-awareness-pt/
├── docker-compose.yml        # app + db + caddy services
├── Caddyfile                 # reverse proxy config (HTTP for local, HTTPS template for prod)
├── .env.example               # copy to .env and fill in secrets
├── .github/workflows/
│   ├── deploy-pi.yml          # auto-deploy to Pi on push to `dev`
│   └── deploy-prod.yml        # auto-deploy to Hetzner on push to `main` (needs VPS secrets)
└── app/
    ├── Dockerfile
    ├── requirements.txt
    ├── main.py                 # FastAPI entrypoint
    ├── disclaimer_template.py  # FIXED, non-editable impersonation disclaimer generator
    ├── routers/
    │   ├── articles.py         # TODO: wire to DB
    │   ├── reports.py          # TODO: auth + moderation queue
    │   └── alerts.py           # TODO: populate via CNCS/ASAE scraper
    └── templates/
        ├── base.html           # shared layout + fixed site-wide disclaimer footer
        ├── home.html
        ├── articles/
        ├── reports/
        └── alerts/
```

---

## 8. What's Still TODO (Next Build Phase)

These are intentionally stubbed with `# TODO` comments in the code:

1. **Database models** (SQLAlchemy): `users`, `reports`, `evidence`, `alerts`, `articles`
   tables, matching the schema discussed earlier (identity kept separate from public content).
2. **Auth**: wire up `fastapi-users` for registration + email verification (already in
   `requirements.txt`).
3. **Moderation panel**: add `sqladmin` (already in `requirements.txt`) so you can
   approve/reject reports and publish articles from a browser, no redeploy needed.
4. **Scraper job**: use `apscheduler` (already in `requirements.txt`) to periodically
   check CNCS and ASAE alert pages and insert new entries into the `alerts` table.
5. **Evidence upload**: file upload endpoint that computes a SHA-256 hash on intake
   and stores it alongside the file for integrity/chain-of-custody purposes.

---

## 9. Moving to Production Later (Hetzner)

When ready to go live:
1. Provision a Hetzner CX22 VPS, install Docker the same way as on the Pi.
2. Point your domain's DNS A record at the VPS IP.
3. Uncomment and edit the production block in `Caddyfile` with your real domain.
4. In GitHub repo Settings -> Secrets, add `VPS_HOST`, `VPS_USER`, `VPS_SSH_KEY`
   (private key with access to the VPS).
5. Merge `dev` into `main` and push — `.github/workflows/deploy-prod.yml` will
   SSH into the VPS and deploy automatically.

---

## 10. Cost Recap

- Raspberry Pi 5 staging: already owned, €0/month running cost (just electricity)
- Hetzner CX22 production VPS: ~€4-5/month
- Domain: ~€1/month amortized
- Database, email verification, object storage: free tiers, €0/month

Total estimated recurring cost once live: roughly €5-6/month.
