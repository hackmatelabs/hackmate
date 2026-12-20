import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import virtualbox_media


class NextPathTests(unittest.TestCase):
    def test_uses_requested_macos_name(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = virtualbox_media._next_path(Path(tmp), "macOS Sequoia (15)")
            self.assertEqual(path.name, "HackMate-macOS-Sequoia-15-VirtualBox-Boot.vhd")

    def test_falls_back_to_generic_name(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = virtualbox_media._next_path(Path(tmp), "")
            self.assertEqual(path.name, "HackMate-macOS-VirtualBox-Boot.vhd")

    def test_increments_when_file_already_exists(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            first = virtualbox_media._next_path(folder, "Sequoia")
            first.write_bytes(b"")
            second = virtualbox_media._next_path(folder, "Sequoia")
            self.assertEqual(second.name, "HackMate-Sequoia-VirtualBox-Boot-2.vhd")


class HostSupportTests(unittest.TestCase):
    def test_non_windows_host_reports_clear_error_before_diskpart(self):
        with (
            patch.object(virtualbox_media, "IS_WINDOWS", False),
            patch.object(virtualbox_media.subprocess, "run") as run,
        ):
            with self.assertRaises(RuntimeError) as ctx:
                virtualbox_media.create_boot_vhd(Path("unused"), macos_name="Sequoia")
        self.assertIn("Windows", str(ctx.exception))
        run.assert_not_called()


if __name__ == "__main__":
    unittest.main()
