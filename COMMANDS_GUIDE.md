# Master Practice & GitHub Commands Guide

Single-file command reference for **Python Mastery**, **DevOps Mastery**, **Antigravity Local SDK**, and **Git/GitHub** (all `.mp4` videos remain local and ignored by Git).

## 1. Python Mastery Course (/Users/girindramohan/Developer/python-mastery-course)
*Repo: https://github.com/girindrag/python-mastery-course*

### Day 0 — Absolute Beginner Warmup (Zero Experience Needed)
```sh
cd /Users/girindramohan/Developer/python-mastery-course
python3 practice.py start
python3 exercises/day00_hello.py
less CHEATSHEET.md
less lessons/phase0_start_here.md
```

### Daily Practice Loop (Days 1-30)
```sh
python3 practice.py status          # Progress bar & daily streak
python3 practice.py next            # Next pending day & lesson path
python3 practice.py day 1           # Inspect a specific day (1..30)
python3 practice.py check 1         # Run Day 1 automated test
python3 practice.py check           # Run all exercise tests
python3 practice.py done 1          # Mark Day 1 complete
```

### Verify Course Integrity & Watch Downloaded CS50P Videos (Weeks 0-9)
```sh
python3 -m unittest tests/test_course.py -v
python3 download_videos.py list
open videos/cs50p_week00_functions_variables_720p.mp4
# Pull another quality if needed (already have 720p Weeks 0-9):
python3 download_videos.py pull --week 0 --quality 360p --dry-run
```

## 2. DevOps & Infrastructure Course (/Users/girindramohan/Developer/devops-mastery-course)
*Repo: https://github.com/girindramohan/devops-mastery-course*

### Daily Practice Loop & Tool Doctor (Days 1-40)
```sh
cd /Users/girindramohan/Developer/devops-mastery-course
python3 practice.py doctor          # Verify bash, git, docker, kubectl, terraform, yt-dlp
python3 practice.py status          # Progress bar & streak
python3 practice.py next            # Next pending day
python3 practice.py check           # Check bash syntax & run course tests
python3 practice.py done 1          # Mark Day 1 complete
```

### Tracks 1-4 Labs (Linux, Networking, Bash, Git — Ready Immediately)
```sh
bash exercises/01_linux_permissions.sh
bash exercises/02_net_check.sh 127.0.0.1 11434
bash exercises/03_bash_backup.sh --dry-run ./exercises /tmp
bash exercises/04_git_lab.sh
dig +short google.com A && lsof -nP -iTCP -sTCP:LISTEN
```

### Track 6 & 8 — Colima, Docker & Kubernetes Local Labs
```sh
colima start                        # Start local Linux VM + Docker
docker build -t devops-health:1.0 exercises/06_docker
docker run --rm -d --name health -p 8080:8080 devops-health:1.0
curl -s http://127.0.0.1:8080/healthz
docker stop health
colima start --kubernetes           # Enable local Kubernetes cluster
kubectl apply -f exercises/08_kubernetes/
kubectl get pods -o wide && kubectl get svc
kubectl delete -f exercises/08_kubernetes/
colima stop                         # Stop VM to free RAM/battery
```

### Track 7 — Zero-Cost Local Terraform Lab
```sh
cd /Users/girindramohan/Developer/devops-mastery-course/exercises/07_terraform
terraform init
terraform plan
terraform apply -auto-approve
terraform destroy -auto-approve
```

### Offline DevOps Videos (All 9 Tracks Downloaded in videos/)
```sh
cd /Users/girindramohan/Developer/devops-mastery-course
python3 download_videos.py list
open "videos/linux/"*.mp4
open "videos/bash/"*.mp4
# Pull any custom YouTube URL later:
python3 download_videos.py pull --track terraform --url <URL> --quality 720
```

## 3. Antigravity Local SDK Toolkit (/Users/girindramohan/Developer/antigravity-local)
*Programmatic AI agent CLI, Ollama/Gemini integration & automated audits*

### Setup, Doctor & Automated Tests
```sh
cd /Users/girindramohan/Developer/antigravity-local
./bin/ag-local doctor
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python examples/agent_audit_example.py --demo
```

### Enable a Backend (Choose Gemini API Key OR Local Ollama)
```sh
# Option A — Gemini API:
cp .env.example .env   # then add GEMINI_API_KEY=...
# Option B — Offline Local Ollama:
bash /Users/girindramohan/Developer/mac-setup/local-ai.sh start
./bin/ag-local doctor
```

### Use Antigravity CLI to Review & Audit Your Practice Code
```sh
./bin/ag-local ask -w /Users/girindramohan/Developer/python-mastery-course "Explain day01_basics.py"
./bin/ag-local review -w /Users/girindramohan/Developer/python-mastery-course
./bin/ag-local audit -w /Users/girindramohan/Developer/devops-mastery-course
./bin/ag-local chat -w /Users/girindramohan/Developer/python-mastery-course
```

## 4. Check Status & Push Updates to GitHub (Never Push Videos)
*Both course repos ignore videos/, .mp4/.mkv/.webm/.part, .progress.json, and .DS_Store.*

### Daily Check & Push Workflow (Run Inside Either Course Folder)
```sh
git status --short                  # Confirm NO .mp4 or video files appear!
python3 practice.py check           # Run tests before committing
git add -A
git status --short                  # Double-check staged files
git commit -m "Complete Day N exercises"
git push origin main
```

### Verify Remote Repositories & Pull Latest Changes
```sh
gh repo view girindrag/python-mastery-course
gh repo view girindrag/devops-mastery-course
git pull --rebase origin main
```
