"""Kiểm lệnh create của tools/cvat_task.py trên CVAT giả (không gọi mạng)."""
import contextlib
import importlib.util
import io
import tempfile
import unittest
from pathlib import Path
from unittest import mock

spec = importlib.util.spec_from_file_location("cvat_task", Path(__file__).resolve().parents[1] / "tools" / "cvat_task.py")
ct = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ct)


class FakeCvat(ct.Cvat):
    def __init__(self):
        self.base, self.tasks, self.last_id, self.deleted, self.uploads = "http://x", {}, 0, [], []

    def project(self):
        return 7

    def add(self, name, size=0, project_id=7):
        self.last_id += 1
        self.tasks[self.last_id] = {"id": self.last_id, "name": name, "project_id": project_id, "size": size}
        return self.tasks[self.last_id]

    def call(self, method, path, query=None, body=None, **kw):
        if path == "/api/tasks":
            if method == "POST":
                return dict(self.add(body["name"]))
            return {"results": [dict(t) for t in self.tasks.values() if t["name"] == query["name"]]}
        if path == "/api/jobs":
            return {"results": [{"id": 1}]}
        task_id = int(path.split("/")[3])
        if method == "DELETE":
            self.deleted.append(self.tasks.pop(task_id))
        elif path.endswith("/data/"):
            self.uploads.append(task_id)
            self.tasks[task_id]["size"] = 50
        else:
            return {"size": self.tasks[task_id]["size"], "frames": [{"width": 1280}]}
        return {}


class CreateTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.clips = Path(tmp.name)
        self.api = FakeCvat()
        for target, value in (("CLIPS_DIR", self.clips), ("ROOT", self.clips), ("Cvat", lambda: self.api)):
            patcher = mock.patch.object(ct, target, value)
            patcher.start()
            self.addCleanup(patcher.stop)

    def video(self, *clips):
        for clip in clips:
            (self.clips / f"{clip}.mp4").write_bytes(b"video")

    def create(self, member):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = ct.cmd_create(member)
        return code, out.getvalue()

    def names(self):
        return sorted(t["name"] for t in self.api.tasks.values())

    def test_partial_then_rerun_without_duplicates(self):
        self.video("clip_158")
        code, out = self.create("m3")
        self.assertEqual((code, self.names()), (0, ["NHOM47_clip_158_m3"]))
        self.assertIn("Clip còn thiếu trên máy: clip_086, clip_174", out)
        self.video("clip_086", "clip_174")
        self.assertEqual(self.create("m3")[0], 0)
        before = {i: dict(t) for i, t in self.api.tasks.items()}
        self.assertEqual(self.create("m3")[0], 0)
        self.assertEqual(self.api.tasks, before)
        self.assertEqual(len(self.names()), 3)
        self.assertEqual(len(self.api.uploads), 3)
        overlap = [i for i, t in before.items() if t["name"] == "NHOM47_clip_086_m3"]
        self.assertEqual(overlap[0] % 10, 3)
        self.assertTrue(all(t["size"] == 0 for t in self.api.deleted))

    def test_existing_task_kept_when_video_removed(self):
        self.api.add("NHOM47_clip_086_m1", size=50)
        self.video("clip_004")
        code, out = self.create("m1")
        self.assertEqual((code, self.api.deleted, len(self.api.uploads)), (0, [], 1))
        self.assertIn("đã có, giữ nguyên", out)

    def test_bad_existing_tasks_reported_not_touched(self):
        self.api.last_id = 4
        self.api.add("NHOM47_clip_086_m1", size=50)  # ID 5, sai đuôi
        self.api.add("NHOM47_clip_004_m1", size=50, project_id=99)  # ngoài project
        self.video("clip_086", "clip_004")
        code, _ = self.create("m1")
        self.assertEqual((code, len(self.api.tasks), self.api.deleted, self.api.uploads), (1, 2, [], []))

    def test_wrong_frame_count_kept_and_others_continue(self):
        self.api.add("NHOM47_clip_086_m1", size=30)
        self.video("clip_086", "clip_004")
        code, _ = self.create("m1")
        self.assertEqual((code, self.api.deleted, len(self.api.tasks)), (1, [], 2))

    def test_no_video_makes_no_cvat_call(self):
        with mock.patch.object(ct, "Cvat", side_effect=AssertionError("không được gọi")):
            with self.assertRaises(SystemExit):
                ct.cmd_create("m2")


if __name__ == "__main__":
    unittest.main()
