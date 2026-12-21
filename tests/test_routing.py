"""Plain-English messages must reach the right skill and the right rules.

Run: python3 -m unittest discover tests
"""
import pathlib
import json
import os
import re
import shutil
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import rule_loader  # noqa: E402
import skill_router  # noqa: E402


def first_skill(text):
    hits = skill_router.route(text)
    return hits[0][0] if hits else None


class SkillRouter(unittest.TestCase):
    CASES = {
        "set up": "setup",
        "where do I start": "setup",
        "is my goal realistic": "goal-maths",
        "how many deals do we need": "goal-maths",
        "work it backwards": "goal-maths",
        "check this": "check",
        "can you double check my homepage": "check",
        "is this clear": "check",
        "are we ready for the gulf": "go-abroad",
        "are we ready to go abroad": "go-abroad",
        "should we expand to another country": "go-abroad",
        "can we sell in Germany": "go-abroad",
        "are we ready for Brazil?": "go-abroad",
        "ready to launch in Japan": "go-abroad",
        "open the UK page": None,
        "go to the global settings": None,
        "internationalisation, where are we": "go-abroad",
        "open the new marketing page": None,
        "let's go to the next step": None,
        "should we launch in the UAE": "go-abroad",
        "can we go to Belgium?": "go-abroad",
        "can we sell our product in France?": "go-abroad",
        "i don\u2019t know where to start": "setup",
        "is our goal of 20 customers realistic?": "goal-maths",
        "is 10 clients this year realistic?": "goal-maths",
        "how many sales do I need a month?": "goal-maths",
        "is my homepage good?": "check",
        "is my LinkedIn clear?": "check",
        "is our homepage header clear?": "check",
        "should we open an office in Dubai": "go-abroad",
        "I set up a meeting with Ali tomorrow": None,
        "I'll check my email later": None,
        "let's break it into two steps": None,
        "is this good weather": None,
        "we already sell in Germany": None,
        "thinking of expanding to Dubai": "go-abroad",
        "we lost the deal, postpone it": None,
        "expand to Dubai next year": "go-abroad",
        "the file is in /tmp, is it clear": "check",
        "see you at the check-in desk": None,
    }

    def test_messages_reach_the_right_skill(self):
        for text, want in self.CASES.items():
            with self.subTest(text=text):
                self.assertEqual(first_skill(text), want)

    def test_short_answers_route_nowhere(self):
        for text in ["yes", "ok", "thanks", "no"]:
            with self.subTest(text=text):
                self.assertEqual(skill_router.route(text), [])

    def test_a_named_skill_is_left_alone(self):
        self.assertEqual(skill_router.route("run /check on this"), [])

    def test_every_skill_in_words_exists(self):
        have = skill_router.descriptions()
        for name in skill_router.WORDS:
            with self.subTest(skill=name):
                self.assertIn(name, have)


class Skills(unittest.TestCase):
    def test_every_skill_has_name_and_description(self):
        files = sorted((ROOT / ".claude" / "skills").glob("*/SKILL.md"))
        self.assertGreaterEqual(len(files), 4)
        for f in files:
            with self.subTest(skill=f.parent.name):
                head = f.read_text(encoding="utf-8")[:2000]
                self.assertRegex(head, rf"(?m)^name: {re.escape(f.parent.name)}$")
                self.assertRegex(head, r"(?m)^description: \".{40,}\"$")


class GoAbroad(unittest.TestCase):
    """The 15 Ps: none missing, and the sample output adds up."""

    LETTERS = [(90, "A"), (70, "B"), (50, "C"), (30, "D"), (0, "E")]

    def test_fifteen_ps_two_questions_each(self):
        t = (ROOT / ".claude/skills/go-abroad/SKILL.md").read_text(encoding="utf-8")
        rows = re.findall(r"^\| [1-5] \| \*\*(\w+)\*\* \| (.+) \|$", t, re.M)
        self.assertEqual(len({name for name, _ in rows}), 15)
        for name, questions in rows:
            with self.subTest(p=name):
                self.assertEqual(questions.count("?"), 2)

    def test_sample_score_adds_up(self):
        t = (ROOT / "examples/ai-startup-going-abroad/outputs/go-abroad.md").read_text(encoding="utf-8")
        scores = [int(n) for n in re.findall(r"^[A-Z][a-z]+ +(\d+)/10 ", t, re.M)]
        letter, total, percent = re.search(r"^([A-E]) · (\d+) / 150 = (\d+)%", t, re.M).groups()
        self.assertEqual(len(scores), 15)
        self.assertEqual(sum(scores), int(total))
        exact = sum(scores) * 100 / 150
        self.assertEqual(round(exact), int(percent))
        self.assertEqual(next(l for floor, l in self.LETTERS if exact >= floor), letter)


class RuleLoader(unittest.TestCase):
    def names(self, text):
        return [n["name"] for _, n, _ in rule_loader.route(text)]

    def test_every_rule_parses(self):
        for n in rule_loader.notes():
            with self.subTest(rule=n["name"]):
                self.assertTrue(n["triggers"], "no triggers")
                self.assertTrue(n["core"], "no ## Core section")

    def test_whole_words_only(self):
        for n in rule_loader.notes():
            for w in n["triggers"]:
                with self.subTest(rule=n["name"], word=w):
                    # The trigger word glued inside a longer word must not match
                    self.assertNotIn(n["name"], self.names(f"xx{w}xx"))
                    self.assertNotIn(n["name"], self.names(f"1{w}_2"))
                    self.assertNotIn(n["name"], self.names(f"é{w}é"))

    def test_a_trigger_loads_its_rule(self):
        for n in rule_loader.notes():
            w = n["triggers"][0]
            with self.subTest(rule=n["name"], word=w):
                self.assertIn(n["name"], self.names(f"please {w} today"))


class Hooks(unittest.TestCase):
    """The hooks as Claude Code runs them: JSON on stdin, any console encoding."""

    def run_hook(self, script, prompt, encoding="ascii"):
        env = dict(os.environ, PYTHONIOENCODING=encoding)
        out = subprocess.run([sys.executable, str(ROOT / "scripts" / script), "--hook"],
                             input=json.dumps({"prompt": prompt}).encode("utf-8"),
                             capture_output=True, env=env, timeout=20)
        self.assertEqual(out.returncode, 0, out.stderr.decode("utf-8", "replace"))
        return out.stdout.decode("utf-8", "replace")

    def test_accents_and_arrows_never_silence_a_hook(self):
        for enc in ["ascii", "cp1252", "utf-8"]:
            with self.subTest(encoding=enc):
                self.assertIn("/go-abroad", self.run_hook("skill_router.py", "café → should we launch in the UAE", enc))
                self.assertIn("They publish", self.run_hook("rule_loader.py", "café → publish it", enc))

    def test_bad_input_exits_quietly(self):
        for script in ["skill_router.py", "rule_loader.py"]:
            out = subprocess.run([sys.executable, str(ROOT / "scripts" / script), "--hook"],
                                 input=b"not json", capture_output=True, timeout=20)
            self.assertEqual((out.returncode, out.stdout), (0, b""))

    def test_hooks_never_block_when_python_is_missing(self):
        """Run each hook command as configured, in bash, with no Python on PATH."""
        bash = shutil.which("bash")
        if not bash or os.name == "nt":
            self.skipTest("needs bash on Mac or Linux")
        settings = json.loads((ROOT / ".claude" / "settings.json").read_text(encoding="utf-8"))
        env = {"PATH": "/nonexistent", "CLAUDE_PROJECT_DIR": str(ROOT)}
        for h in settings["hooks"]["UserPromptSubmit"][0]["hooks"]:
            with self.subTest(command=h["command"][:40]):
                out = subprocess.run([bash, "-c", h["command"]], input=b'{"prompt": "check this"}',
                                     capture_output=True, env=env, timeout=20)
                self.assertEqual((out.returncode, out.stdout, out.stderr), (0, b"", b""))

    def test_hook_commands_run_as_configured(self):
        """The configured command, with Python present, prints the skill."""
        bash = shutil.which("bash")
        if not bash or os.name == "nt":
            self.skipTest("needs bash on Mac or Linux")
        settings = json.loads((ROOT / ".claude" / "settings.json").read_text(encoding="utf-8"))
        cmd = settings["hooks"]["UserPromptSubmit"][0]["hooks"][0]["command"]
        env = dict(os.environ, CLAUDE_PROJECT_DIR=str(ROOT))
        out = subprocess.run([bash, "-c", cmd], input=b'{"prompt": "is my goal realistic"}',
                             capture_output=True, env=env, timeout=20)
        self.assertIn(b"/goal-maths", out.stdout)


if __name__ == "__main__":
    unittest.main()
