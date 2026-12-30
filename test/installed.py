"""Run the installed commands from an unrelated directory with an isolated home and archive."""
import json
import os
import selectors
import subprocess
import sys
import tempfile
from pathlib import Path


def installed_kit():
    """The folder the README names for guides and examples."""
    if sys.platform == "darwin":
        caskroom = subprocess.check_output(["brew", "--caskroom"], text=True).strip()
        kit, = Path(caskroom, "whatsblood").glob("*/WhatsBlood for Mac")
        return kit
    return Path(subprocess.check_output(["brew", "--prefix"], text=True).strip(), "share/doc/wblood")


def check():
    kit = installed_kit()
    for name in ("docs/AGENT.md", "docs/CUSTOMIZATION.md", "docs/PLUGINS.md", "docs/VOICE.md",
                 "cli/README.md", "examples/themes/slate.json"):
        assert (kit / name).is_file(), name

    with tempfile.TemporaryDirectory(prefix="wb-", dir="/tmp") as tmp:
        home, cwd = Path(tmp) / "home", Path(tmp) / "Another directory"
        home.mkdir()
        cwd.mkdir()
        sock = str(Path(tmp) / "run/ipc")
        env = {k: v for k, v in os.environ.items() if not k.startswith("WBLOOD_")}
        env.update(HOME=str(home), WBLOOD_DATA_HOME=str(Path(tmp) / "data"), WBLOOD_SOCKET=sock)

        def request(*args):
            raw = subprocess.check_output(["wblood", *args], cwd=cwd, env=env, timeout=30)
            result = json.loads(raw)
            assert result["ok"]
            return result

        def refused(code, *args):
            p = subprocess.run(["wblood", *args], cwd=cwd, env=env, timeout=30, capture_output=True)
            assert p.returncode == code and not p.stdout, p
            return json.loads(p.stderr)["error"]

        status = request("--once", "status")
        assert status["synthetic"] and status["messages"] == 100_000 and status["chats"] == 64
        assert (Path(tmp) / "data/whatsblood.sqlite").is_file()
        hits = request("--once", "search", "bottom bell", "--limit", "3")["messages"]
        assert [m["id"] for m in hits] == [100_000, 99_996]

        # The export measures the chat, keeps the caller's rules for it and leaves out other chats' rules.
        rules = "## Global\nKeep it short.\n\n## Chat 1\nUse the nickname.\n\n## Chat 2\nStay formal.\n"
        (cwd / "VOICE.md").write_text(rules)
        export = ("voice", "--chat", "1", "--from", "VOICE.md")
        voice = request("--once", *export)
        assert voice["chat"] == 1 and "<!-- wblood:measured:start -->" in voice["markdown"]
        assert "Keep it short." in voice["markdown"] and "Use the nickname." in voice["markdown"]
        assert "Stay formal." not in voice["markdown"]
        assert (cwd / "VOICE.md").read_text() == rules

        # An add-on outside the package gets only the permission and chat each run grants.
        assert request("--once", "plugin", "new", "./my-add-on")["plugin"]["id"] == "my-add-on"
        addon = ("plugin", "run", "./my-add-on", "latest")
        allowed = (*addon, "--allow", "messages", "--chat", "1", "--", "2")
        assert refused(2, "--once", *addon, "--chat", "1") == "permission_required"
        assert refused(2, "--once", *addon, "--allow", "messages") == "scope_required"
        latest = [m["id"] for m in request("--once", "messages", "--chat", "1", "--limit", "2")["messages"]]
        found = request("--once", *allowed)
        assert len(latest) == 2 and [m["id"] for m in found["data"]["messages"]] == latest
        code = cwd / "my-add-on/main.py"
        original = code.read_text()
        code.write_text(original.replace("chat=run.chat()", "chat=2"))
        assert refused(1, "--once", *allowed) == "out_of_scope"
        code.write_text(original)
        example = str(kit / "examples/plugins/catch-up")
        brief = request("--once", "plugin", "run", example, "brief", "--allow", "messages", "--chat", "2")
        assert brief["plugin"] == "catch-up"
        assert request("--once", "status") == status

        server = subprocess.Popen(["wblood-headless"], cwd=cwd, env=env, text=True,
                                  stdout=subprocess.PIPE)
        try:
            with selectors.DefaultSelector() as ready:
                ready.register(server.stdout, selectors.EVENT_READ)
                assert ready.select(timeout=30), "headless session timed out"
            assert server.stdout.readline().strip() == "ready " + sock
            assert request("status") == status
            assert request("messages", "--chat", "1", "--around", "99996")["anchor"] == 99996
            assert request(*export) == voice
            assert request(*allowed) == found
        finally:
            server.terminate()
            try:
                server.wait(timeout=10)
            except subprocess.TimeoutExpired:
                server.kill()
                server.wait()
                raise

        assert not os.path.lexists(sock)
        print("One-shot and headless sessions shared 100,000 sample messages, a writing profile and an add-on.")


if __name__ == "__main__":
    check()
