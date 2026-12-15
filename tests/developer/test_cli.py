import unittest
from unittest.mock import patch

from tinymac_dev import cli


class CliTests(unittest.TestCase):
    @patch("tinymac_dev.cli.remove_environment")
    @patch("builtins.input", return_value="n")
    def test_remove_cancelled_without_calling_backend(self, prompt, remove):
        self.assertEqual(cli.main(["remove", "web-api"]), 0)
        remove.assert_not_called()

    @patch("tinymac_dev.cli.remove_environment", return_value="removed")
    def test_remove_yes_flag_calls_backend(self, remove):
        self.assertEqual(cli.main(["remove", "web-api", "--yes"]), 0)
        remove.assert_called_once_with("web-api")

    @patch("tinymac_dev.cli.create_environment", return_value="created")
    def test_create_dispatches_validated_arguments_to_backend(self, create):
        self.assertEqual(cli.main(["create", "web-api", "--image", "registry.example/dev:45"]), 0)
        create.assert_called_once_with("web-api", "registry.example/dev:45")


if __name__ == "__main__":
    unittest.main()
