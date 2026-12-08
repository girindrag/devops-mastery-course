# Track 1: Linux Operating System (Days 1–5)

macOS is Unix-based, so 90% of Linux shell commands work directly in your Mac Terminal. For Linux-specific tools (`/proc`, `apt`, `systemctl`), spin up an Ubuntu container once Docker is installed:
```sh
docker run --rm -it ubuntu:24.04 bash
```

## Key Folders (FHS)
- `/` — root of the entire filesystem
- `/etc` — system configuration files
- `/var/log` — log files
- `/tmp` — temporary files (cleared on reboot)
- `/usr/bin` / `/opt` — installed programs

## Permissions (`r=4, w=2, x=1`)
```sh
ls -la myscript.sh          # e.g. -rwxr-xr-x (755)
chmod 755 myscript.sh       # owner: rwx, group: r-x, others: r-x
chmod 600 ~/.ssh/id_ed25519 # private keys: owner read/write only
```

## Processes & Logs
```sh
ps aux | grep python
lsof -iTCP -sTCP:LISTEN     # see which program owns a listening port
kill -15 <PID>              # graceful stop (SIGTERM)
```
