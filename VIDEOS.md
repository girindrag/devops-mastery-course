# Video Courses & Offline Downloader Guide

Every track in this 40-day course pairs with verified, full-length free YouTube courses.

## Verified YouTube Courses by Track

| Track | Topic | Recommended Free YouTube Course | Verified URL |
|---|---|---|---|
| `linux` | Linux Operating System | Introduction to Linux – Full Course for Beginners (6h07m) | https://www.youtube.com/watch?v=sWbUDq4S6Y8 |
| `networking` | Networking Basics | Computer Networking Course - Network Engineering (9h24m) | https://www.youtube.com/watch?v=qiQR5rTSshw |
| `bash` | Bash Scripting | Bash Scripting Tutorial for Beginners (48m) | https://www.youtube.com/watch?v=tK9Oc6AEnR4 |
| `git` | Git & GitHub | Complete Git and GitHub Tutorial (1h12m) | https://www.youtube.com/watch?v=apGV9Kg7ics |
| `github-actions` | GitHub Actions | GitHub Actions Tutorial - CI/CD Pipeline with Docker (32m) | https://www.youtube.com/watch?v=R8_veQiYBjI |
| `docker` | Docker | Docker Tutorial for Beginners - Full Course (2h46m) | https://www.youtube.com/watch?v=3c-iBn73dDE |
| `terraform` | Terraform | Terraform Course - Automate AWS Infrastructure (2h21m) | https://www.youtube.com/watch?v=SLB_c_ayRMo |
| `kubernetes` | Kubernetes | Kubernetes Tutorial for Beginners - Full Course (3h37m) | https://www.youtube.com/watch?v=X48VuDVv0do |
| `it-master` | All-in-One IT Fundamentals | IT Fundamentals (Linux, Networking, Git, Cloud - 13h02m) | https://www.youtube.com/watch?v=4m9j6hlbf4g |

## Download Videos Offline into `videos/`

`yt-dlp` and `ffmpeg` are already installed on your Mac. Download any track into `/Users/girindramohan/Developer/devops-mastery-course/videos/` with:

```sh
cd /Users/girindramohan/Developer/devops-mastery-course
python3 download_videos.py list
python3 download_videos.py pull --track bash --quality 720
python3 download_videos.py pull --track github-actions --quality 720
python3 download_videos.py pull --track linux --quality 720
python3 download_videos.py pull --track networking --quality 720
```
