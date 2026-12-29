"""Run the installed commands from an unrelated directory with an isolated archive."""
import json
import os
import selectors
import subprocess
import tempfile
from pathlib import Path


def check():
    with tempfile.TemporaryDirectory(prefix="wb-", dir="/tmp") as tmp:
        cwd = Path(tmp) / "Another directory"
        cwd.mkdir()
        sock = str(Path(tmp) / "run/ipc")
        env = dict(os.environ, FIO_DATA_HOME=str(Path(tmp) / "data"), FIO_SOCKET=sock)

        def request(*args):
            raw = subprocess.check_output(["wblood", *args], cwd=cwd, env=env, timeout=30)
            result = json.loads(raw)
            assert result["ok"]
            return result

        status = request("--once", "status")
        assert status["synthetic"] and status["messages"] == 100_000 and status["chats"] == 64
        assert len(request("--once", "search", "bottom bell", "--limit", "3")["messages"]) == 2

        server = subprocess.Popen(["wblood-headless"], cwd=cwd, env=env, text=True,
                                  stdout=subprocess.PIPE)
        try:
            with selectors.DefaultSelector() as ready:
                ready.register(server.stdout, selectors.EVENT_READ)
                assert ready.select(timeout=30), "headless session timed out"
            assert server.stdout.readline().strip() == "ready " + sock
            assert request("status") == status
            assert request("messages", "--chat", "1", "--around", "99996")["anchor"] == 99996
        finally:
            server.terminate()
            try:
                server.wait(timeout=10)
            except subprocess.TimeoutExpired:
                server.kill()
                server.wait()
                raise

        assert not os.path.lexists(sock)
        print("One-shot and headless sessions shared 100,000 sample messages.")


if __name__ == "__main__":
    check()
