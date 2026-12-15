import subprocess
import unittest
from unittest.mock import patch

from tinymac_dev.backend import (
    DeveloperEnvironmentError,
    create_environment,
    environment_status,
    remove_environment,
    validate_image,
    validate_name,
)


class BackendTests(unittest.TestCase):
    def test_validates_environment_names(self):
        self.assertEqual(validate_name("python_45.dev"), "python_45.dev")
        for value in ("", "../escape", "-bad", "has space", "x" * 64):
            with self.subTest(value=value), self.assertRaises(DeveloperEnvironmentError):
                validate_name(value)

    def test_validates_image_reference(self):
        self.assertEqual(validate_image("registry.example/dev:45"), "registry.example/dev:45")
        for value in ("-option", "registry/../other", "image;touch /tmp/pwned", "bad image"):
            with self.subTest(value=value), self.assertRaises(DeveloperEnvironmentError):
                validate_image(value)

    @patch("tinymac_dev.backend.require_tool")
    def test_create_uses_fixed_argv_and_never_a_shell(self, require_tool):
        calls = []

        def runner(args, **kwargs):
            calls.append((args, kwargs))
            return subprocess.CompletedProcess(args, 0, stdout="created\n", stderr="")

        output = create_environment("web-api", "registry.example/dev:45", runner)
        self.assertEqual(output, "created")
        self.assertEqual(calls[0][0], ["toolbox", "create", "--container", "web-api", "--image", "registry.example/dev:45"])
        self.assertNotIn("shell", calls[0][1])
        self.assertEqual(require_tool.call_count, 2)

    @patch("tinymac_dev.backend.require_tool")
    def test_status_uses_podman_inspect(self, require_tool):
        def runner(args, **kwargs):
            self.assertEqual(args, ["podman", "inspect", "--format", "{{.State.Status}}", "web-api"])
            return subprocess.CompletedProcess(args, 0, stdout="running\n", stderr="")

        self.assertEqual(environment_status("web-api", runner), "running")
        require_tool.assert_called_once_with("podman")

    @patch("tinymac_dev.backend.require_tool")
    def test_remove_uses_toolbox_rm_force(self, require_tool):
        def runner(args, **kwargs):
            self.assertEqual(args, ["toolbox", "rm", "--force", "web-api"])
            return subprocess.CompletedProcess(args, 0, stdout="removed\n", stderr="")

        self.assertEqual(remove_environment("web-api", runner), "removed")
        self.assertEqual(require_tool.call_count, 2)


if __name__ == "__main__":
    unittest.main()
