# security-scripts

Python and Bash automation for recon, enumeration, and vulnerability analysis.

## Tools

| Path | Description |
|------|-------------|
| `recon/subdomain_probe.py` | Concurrent HTTP probe for host lists |
| `enum/port_summary.sh` | Summarize open ports/services from nmap `.gnmap` |

## Usage

```bash
python3 recon/subdomain_probe.py -i hosts.txt -t 30
bash enum/port_summary.sh scan.gnmap
```

## Languages

`Python` · `Bash`
