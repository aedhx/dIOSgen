"""dIOSgen: a backup can be previewed before it is restored (patches/zz-backup-preview.patch)."""

import tempfile
import unittest
from pathlib import Path

from ios_homescreen.snapshots import make_backup, make_read
from ios_homescreen.state import save_plist
from ios_homescreen.ui.session import NoRead, Session, Settings


def app(ident):
    return {"bundleIdentifier": ident, "displayIdentifier": ident, "displayName": ident.split(".")[-1]}


class BackupPreview(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        (root / "backups").mkdir()
        state = [[app("com.example.dock")], [app("com.example.one")]]
        save_plist(root / "backups" / "backup-20261216-000000-000000.plist", make_backup(state))
        self.session = Session(Settings(data_dir=root, backup_dir=root / "backups", demo=True))
        self.read = make_read(state, {"com.example.one": {"name": "One", "type": "User"}})

    def test_the_preview_describes_the_backup_layout(self):
        self.session.read = self.read
        view = self.session.backup_view("backup-20261216-000000-000000.plist")
        self.assertEqual([i["id"] for i in view["dock"]], ["com.example.dock"])
        self.assertEqual([i["id"] for i in view["pages"][0]["items"]], ["com.example.one"])

    def test_nothing_is_previewed_before_a_read(self):
        with self.assertRaises(NoRead):
            self.session.backup_view("backup-20261216-000000-000000.plist")


if __name__ == "__main__":
    unittest.main()
