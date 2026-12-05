import unittest
from unittest.mock import patch
from bot.main import run_once


class BotTests(unittest.TestCase):
    @patch("bot.main.TARGET_URL", "")
    def test_heartbeat_only_run_succeeds(self):
        self.assertEqual(run_once(), 0)


if __name__ == "__main__":
    unittest.main()
