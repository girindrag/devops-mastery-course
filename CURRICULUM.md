# 40-Day DevOps & Infrastructure Curriculum (8 Tracks × 5 Days)

---

## Track 1: Linux Operating System (`lessons/01_linux_os.md`)
- **Day 1 — Filesystem Hierarchy & Navigation**: `/`, `/etc`, `/var`, `/tmp`, `/home`, `pwd`, `ls -la`, `find`.
- **Day 2 — File Viewing, Editing & Redirection**: `cat`, `less`, `head`, `tail -f`, `>`, `>>`, `|`.
- **Day 3 — Users, Groups & Permissions**: `id`, `chmod`, `chown`, `umask`, executable scripts. *Exercise:* `exercises/01_linux_permissions.sh`.
- **Day 4 — Processes, Memory & Logs**: `ps aux`, `top`, `kill`, `lsof`, `/var/log`, `journalctl`.
- **Day 5 — Linux Packages, Services & Real Ubuntu Sandbox**: `apt`, `systemctl`, running real Linux via `docker run --rm -it ubuntu:24.04 bash`.

## Track 2: Networking Basics (`lessons/02_networking.md`)
- **Day 6 — IP Addresses, Subnets & CIDR**: IPv4, `127.0.0.1`, private ranges, `/24` masks, `ifconfig`/`ip`.
- **Day 7 — DNS & Name Resolution**: `/etc/hosts`, `dig`, `nslookup`, A/CNAME/TXT records, TTL.
- **Day 8 — TCP, UDP, Ports & Sockets**: common ports (22, 80, 443, 5432), `nc`, `lsof -iTCP -sTCP:LISTEN`.
- **Day 9 — HTTP, TLS & API Debugging**: `curl -i`, `-v`, headers, status codes, TLS certificates.
- **Day 10 — Track 2 Lab (`exercises/02_net_check.sh`)**: build a host/DNS/port/HTTP diagnostic script.

## Track 3: Bash Scripting (`lessons/03_bash_scripting.md`)
- **Day 11 — Safe Script Boilerplate & Variables**: `#!/usr/bin/env bash`, `set -euo pipefail`, quoting `"$var"`.
- **Day 12 — Conditionals & Exit Codes**: `$?`, `[[ ... ]]`, file checks `-f`/`-d`, `if`/`elif`/`else`.
- **Day 13 — Loops, Arguments & Functions**: `"$@"`, `shift`, `for` loops, `local` variables in functions.
- **Day 14 — Text Filters (`grep`, `awk`, `sed`, `sort`, `uniq`)**: parsing command output cleanly.
- **Day 15 — Track 3 Lab (`exercises/03_bash_backup.sh`)**: build a `--dry-run`-capable archive/backup script.

## Track 4: Git (`lessons/04_git.md`)
- **Day 16 — Snapshots & History**: `git init`, `status`, `add`, `commit`, `log --oneline --graph`.
- **Day 17 — Branching & Merging**: `git switch -c`, fast-forward vs 3-way merge, deleting merged branches.
- **Day 18 — Inspecting & Undoing Safely**: `git diff`, `restore`, `reset --soft`, `revert`.
- **Day 19 — Remotes, Rebasing & Conflicts**: `remote`, `fetch`, `pull --rebase`, resolving conflict markers.
- **Day 20 — Track 4 Lab (`exercises/04_git_lab.sh`)**: scripted Git sandbox lab practicing branches, diffs, and history.

## Track 5: GitHub Actions (`lessons/05_github_actions.md`)
- **Day 21 — Workflow Anatomy**: `.github/workflows/*.yml`, triggers (`push`, `pull_request`, `workflow_dispatch`).
- **Day 22 — Runners, Steps & Marketplace Actions**: `runs-on`, `actions/checkout`, `actions/setup-python`.
- **Day 23 — Caching, Artifacts & Matrix Builds**: testing across OS/Python versions, uploading logs.
- **Day 24 — Secrets, Environments & Security**: `${{ secrets.* }}`, least-privilege `permissions:`, pinning SHAs.
- **Day 25 — Track 5 Lab (`exercises/05_ci_workflow.yml`)**: complete and validate a real CI workflow YAML.

## Track 6: Docker (`lessons/06_docker.md`)
- **Day 26 — Images vs Containers**: `docker pull`, `run`, `ps`, `logs`, `exec -it`, `rm`.
- **Day 27 — Writing Dockerfiles & Layer Caching**: `FROM`, `WORKDIR`, `COPY`, `RUN`, `CMD`, `.dockerignore`.
- **Day 28 — Volumes & Persistent Data**: bind mounts `-v`, named volumes, ephemeral container state.
- **Day 29 — Container Networking & Compose**: user-defined bridge networks, `compose.yaml` multi-container apps.
- **Day 30 — Track 6 Lab (`exercises/06_docker/`)**: build & run a containerized Python health-check app.

## Track 7: Terraform (`lessons/07_terraform.md`)
- **Day 31 — Infrastructure as Code & HCL Basics**: `terraform {}`, `provider`, `resource`, `terraform init`.
- **Day 32 — Variables, Locals & Outputs**: `variable`, `locals`, `output`, `.tfvars`.
- **Day 33 — Plan, Apply, Destroy & State**: reading `terraform plan` diffs, `terraform.tfstate`, drift.
- **Day 34 — Count, `for_each` & Reusable Modules**: DRY infrastructure blocks and module inputs/outputs.
- **Day 35 — Track 7 Lab (`exercises/07_terraform/main.tf`)**: local-provider Terraform lab (zero cloud account needed).

## Track 8: Kubernetes (`lessons/08_kubernetes.md`)
- **Day 36 — Cluster Architecture & Pods**: control plane, kubelet, nodes, `kubectl get/describe/logs`.
- **Day 37 — Deployments & Self-Healing**: ReplicaSets, rolling updates, rollbacks, scaling.
- **Day 38 — Services & Networking**: `ClusterIP`, `NodePort`, `LoadBalancer`, label selectors, CoreDNS.
- **Day 39 — ConfigMaps, Secrets & Probes**: injecting config/env, `readinessProbe`, `livenessProbe`, resource limits.
- **Day 40 — Track 8 Lab (`exercises/08_kubernetes/`)**: complete Deployment + Service manifests and validate locally.
