#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""微信号字段验收：capture 写入、backfill 回填、幂等。"""
from __future__ import annotations
import json, os, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
CLI = SKILL / "scripts" / "customer_library.py"
BACKFILL = SKILL / "scripts" / "backfill_wechat_id.py"


def run(script, *args):
    env = dict(os.environ); env["PYTHONIOENCODING"] = "utf-8"
    return subprocess.run([sys.executable, str(script), *args], capture_output=True,
                          text=True, encoding="utf-8", errors="replace", env=env)


class TestWechatId(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="wxid-"))
        self.base = self.tmp / "vault"
        run(CLI, "init", "--base", str(self.base))

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_capture_writes_wechat_id(self):
        r = run(CLI, "capture", "--base", str(self.base), "--apply", "--json",
                "--text", "李四，微信 wxid_li001，杭州，想了解重疾")
        self.assertEqual(r.returncode, 0, r.stderr)
        profile = self.base / "01-客户档案" / "李四.md"
        self.assertTrue(profile.exists())
        self.assertIn("wechat_id: wxid_li001", profile.read_text(encoding="utf-8"))

    def test_backfill_from_alias(self):
        profile = self.base / "01-客户档案" / "张三.md"
        profile.write_text(
            "---\ntype: customer_profile\ncustomer_id: CUST-0001\ndisplay_name: 张三\n"
            "aliases: [\"微信：wxid_zhang001\"]\nstatus: active\n---\n\n# 张三\n", encoding="utf-8")
        preview = run(BACKFILL, "--base", str(self.base), "--json")
        self.assertEqual(preview.returncode, 0, preview.stderr)
        self.assertEqual(json.loads(preview.stdout)["summary"]["filled"], 1)
        self.assertNotIn("wechat_id:", profile.read_text(encoding="utf-8"))

        applied = run(BACKFILL, "--base", str(self.base), "--apply", "--json")
        self.assertEqual(json.loads(applied.stdout)["summary"]["filled"], 1)
        self.assertIn("wechat_id: wxid_zhang001", profile.read_text(encoding="utf-8"))

        again = run(BACKFILL, "--base", str(self.base), "--apply", "--json")
        self.assertEqual(json.loads(again.stdout)["summary"]["filled"], 0)
        self.assertEqual(json.loads(again.stdout)["summary"]["skipped"], 1)


if __name__ == "__main__":
    unittest.main()
