#!/usr/bin/env python3
"""Lightweight subdomain HTTP probe for triage during recon."""

from __future__ import annotations

import argparse
import concurrent.futures
import sys
import urllib.error
import urllib.request


def probe(host: str, timeout: float) -> tuple[str, int | None, str]:
    url = host if host.startswith(("http://", "https://")) else f"https://{host}"
    try:
        req = urllib.request.Request(url, method="GET", headers={"User-Agent": "security-scripts/subdomain-probe"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return host, resp.getcode(), resp.geturl()
    except urllib.error.HTTPError as exc:
        return host, exc.code, url
    except Exception as exc:  # noqa: BLE001 - triage tool prints soft failures
        return host, None, f"{type(exc).__name__}: {exc}"


def main() -> int:
    parser = argparse.ArgumentParser(description="Probe hosts for HTTP responses")
    parser.add_argument("-i", "--input", required=True, help="File with one host per line")
    parser.add_argument("-t", "--threads", type=int, default=20)
    parser.add_argument("--timeout", type=float, default=5.0)
    args = parser.parse_args()

    hosts = [line.strip() for line in open(args.input, encoding="utf-8") if line.strip() and not line.startswith("#")]
    if not hosts:
        print("no hosts", file=sys.stderr)
        return 1

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.threads) as pool:
        futures = [pool.submit(probe, host, args.timeout) for host in hosts]
        for fut in concurrent.futures.as_completed(futures):
            host, code, detail = fut.result()
            status = code if code is not None else "ERR"
            print(f"{status}\t{host}\t{detail}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
