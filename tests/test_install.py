"""Installer contract for GitHub release lookups."""

from __future__ import annotations

import os
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
INSTALL = ROOT / "tools" / "install.sh"

FAKE_CURL = r"""#!/usr/bin/env bash
printf '%s\n' "$@" >> "$CURL_LOG"
for arg in "$@"; do
  case "$arg" in
    https://api.github.com/*) is_release_api=1 ;;
  esac
done
if [ "${is_release_api:-0}" != 1 ]; then
  echo 'stop after release lookup' >&2
  exit 22
fi
if [ "${CURL_MODE:-}" = http_403 ]; then
  echo 'curl: (22) The requested URL returned error: 403' >&2
  exit 22
fi
printf '{"tag_name":"v9.9.9"}\n'
"""


class InstallTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        fake_bin = self.root / "bin"
        fake_bin.mkdir()
        curl = fake_bin / "curl"
        curl.write_text(FAKE_CURL)
        curl.chmod(0o755)
        self.curl_log = self.root / "curl-args"
        self.env = os.environ.copy()
        self.env.update({
            "PATH": str(fake_bin) + os.pathsep + self.env["PATH"],
            "BENCH_TOOLS_DIR": str(self.root / "tools"),
            "CURL_LOG": str(self.curl_log),
        })
        self.env.pop("GITHUB_TOKEN", None)

    def install(self, *, token: str | None = None, mode: str = "success"):
        if token is not None:
            self.env["GITHUB_TOKEN"] = token
        self.env["CURL_MODE"] = mode
        return subprocess.run(
            [str(INSTALL), "--latest"], cwd=ROOT, env=self.env,
            capture_output=True, text=True, check=False,
        )

    def test_latest_release_lookup_uses_github_token_without_printing_it(self):
        result = self.install(token="test-token")
        self.assertIn("[+] phpstan 9.9.9", result.stdout)
        arguments = self.curl_log.read_text().splitlines()
        self.assertIn("Authorization: Bearer test-token", arguments)
        self.assertNotIn("test-token", result.stdout)
        self.assertNotIn("test-token", result.stderr)

    def test_latest_release_lookup_remains_anonymous_without_token(self):
        result = self.install()
        self.assertIn("[+] phpstan 9.9.9", result.stdout)
        arguments = self.curl_log.read_text().splitlines()
        self.assertFalse(any(arg.startswith("Authorization:") for arg in arguments))

    def test_http_error_does_not_fall_through_to_json_decoding(self):
        result = self.install(mode="http_403")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("403", result.stderr)
        self.assertIn("failed to resolve latest release for phpstan/phpstan", result.stderr)
        self.assertNotIn("JSONDecodeError", result.stderr)


if __name__ == "__main__":
    unittest.main()
