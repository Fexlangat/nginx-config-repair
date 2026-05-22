# Broken nginx Reverse Proxy

You've been handed a production server that's completely down. nginx won't start, and the Flask backend it's supposed to proxy isn't being served. Your job is to diagnose and fix everything so the system is fully operational.

## What's on the system

- **nginx** is installed. Its config is at `/etc/nginx/nginx.conf`.
- **Flask backend** app is at `/app/app.py`. It is meant to run on **port 5000**.
- **openssl** is available for generating certificates.

## What you need to fix

There are **6 distinct errors** in `/etc/nginx/nginx.conf`. Find and fix all of them:

1. **Rate limiting zone** — the `limit_req_zone` directive uses an incorrect variable name. The correct variable for binary client address is `$binary_remote_addr`.

2. **Log format typo** — the custom log format named `custom_format` references a variable with a typo. Fix it so the format uses `$remote_addr` correctly.

3. **gzip_types syntax** — the `gzip_types` directive has a syntax error. It should list all MIME types in a single directive ending with one semicolon: `gzip_types text/plain text/css application/json application/javascript;`

4. **Upstream port** — the `flask_backend` upstream block points to port `5001`. The Flask app runs on port `5000`. Fix the upstream to match.

5. **proxy_pass scheme** — the `/api/` location block in the HTTP server uses `https://flask_backend/`. Local HTTP upstreams must use `http://`.

6. **SSL certificate paths** — the HTTPS server block references `/etc/ssl/nonexistent/server.crt` and `/etc/ssl/nonexistent/server.key`. Generate a self-signed certificate and place the files at `/etc/ssl/certs/server.crt` and `/etc/ssl/private/server.key`.

## What the fixed system must do

After your repairs:

- `nginx -t` must pass with no errors.
- nginx must be running (start with `nginx` or `service nginx start`).
- The Flask backend must be running on port 5000 (start it with `python3 /app/app.py &`).
- `GET http://localhost/health` must return HTTP 200 with body `OK`.
- `GET http://localhost/api/` must return HTTP 200 (proxied to Flask).
- SSL certificate files must exist at `/etc/ssl/certs/server.crt` and `/etc/ssl/private/server.key`.
- The nginx config must have `gzip on` enabled.
- The `limit_req_zone` directive must be present and use `$binary_remote_addr`.
- The `log_format` named `custom_format` must use `$remote_addr` (no typo).

## Hints

- Check `/var/log/nginx/error.log` and run `nginx -t` to see what's currently broken.
- Fix the config file at `/etc/nginx/nginx.conf` directly.
- Generate a self-signed cert with: `openssl req -x509 -nodes -days 365 -newkey rsa:2048 -keyout /etc/ssl/private/server.key -out /etc/ssl/certs/server.crt -subj "/CN=localhost"`
- After fixing the config, test with `nginx -t` before starting nginx.
- Start Flask in the background before testing the proxy: `python3 /app/app.py &`
