import csv
import os
import socket
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import monitor


class Tests(unittest.TestCase):
    def test_local_connection(self):
        connect = socket.create_connection
        with socket.socket() as server:
            server.bind(("127.0.0.1", 0))
            server.listen()
            with patch("socket.create_connection", side_effect=lambda addr, timeout:
                       connect(server.getsockname(), timeout)):
                row, ip = monitor.check()
            self.assertEqual(ip, "127.0.0.1")
            self.assertEqual(row[1], "Connected")
            self.assertGreaterEqual(row[2], 0)

    def test_refused(self):
        connect = socket.create_connection
        with socket.socket() as closed:
            closed.bind(("127.0.0.1", 0))
            with patch("socket.create_connection", side_effect=lambda addr, timeout:
                       connect(closed.getsockname(), timeout)):
                self.assertEqual(monitor.check()[0][1], "Connection failed")

    def test_dns(self):
        with patch("socket.create_connection", side_effect=socket.gaierror()):
            self.assertEqual(monitor.check()[0][1:], ["DNS error", ""])

    def test_timeout(self):
        with patch("socket.create_connection", side_effect=TimeoutError()):
            row, ip = monitor.check()
            self.assertIsNone(ip)
            self.assertEqual(row[1], "Timeout")
            self.assertEqual(monitor.summary([row]), ("0/1 connected", "N/A"))

    def test_export(self):
        with tempfile.TemporaryDirectory() as tmp:
            original = Path.cwd()
            try:
                os.chdir(tmp)
                data = [(["t", "Connected", 10], "127.0.0.1"),
                        (["t", "Timeout", ""], None),
                        (["t", "Connected", 30], "127.0.0.1")]
                with patch("monitor.check", side_effect=data):
                    monitor.run(3, 0)
                path = next(Path("reports").glob("*.csv"))
                with path.open() as file:
                    self.assertEqual(len(list(csv.DictReader(file))), 3)
                html = path.with_suffix(".html").read_text(encoding="utf-8")
                self.assertIn("2/3 connected", html)
                self.assertIn("20.0 ms", html)
                self.assertNotIn("127.0.0.1", html + path.read_text())
                self.assertNotIn('http-equiv="refresh"', html)
            finally:
                os.chdir(original)
