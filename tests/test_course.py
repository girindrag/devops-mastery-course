"""Verification tests for the DevOps & Infrastructure Mastery course."""

from __future__ import annotations

from pathlib import Path
import py_compile
import subprocess
import unittest

import download_videos
import practice


class DevOpsCourseTests(unittest.TestCase):
    def test_curriculum_has_all_40_days_and_valid_lessons(self) -> None:
        days = practice.parse_curriculum()
        self.assertEqual(sorted(days.keys()), list(range(1, 41)))
        for day_num, entry in days.items():
            lesson = practice.COURSE_ROOT / entry["lesson_file"]
            self.assertTrue(lesson.is_file(), f"Missing lesson for Day {day_num}: {lesson}")

    def test_bash_exercises_syntax_and_sandboxes(self) -> None:
        ex_dir = practice.COURSE_ROOT / "exercises"
        scripts = sorted(ex_dir.glob("*.sh"))
        self.assertEqual(len(scripts), 4)
        for script in scripts:
            subprocess.run(["bash", "-n", str(script)], check=True)

        # Safe sandboxed scripts execute cleanly without external network or side effects.
        subprocess.run(["bash", str(ex_dir / "01_linux_permissions.sh")], check=True, stdout=subprocess.DEVNULL)
        subprocess.run(["bash", str(ex_dir / "04_git_lab.sh")], check=True, stdout=subprocess.DEVNULL)
        subprocess.run(
            ["bash", str(ex_dir / "03_bash_backup.sh"), "--dry-run", str(ex_dir), "/tmp"],
            check=True,
            stdout=subprocess.DEVNULL,
        )

    def test_docker_terraform_k8s_and_ci_templates_present(self) -> None:
        ex_dir = practice.COURSE_ROOT / "exercises"
        expected = [
            ex_dir / "05_ci_workflow.yml",
            ex_dir / "06_docker" / "Dockerfile",
            ex_dir / "06_docker" / "app.py",
            ex_dir / "07_terraform" / "main.tf",
            ex_dir / "08_kubernetes" / "deployment.yaml",
            ex_dir / "08_kubernetes" / "service.yaml",
        ]
        for path in expected:
            self.assertTrue(path.is_file() and path.stat().st_size > 0, f"Missing/empty: {path}")
        py_compile.compile(str(ex_dir / "06_docker" / "app.py"), doraise=True)

    def test_video_downloader_dry_run_and_validation(self) -> None:
        for track in ("linux", "networking", "bash", "git", "github-actions", "docker", "terraform", "kubernetes"):
            out_dir = download_videos.pull_track(track, quality=720, dry_run=True)
            self.assertEqual(out_dir.name, track)
        with self.assertRaises(ValueError):
            download_videos.pull_track("unknown-track", dry_run=True)


if __name__ == "__main__":
    unittest.main()
