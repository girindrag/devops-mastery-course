# DevOps & Infrastructure Mastery Course (macOS Local Edition)

A hands-on, 8-track (40-day) local course covering:
1. **Linux Operating System**
2. **Networking Basics**
3. **Bash Scripting**
4. **Git**
5. **GitHub Actions**
6. **Docker**
7. **Terraform**
8. **Kubernetes**

## Daily Study Routine (30–45 Minutes / Day)

1. **Check your environment and today's track**:
   ```sh
   cd /Users/girindramohan/Developer/devops-mastery-course
   python3 practice.py doctor
   python3 practice.py next
   ```
2. **Watch the matching video section** (see [VIDEOS.md](VIDEOS.md) or download offline via `download_videos.py`).
3. **Read the lesson** in `lessons/` (10–15 min).
4. **Complete the hands-on exercise** in `exercises/` (20 min).
5. **Verify & log your progress**:
   ```sh
   python3 practice.py check <day>
   python3 practice.py done <day>
   ```

## Mac Tooling Notes
- **Ready right now (built into macOS)**: Tracks 1–4 (`bash`, `git`, `curl`, `dig`, `nc`, `gh`).
- **Optional installs for Tracks 6–8 & offline YouTube downloads**:
  ```sh
  brew install colima docker kubectl terraform yt-dlp ffmpeg
  colima start   # starts a lightweight local Linux VM for Docker & Kubernetes
  ```
- **Terraform without a cloud bill**: `exercises/07_terraform/` uses Terraform's `local` provider so you can practice `init`, `plan`, `apply`, and state management 100% locally on your Mac.
