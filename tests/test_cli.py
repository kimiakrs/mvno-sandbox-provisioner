"""Verifies application behavior"""
import subprocess
from importlib.metadata import version


def run_cli(*args):
    return subprocess.run(
        ["sandboxctl", *args], check=False, capture_output=True, text=True
    )


def test_help():
    result = run_cli("--help")
    assert result.returncode == 0
    assert "Local MVNO" in result.stdout


def test_version():
    result = run_cli("--version")
    assert result.returncode == 0
    assert result.stdout.strip() == "sandboxctl " + version("mvno-sandbox-provisioner")


def test_unknown_command_is_rejected():
    assert run_cli("unknown").returncode == 2
