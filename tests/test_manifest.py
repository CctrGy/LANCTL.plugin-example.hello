import json
from pathlib import Path

from lanctl.core.plugins.isolated_runtime import IsolatedPluginRuntime
from lanctl.core.plugins.models import PluginManifest


def test_manifest_and_entry_point():
    root = Path(__file__).resolve().parents[1] / "plugin"
    manifest = PluginManifest.from_dict(json.loads((root / "plugin.info").read_text("utf-8")))
    assert (root / manifest.entry_point).is_file()
    assert manifest.author


def test_real_isolated_runtime_activation():
    entry = Path(__file__).resolve().parents[1] / "plugin/main.exec"
    runtime = IsolatedPluginRuntime("lanctl.example.hello", entry)
    try:
        runtime.start()
        assert runtime.pid
    finally:
        runtime.stop()
