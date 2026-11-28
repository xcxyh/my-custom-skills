#!/usr/bin/env python3
"""Render a BaoTa Nginx vhost config for a static SPA site."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


DOMAIN_RE = re.compile(r"^[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?(?:\.[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?)+$")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--domain", required=True, help="Site domain, e.g. app.example.com")
    parser.add_argument("--root", required=True, help="Absolute web root, e.g. /www/wwwroot/nano-codin")
    parser.add_argument("--out", required=True, help="Output config path")
    parser.add_argument("--ssl", action="store_true", help="Include HTTPS listener and certificate directives")
    parser.add_argument(
        "--cert-dir",
        default=None,
        help="Certificate directory. Defaults to /www/server/panel/vhost/letsencrypt/<domain>",
    )
    return parser.parse_args()


def validate(domain: str, root: str) -> None:
    if not DOMAIN_RE.match(domain):
        raise SystemExit(f"Invalid domain: {domain}")
    if not root.startswith("/www/wwwroot/"):
        raise SystemExit("Refusing to render config for root outside /www/wwwroot/")
    if any(part in {"", ".", ".."} for part in Path(root).parts[1:]):
        raise SystemExit(f"Invalid root path: {root}")


def render(domain: str, root: str, ssl: bool, cert_dir: str | None) -> str:
    cert_dir = cert_dir or f"/www/server/panel/vhost/letsencrypt/{domain}"
    listen = "    listen 80;\n"
    ssl_block = ""
    if ssl:
        listen += "    listen 443 ssl;\n    listen 443 quic;\n    http2 on;\n"
        ssl_block = f"""
    #SSL-START
    #error_page 404/404.html;
    ssl_certificate    {cert_dir}/fullchain.pem;
    ssl_certificate_key    {cert_dir}/privkey.pem;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers EECDH+CHACHA20:EECDH+CHACHA20-draft:EECDH+AES128:RSA+AES128:EECDH+AES256:RSA+AES256:EECDH+3DES:RSA+3DES:!MD5;
    ssl_prefer_server_ciphers on;
    ssl_session_tickets on;
    ssl_session_cache shared:SSL:10m;
    ssl_session_timeout 10m;
    add_header Strict-Transport-Security "max-age=31536000";
    add_header Alt-Svc 'quic=":443"; h3=":443"; h3-29=":443"; h3-27=":443";h3-25=":443"; h3-T050=":443"; h3-Q050=":443";h3-Q049=":443";h3-Q048=":443"; h3-Q046=":443"; h3-Q043=":443"';
    error_page 497  https://$host$request_uri;
    #SSL-END
"""

    return f"""server
{{
{listen}    server_name {domain};
    index index.html index.htm default.htm default.html;
    root {root};

    #CERT-APPLY-CHECK--START
    location ~ \\.well-known{{
        allow all;
    }}
    #CERT-APPLY-CHECK--END
{ssl_block}
    location / {{
        try_files $uri $uri/ /index.html;
    }}

    location ~ ^/(\\.user.ini|\\.htaccess|\\.git|\\.env|\\.svn|\\.project|LICENSE|README.md)
    {{
        return 404;
    }}

    if ( $uri ~ "^/\\.well-known/.*\\.(php|jsp|py|js|css|lua|ts|go|zip|tar\\.gz|rar|7z|sql|bak)$" ) {{
        return 403;
    }}

    location ~ .*\\.(gif|jpg|jpeg|png|bmp|swf|webp|svg|ico)$
    {{
        expires      30d;
        error_log /dev/null;
        access_log /dev/null;
    }}

    location ~ .*\\.(js|css|woff|woff2|ttf|otf)$
    {{
        expires      12h;
        error_log /dev/null;
        access_log /dev/null;
    }}

    access_log  /www/wwwlogs/{domain}.log;
    error_log  /www/wwwlogs/{domain}.error.log;
}}
"""


def main() -> None:
    args = parse_args()
    validate(args.domain, args.root)
    output = Path(args.out)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(render(args.domain, args.root, args.ssl, args.cert_dir), encoding="utf-8")


if __name__ == "__main__":
    main()
