---
name: deploy-aliyun-bt-static-site
description: Deploy local static frontend projects, especially Vite/React apps, to the user's Aliyun ECS server running BaoTa-managed Nginx. Use when the user asks to deploy a frontend to a example.com subdomain, configure a second-level domain, upload dist files, add an Nginx vhost, request a Let's Encrypt certificate through BaoTa ACME, or repeat the static frontend deployment flow.
---

# Deploy Aliyun BT Static Site

Use this skill to deploy a local static frontend to the user's Aliyun ECS/BaoTa Nginx host as an independent subdomain with HTTPS.

## Known Deployment Profile

Default profile from the working deployments on 2026-07-03:

- SSH target: `root@<SERVER_IP>`
- SSH key: `<SSH_KEY_PATH>`
- Nginx vhost directory: `/www/server/panel/vhost/nginx`
- Web root base: `/www/wwwroot`
- BaoTa ACME command: `cd /www/server/panel; /www/server/panel/pyenv/bin/python3 /www/server/panel/class/acme_v2.py --domain <domain> --type http --path <webroot>`
- Certificate directory after issuance: `/www/server/panel/vhost/letsencrypt/<domain>/`

Do not read, print, or copy private key contents. It is acceptable to use the key path with `ssh`, `scp`, and `rsync`.

## Workflow

1. Identify the frontend directory.
   - Prefer the directory containing the relevant `package.json`, `vite.config.*`, and `index.html`.
   - If the repo contains both backend and frontend code, deploy only the requested frontend subdirectory.
   - Check `AGENTS.md` in the target repo before building.

2. Inspect before changing.
   - Read `package.json` scripts and Vite config.
   - Check `git status --short`; never revert user changes.
   - Confirm the target domain, for example `app.example.com`.
   - Check DNS from the server: `getent ahosts <domain>` should resolve to `<SERVER_IP>`.

3. Build locally.
   - Run the project's build script, usually `npm run build`, in the frontend directory.
   - If dependencies are missing, use the package manager implied by the lockfile and ask for network approval when needed.
   - Confirm the output directory, usually `dist/`.

4. Inspect the server safely.
   - Confirm Nginx is BaoTa-managed: `/www/server/nginx/sbin/nginx -c /www/server/nginx/conf/nginx.conf`.
   - Check for existing conflicts:
     - `/www/server/panel/vhost/nginx/*<site>*`
     - `/www/wwwroot/<site>`
     - `nginx -T | grep -n "<domain>"`
   - If a site already exists, back up its config before replacing it.

5. Upload the site.
   - Use a slug from the subdomain for the webroot, such as `/www/wwwroot/nano-codin`.
   - Create the root and set ownership to `www:www`.
   - Upload with `rsync -az --delete -e 'ssh -i <key> -o BatchMode=yes' <dist>/ root@<SERVER_IP>:<webroot>/`.
   - Run `chown -R www:www <webroot>` after upload because local UID/GID can be preserved.

6. Create an HTTP Nginx vhost.
   - Use `scripts/render_bt_nginx_vhost.py` from this skill to render the vhost config.
   - Upload it to `/www/server/panel/vhost/nginx/<domain>.conf`.
   - Run `nginx -t` before `systemctl reload nginx`.
   - Verify HTTP with `curl -I http://<domain>/`.

7. Issue the certificate with BaoTa ACME.
   - Use HTTP-01 after HTTP is serving the correct static site:
     `cd /www/server/panel; /www/server/panel/pyenv/bin/python3 /www/server/panel/class/acme_v2.py --domain <domain> --type http --path <webroot>`
   - A successful run prints a certificate save path under `vhost/letsencrypt/<domain>/` and an expiration time.

8. Enable HTTPS.
   - Re-render the vhost config with `--ssl`.
   - Back up the current remote vhost: `cp <conf> <conf>.bak-$(date +%Y%m%d%H%M%S)`.
   - Upload the HTTPS config, run `nginx -t`, then reload.
   - Verify the certificate:
     `echo | openssl s_client -connect 127.0.0.1:443 -servername <domain> 2>/dev/null | openssl x509 -noout -subject -issuer -dates -ext subjectAltName`

9. Final checks.
   - Check `https://<domain>/` returns `200`.
   - Check the hashed JS/CSS asset from `dist/index.html` returns `200`.
   - Recheck existing sites, at least `https://example.com/` and recently deployed subdomains.
   - Confirm renewal config contains the domain: `grep -q "<domain>" /www/server/panel/config/letsencrypt_v2.json`.

## Vhost Generator

Generate HTTP-only config:

```bash
python scripts/render_bt_nginx_vhost.py \
  --domain app.example.com \
  --root /www/wwwroot/nano-codin \
  --out /private/tmp/app.example.com.conf
```

Generate HTTPS config after ACME succeeds:

```bash
python scripts/render_bt_nginx_vhost.py \
  --domain app.example.com \
  --root /www/wwwroot/nano-codin \
  --ssl \
  --out /private/tmp/app.example.com.conf
```

The generated config is for static SPA-style frontends and uses `try_files $uri $uri/ /index.html;`.

## Operational Rules

- Use escalated shell approval for SSH, SCP, rsync, and local builds outside the current writable workspace.
- Never use destructive commands such as `rm` on the server for this workflow; use `rsync --delete` only for the selected site webroot after confirming the target path.
- Always back up an existing vhost config before replacing it.
- Always run `nginx -t` before reload.
- Do not modify the blog vhost unless the user explicitly asks.
- If DNS does not resolve to `<SERVER_IP>`, stop and ask the user to add or fix the A record before ACME.
