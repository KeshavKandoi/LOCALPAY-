import contextlib
import io
import stat
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from uuid import UUID

from localpay_cli.cli import Client, CliError, init_env, main, parser


class CliTests(unittest.TestCase):
    def test_init_creates_private_environment_and_preserves_existing_file(self) -> None:
        with (
            tempfile.TemporaryDirectory() as directory,
            contextlib.redirect_stdout(io.StringIO()),
        ):
            path = Path(directory) / ".env"
            init_env(path)
            first = path.read_text()
            self.assertIn("LOCALPAY_ADMIN_TOKEN=", first)
            self.assertEqual(stat.S_IMODE(path.stat().st_mode), 0o600)
            init_env(path)
            self.assertEqual(path.read_text(), first)

    def test_invalid_commands_and_identifiers_are_rejected(self) -> None:
        for command in (["unknown"], ["--project", "bad", "health"], ["test", "run"]):
            with (
                contextlib.redirect_stderr(io.StringIO()),
                self.assertRaises(SystemExit) as exc,
            ):
                parser().parse_args(command)
            self.assertEqual(exc.exception.code, 2)

    def test_non_origin_api_urls_are_rejected(self) -> None:
        for origin in (
            "file:///etc/passwd",
            "https://a:b@localhost",
            "http://localhost/path",
            "https://api.razorpay.com",
        ):
            with self.assertRaises(CliError):
                Client(origin, None)

    def test_project_and_credential_commands_use_operator_routes(self) -> None:
        project = UUID(int=1)
        credential = UUID(int=2)
        projects = "/localpay/admin/v1/projects"
        credentials = f"{projects}/{project}/credentials"
        with patch("localpay_cli.cli.Client", autospec=True) as client:
            client.return_value.json.return_value = {}
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main(["projects", "list"]), 0)
                client.return_value.json.assert_called_once_with(projects)
                client.return_value.json.reset_mock()
                base = ["--project", str(project), "credentials"]
                self.assertEqual(main([*base, "list"]), 0)
                client.return_value.json.assert_called_once_with(credentials)
                client.return_value.json.reset_mock()
                self.assertEqual(main([*base, "rotate", str(credential)]), 0)
                client.return_value.json.assert_called_once_with(
                    f"{credentials}/{credential}/rotate", "POST"
                )
                self.assertEqual(main([*base, "revoke", str(credential)]), 0)
                client.return_value.send.assert_called_once_with(
                    f"{credentials}/{credential}", "DELETE"
                )

    def test_dashboard_profile_is_opt_in_and_included_in_teardown(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            compose = Path(directory) / "compose.yaml"
            compose.touch()
            base = ["--compose-file", str(compose)]
            with patch("localpay_cli.cli.subprocess.run", autospec=True) as run:
                run.return_value.returncode = 0
                for args, expected in (
                    (["up"], ["up", "--build", "--detach", "--wait"]),
                    (
                        ["up", "--dashboard"],
                        [
                            "--profile",
                            "dashboard",
                            "up",
                            "--build",
                            "--detach",
                            "--wait",
                        ],
                    ),
                    (["down"], ["--profile", "dashboard", "down"]),
                ):
                    self.assertEqual(main([*base, *args]), 0)
                    self.assertEqual(
                        run.call_args.args[0],
                        [
                            "docker",
                            "compose",
                            "--file",
                            str(compose.resolve()),
                            *expected,
                        ],
                    )
