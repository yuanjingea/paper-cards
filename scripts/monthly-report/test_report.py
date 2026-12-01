#!/usr/bin/env python3
"""report.py 篇数统计的回归测试。

纯本地 unittest：只用构造的假记录调用纯统计函数，
不执行 main()、不调用 send_dingtalk()、不访问网络、不读写真实仓库。

运行：
    python3 -m unittest test_report -v
"""
from __future__ import annotations

import importlib.util
import sys
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("monthly_report", HERE / "report.py")
report = importlib.util.module_from_spec(_spec)
sys.modules["monthly_report"] = report
_spec.loader.exec_module(report)

TZ = timezone(timedelta(hours=8))
DAY1 = datetime(2026, 11, 3, 10, 0, tzinfo=TZ)
DAY2 = datetime(2026, 11, 8, 10, 0, tzinfo=TZ)
DAY3 = datetime(2026, 11, 15, 10, 0, tzinfo=TZ)
START = datetime(2026, 11, 1, 0, 0, tzinfo=TZ)
END = datetime(2026, 12, 1, 0, 0, tzinfo=TZ)

MEMBERS = [
    {"name": "张三", "emails": ["zhang@example.com"]},
    {"name": "李四", "emails": ["li@example.com"]},
]
ZHANG = "zhang@example.com"
LI = "li@example.com"


def rec(email, files, subject="chore: misc", when=DAY1, name="Tester"):
    return {
        "email": email, "name": name, "date": when,
        "subject": subject, "files": files,
    }


def card(slug, category="06-navigation"):
    """一张完整论文卡片的三件套（同一次提交 A）。"""
    base = f"cards/{category}/{slug}"
    return [
        ("A", f"{base}/README.md"),
        ("A", f"{base}/reading-notes.md"),
        ("A", f"{base}/translation.md"),
    ]


def card_dir(slug, category="06-navigation"):
    return f"cards/{category}/{slug}"


class TestPaperCardDirs(unittest.TestCase):
    """卡片目录识别：三件套为准，索引页一律排除。"""

    def test_full_triplet_recognized(self):
        rs = [rec(ZHANG, card("roam"))]
        self.assertEqual(report.paper_card_dirs(rs), {card_dir("roam")})

    def test_triplet_split_across_commits(self):
        base = card_dir("egoswarm", "08-swarm-intelligence")
        rs = [
            rec(ZHANG, [("A", f"{base}/README.md")], when=DAY1),
            rec(ZHANG, [("A", f"{base}/reading-notes.md")], when=DAY2),
        ]
        self.assertEqual(report.paper_card_dirs(rs), {base})

    def test_tier1_index_excluded_even_with_notes(self):
        rs = [rec(ZHANG, [
            ("A", "cards/00-llm/README.md"),
            ("A", "cards/00-llm/reading-notes.md"),
        ])]
        self.assertEqual(report.paper_card_dirs(rs), set())

    def test_subdirection_index_excluded(self):
        rs = [rec(ZHANG, [
            ("A", "cards/01-perception/visual-perception/README.md"),
            ("A", "cards/00-llm/alignment/README.md"),
        ])]
        self.assertEqual(report.paper_card_dirs(rs), set())

    def test_root_and_cards_root_excluded(self):
        rs = [rec(ZHANG, [("A", "README.md"), ("A", "cards/README.md")])]
        self.assertEqual(report.paper_card_dirs(rs), set())

    def test_ragu_ode_mixed_commit_only_two_cards(self):
        """用户点名的提交：一次 A 了 4 个 README，其中 2 个是子方向索引页。"""
        ragu = "cards/11-sim-to-real/vla-adaptation/zero-shot-vla-adaptation-with-retrieved-guidance"
        ode = "cards/14-rl-adaptive-control/action-dynamics/ode-policy-robot-learning-via-action-dynamics-not-actions"
        rs = [rec(ZHANG, [
            ("A", "cards/11-sim-to-real/vla-adaptation/README.md"),
            ("A", f"{ragu}/README.md"),
            ("A", f"{ragu}/reading-notes.md"),
            ("A", "cards/14-rl-adaptive-control/action-dynamics/README.md"),
            ("A", f"{ode}/README.md"),
            ("A", f"{ode}/translation.md"),
        ], subject="feat: add paper cards for RAGu and ODE Policy")]
        dirs = report.paper_card_dirs(rs)
        self.assertEqual(dirs, {ragu, ode})
        self.assertEqual(report.papers_in_record(rs[0], dirs), dirs)


class TestOnlyExistingCards(unittest.TestCase):
    """口径开关：只算「现在仓库里还留着」的卡片，剔除建骨架后删掉的占位目录。"""

    def test_deleted_scaffold_excluded_when_existing_given(self):
        """建骨架时铺的占位目录后来被删掉：传 existing 时不计篇。"""
        rs = [rec(ZHANG, card("scaffold"))]
        # 不传 existing：按全历史新增算（旧行为）
        self.assertEqual(report.paper_card_dirs(rs), {card_dir("scaffold")})
        # 传空 existing：现在一个都不存在，全部剔除
        self.assertEqual(report.paper_card_dirs(rs, existing=set()), set())

    def test_surviving_card_kept(self):
        """README 现在还存在的卡片照常计入。"""
        base = card_dir("roam")
        keep = {f"{base}/README.md", f"{base}/reading-notes.md", f"{base}/translation.md"}
        self.assertEqual(report.paper_card_dirs([rec(ZHANG, card("roam"))], existing=keep), {base})

    def test_only_deleted_one_excluded_among_two(self):
        """一次批量提交里，只有一个目录留下来 → 只算 1 篇。"""
        rs = [rec(ZHANG, card("bert") + card("clip", "01-perception"))]
        keep = {f"{card_dir('clip', '01-perception')}/README.md",
                f"{card_dir('clip', '01-perception')}/translation.md"}
        dirs = report.paper_card_dirs(rs, existing=keep)
        self.assertEqual(dirs, {card_dir("clip", "01-perception")})
        stats, _, _ = report.aggregate(MEMBERS, rs, [], dirs)
        self.assertEqual(stats["张三"]["papers"], 1)

    def test_existing_none_means_no_filter(self):
        """existing=None（配置关掉开关 / 读不到 HEAD）时退回全历史口径。"""
        rs = [rec(ZHANG, card("roam") + card("bert"))]
        self.assertEqual(report.paper_card_dirs(rs, existing=None), {card_dir("roam"), card_dir("bert")})


class TestPapersInRecord(unittest.TestCase):
    def test_only_A_status_counts(self):
        base = card_dir("roam")
        rs = [rec(ZHANG, [
            ("M", f"{base}/README.md"),
            ("D", f"{base}/translation.md"),
        ])]
        self.assertEqual(report.papers_in_record(rs[0], {base}), set())

    def test_modify_index_not_counted(self):
        rs = [rec(ZHANG, [("M", "README.md"), ("M", "cards/01-perception/README.md")],
                  subject="docs: add MEIA paper to main index")]
        self.assertEqual(report.papers_in_record(rs[0], set()), set())

    def test_one_commit_two_cards(self):
        rs = [rec(ZHANG, card("roam") + card("force2act", "05-manipulation"))]
        dirs = report.paper_card_dirs(rs)
        self.assertEqual(len(report.papers_in_record(rs[0], dirs)), 2)


class TestAggregate(unittest.TestCase):
    """篇数统计：不看 commit message，按新增卡片目录数。"""

    def test_three_multi_commits_total_six(self):
        """用户点名的 3 个多篇提交，实际 6 篇，旧口径只算 3 篇。"""
        pairs = [
            ("roam", "06-navigation", "force2act", "05-manipulation"),
            ("egox", "03-embodied-llm", "pear", "02-autonomous-learning"),
            ("ragu", "11-sim-to-real", "ode", "14-rl-adaptive-control"),
        ]
        rs = [
            rec(ZHANG, card(a, ca) + card(b, cb),
                subject=f"feat: add paper cards for {a} and {b}")
            for a, ca, b, cb in pairs
        ]
        dirs = report.paper_card_dirs(rs)
        stats, unmatched, _ = report.aggregate(MEMBERS, rs, [], dirs)
        self.assertEqual(stats["张三"]["papers"], 6)
        self.assertEqual(stats["张三"]["commits"], 3)
        self.assertEqual(stats["李四"]["papers"], 0)
        self.assertEqual(unmatched, {})

    def test_special_wording_does_not_matter(self):
        """措辞不匹配旧正则也能算；改索引的特殊写法不会被误算成新篇。"""
        rs = [
            rec(ZHANG, card("meia", "01-perception"), subject="Add files via upload"),
            rec(ZHANG, [("M", "README.md")],
                subject="docs: add MEIA paper to main index"),
            rec(ZHANG, [("M", "cards/01-perception/README.md")],
                subject="feat:Add new paper entry for cosmos-reason1"),
        ]
        dirs = report.paper_card_dirs(rs)
        stats, _, _ = report.aggregate(MEMBERS, rs, [], dirs)
        self.assertEqual(stats["张三"]["papers"], 1)
        self.assertEqual(stats["张三"]["commits"], 3)

    def test_revert_and_readd_counts_once(self):
        """第二问拍板：Revert 后重新加回，按目录去重仍算 1 篇。"""
        base = card_dir("roam")
        rs = [
            rec(ZHANG, card("roam"), when=DAY1),
            rec(ZHANG, [("D", f"{base}/README.md"),
                        ("D", f"{base}/reading-notes.md"),
                        ("D", f"{base}/translation.md")], when=DAY2),
            rec(ZHANG, card("roam"), when=DAY3),
        ]
        dirs = report.paper_card_dirs(rs)
        stats, _, _ = report.aggregate(MEMBERS, rs, [], dirs)
        self.assertEqual(stats["张三"]["papers"], 1)
        self.assertEqual(stats["张三"]["commits"], 3)

    def test_commit_count_unchanged_for_index_only_commits(self):
        rs = [
            rec(ZHANG, [("M", "README.md")], subject="docs: 更新索引"),
            rec(ZHANG, [("A", "docs/guide.md")], subject="docs: 补文档"),
        ]
        stats, _, _ = report.aggregate(MEMBERS, rs, [], set())
        self.assertEqual(stats["张三"]["commits"], 2)
        self.assertEqual(stats["张三"]["papers"], 0)

    def test_ignore_patterns(self):
        rs = [rec("bot@example.com", card("x"), name="dependabot[bot]")]
        dirs = report.paper_card_dirs(rs)
        stats, _, _ = report.aggregate(MEMBERS, rs, ["dependabot"], dirs)
        self.assertEqual(stats["张三"]["commits"], 0)
        self.assertEqual(stats["张三"]["papers"], 0)

    def test_two_members_separated(self):
        rs = [
            rec(ZHANG, card("roam")),
            rec(LI, card("egoswarm", "08-swarm-intelligence")),
        ]
        dirs = report.paper_card_dirs(rs)
        stats, _, _ = report.aggregate(MEMBERS, rs, [], dirs)
        self.assertEqual(stats["张三"]["papers"], 1)
        self.assertEqual(stats["李四"]["papers"], 1)


class TestCumulativeConsistency(unittest.TestCase):
    def test_cumulative_uses_same_file_based_definition(self):
        rs = [
            rec(ZHANG, card("roam") + card("force2act", "05-manipulation")),
            rec(LI, card("egoswarm", "08-swarm-intelligence")),
            rec(ZHANG, [("M", "README.md")], subject="docs: 改索引"),
        ]
        dirs = report.paper_card_dirs(rs)
        window = report.in_window(rs, START, END)
        stats, unmatched, names = report.aggregate(MEMBERS, window, [], dirs)
        cumulative = report.cumulative_papers(
            MEMBERS, report.before(rs, END), [], dirs)
        self.assertEqual(stats["张三"]["papers"], cumulative["张三"])
        self.assertEqual(stats["李四"]["papers"], cumulative["李四"])
        self.assertEqual(sum(cumulative.values()), 3)

    def test_cumulative_dedup_across_months(self):
        """跨月重复新增同一目录，累计仍算 1 篇。"""
        oct_day = datetime(2026, 10, 8, 10, 0, tzinfo=TZ)
        rs = [
            rec(ZHANG, card("roam"), when=oct_day),
            rec(ZHANG, card("roam"), when=DAY3),
        ]
        dirs = report.paper_card_dirs(rs)
        cumulative = report.cumulative_papers(MEMBERS, rs, [], dirs)
        self.assertEqual(cumulative["张三"], 1)


class TestWindowHelpers(unittest.TestCase):
    def test_in_window_and_before(self):
        rs = [rec(ZHANG, [], when=DAY1), rec(ZHANG, [], when=DAY3)]
        mid = datetime(2026, 11, 10, 0, 0, tzinfo=TZ)
        self.assertEqual(len(report.in_window(rs, mid, END)), 1)
        self.assertEqual(len(report.before(rs, END)), 2)
        self.assertEqual(len(report.before(rs, mid)), 1)


class TestDryRunRedaction(unittest.TestCase):
    """dry-run 打印默认脱敏：Actions 日志公开，不能泄露成员手机号。"""

    def test_mobile_masked(self):
        text = "上月未提交（2 人）\n@13812345678\n@15900001111"
        out = report.redact_mobiles(text)
        self.assertIn("@138****5678", out)
        self.assertIn("@159****1111", out)
        self.assertNotIn("13812345678", out)
        self.assertNotIn("15900001111", out)

    def test_other_numbers_untouched(self):
        text = "统计区间：2026-11-01 ~ 2026-11-30 ｜ 参与统计：16 人 ｜ 提交总数：20 次 ｜ 累计：14 篇"
        self.assertEqual(report.redact_mobiles(text), text)


class TestNoSideEffects(unittest.TestCase):
    def test_stat_and_render_never_call_dingtalk(self):
        """统计 + 渲染整条链路都不会触发推送。"""
        cfg = {
            "members": MEMBERS, "repo_display_name": "paper-cards",
            "title_prefix": "", "msgtype": "text",
            "also_report_submitters": True, "show_cumulative_papers": True,
            "message_footer": "",
        }
        rs = [rec(ZHANG, card("roam"))]
        with patch.object(report, "send_dingtalk") as sender:
            dirs = report.paper_card_dirs(rs)
            window = report.in_window(rs, START, END)
            stats, unmatched, names = report.aggregate(MEMBERS, window, [], dirs)
            cumulative = report.cumulative_papers(
                MEMBERS, report.before(rs, END), [], dirs)
            text = report.render(cfg, START, END, stats, unmatched,
                                 names, 8, cumulative)
            self.assertIn("1 篇", text)
            sender.assert_not_called()


if __name__ == "__main__":
    unittest.main(verbosity=2)
