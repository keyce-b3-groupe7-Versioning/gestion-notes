import subprocess
import sys


def test_option_version():
    resultat = subprocess.run(
        [sys.executable, "-m", "gestion_notes", "--version"],
        capture_output=True,
        text=True,
    )

    assert resultat.returncode == 0
    assert "1.0.1" in resultat.stdout
