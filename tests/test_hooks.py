import shutil
import subprocess
from pathlib import Path

import pytest

HOOK = Path(__file__).resolve().parents[1] / ".githooks" / "commit-msg"
BASH = shutil.which("bash")


def executer_hook(tmp_path, message):
    fichier_message = tmp_path / "message.txt"
    fichier_message.write_text(message + "\n", encoding="utf-8")

    return subprocess.run(
        [BASH, str(HOOK), str(fichier_message)],
        capture_output=True,
        text=True,
    )


def test_hook_accepte_message_valide(tmp_path):
    resultat = executer_hook(tmp_path, "fix(hooks): corriger le hook")

    assert resultat.returncode == 0


@pytest.mark.parametrize("message", [
    "fix(hooks): wip correction",
    "fix(hooks): WIP correction",
    "fix(hooks): WiP correction",
])
def test_hook_refuse_message_wip(tmp_path, message):
    resultat = executer_hook(tmp_path, message)

    assert resultat.returncode == 1
    assert "commit wip" in resultat.stdout
