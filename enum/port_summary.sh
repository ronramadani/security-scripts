#!/usr/bin/env bash
# Summarize nmap gnmap output into open-port tallies.
set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "usage: $0 <scan.gnmap>" >&2
  exit 1
fi

gnmap="$1"
if [[ ! -f "$gnmap" ]]; then
  echo "missing file: $gnmap" >&2
  exit 1
fi

echo "[*] open ports by service from ${gnmap}"
awk '
  /Ports:/ {
    split($0, parts, "Ports: ")
    n = split(parts[2], ports, ", ")
    for (i = 1; i <= n; i++) {
      split(ports[i], p, "/")
      if (p[2] == "open") {
        svc = (p[5] == "" ? "unknown" : p[5])
        key = p[1] "/" p[3] " " svc
        count[key]++
      }
    }
  }
  END {
    for (k in count) printf "%5d  %s\n", count[k], k
  }
' "$gnmap" | sort -nr
