"""Token budget: max_tokens is enforced, tiny chunks are merged, tables and code are split cleanly."""
import contextlib, io, json, os, re, sys, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import md_chunk_lite as m

FENCE = re.compile(r"^ {0,3}(```+|~~~+)(.*)$")


def doc():
    prose = " ".join("Sentence number %d talks about gardens and tomato plants." % k for k in range(40))
    out = ["# Guide", "", prose, ""]
    out += ["## Big table", "", "| Name | Size | Note |", "| --- | ---: | --- |"]
    out += ["| row%d | %d | a-b_c/%d (x) |" % (k, k * 37, k) for k in range(120)]
    out += ["", "## Big code", "", "```python"]
    out += ["def f%d(x):  # {1: [2, 3]}" % k if k % 2 == 0 else "    return x[%d] * (%d + 1)" % (k, k) for k in range(160)]
    out += ["```", "", "## Tiny one", "", "Short.", "", "## Tiny two", "", "Also short.", "", "## Tiny three", "", "Very short.", ""]
    out += ["## Prose again", "", prose, "", prose]
    return "\n".join(out)


def fences_balanced(text):
    open_f = None
    for line in text.split("\n"):
        mt = FENCE.match(line)
        if not mt:
            continue
        if open_f is None:
            open_f = mt.group(1)[0]
        elif mt.group(1)[0] == open_f and not mt.group(2).strip():
            open_f = None
    return open_f is None


def table_ok(text):
    """Every run of table rows must start with a header row and a separator row."""
    lines = text.split("\n")
    i = 0
    while i < len(lines):
        if lines[i].lstrip().startswith("|"):
            j = i
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                j += 1
            block = lines[i:j]
            if len(block) >= 2 and not re.match(r"^\s*\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)*\|?\s*$", block[1]):
                return False
            if len(block) == 1:
                return False
            i = j
        else:
            i += 1
    return True


class Budget(unittest.TestCase):
    def test_old_way_goes_over_budget(self):
        chunks = m.chunk_markdown(doc(), max_chars=2000)
        self.assertTrue(any(m.count_tokens(c["text"], "estimate") > 400 for c in chunks))

    def test_max_tokens_is_enforced(self):
        for tok in ("estimate", "auto"):
            chunks = m.chunk_markdown(doc(), max_tokens=256, tokenizer=tok)
            worst = max(m.count_tokens(c["text"], tok) for c in chunks)
            self.assertLessEqual(worst, 256, tok)
            self.assertTrue(all("tokens" in c for c in chunks))

    def test_budget_holds_with_prefix_and_overlap(self):
        chunks = m.chunk_markdown(doc(), max_tokens=300, overlap_chars=100, prefix_path=True, tokenizer="estimate")
        self.assertLessEqual(max(m.count_tokens(c["text"], "estimate") for c in chunks), 300)

    def test_no_broken_code_or_tables(self):
        chunks = m.chunk_markdown(doc(), max_tokens=200, tokenizer="estimate")
        for c in chunks:
            self.assertTrue(fences_balanced(c["text"]), c["text"][:200])
            self.assertTrue(table_ok(c["text"]), c["text"][:200])

    def test_table_pieces_repeat_the_header(self):
        chunks = m.chunk_markdown(doc(), max_tokens=200, tokenizer="estimate")
        pieces = [c for c in chunks if "| row" in c["text"]]
        self.assertGreater(len(pieces), 2)
        for c in pieces:
            self.assertIn("| Name | Size | Note |", c["text"])
            self.assertIn("| --- | ---: | --- |", c["text"])

    def test_code_pieces_reopen_the_fence_with_the_language(self):
        chunks = m.chunk_markdown(doc(), max_tokens=200, tokenizer="estimate")
        pieces = [c for c in chunks if "return x[" in c["text"]]
        self.assertGreater(len(pieces), 2)
        for c in pieces:
            self.assertIn("```python", c["text"])

    def test_all_text_is_kept(self):
        src = doc()
        chunks = m.chunk_markdown(src, max_tokens=200, tokenizer="estimate")
        squash = lambda t: " ".join(t.split())
        joined = squash(" ".join(c["text"] for c in chunks))
        for line in src.split("\n"):
            if line.strip() and not FENCE.match(line):
                self.assertIn(squash(line), joined)

    def test_line_numbers_still_point_into_the_file(self):
        src = doc()
        n = len(src.splitlines())
        for c in m.chunk_markdown(src, max_tokens=200, tokenizer="estimate"):
            self.assertTrue(1 <= c["start_line"] <= c["end_line"] <= n)

    def test_bad_values(self):
        with self.assertRaises(ValueError):
            m.chunk_markdown("# a\n\ntext", max_tokens=3)
        with self.assertRaises(ValueError):
            m.chunk_markdown("# a\n\ntext", max_tokens=100, min_tokens=100)
        with self.assertRaises(ValueError):
            m.chunk_markdown("# a\n\ntext", max_tokens=100, tokenizer="nope")

    def test_old_calls_do_not_change(self):
        a = m.chunk_markdown(doc(), max_chars=1500)
        b = m.chunk_markdown(doc())
        self.assertEqual(a, b)
        self.assertNotIn("tokens", a[0])


class Merging(unittest.TestCase):
    def test_tiny_neighbours_are_merged(self):
        without = m.chunk_markdown(doc(), max_tokens=256, min_tokens=0, tokenizer="estimate")
        with_min = m.chunk_markdown(doc(), max_tokens=256, min_tokens=60, tokenizer="estimate")
        tiny = lambda cs: sum(1 for c in cs if m.count_tokens(c["text"], "estimate") < 60)
        self.assertGreater(tiny(without), 0)
        self.assertLess(tiny(with_min), tiny(without))
        self.assertLess(len(with_min), len(without))
        self.assertLessEqual(max(m.count_tokens(c["text"], "estimate") for c in with_min), 256)

    def test_merged_chunk_keeps_first_heading_path_and_all_text(self):
        chunks = m.chunk_markdown(doc(), max_tokens=256, min_tokens=60, tokenizer="estimate")
        c = [x for x in chunks if "Short." in x["text"]][0]
        self.assertIn("Also short.", c["text"])
        self.assertIn("## Tiny one", c["text"])
        self.assertIn("tiny-one", c.get("merged_anchors", []) + [c["anchor"]])
        self.assertEqual(c["heading_path"][0], "Guide")

    def test_default_min_when_only_max_given(self):
        chunks = m.chunk_markdown(doc(), max_tokens=256, tokenizer="estimate")
        self.assertTrue(any("Also short." in c["text"] and "Short." in c["text"] for c in chunks))

    def test_merge_does_not_cross_into_another_parent(self):
        src = "# A\n\n## A1\n\nx y z.\n\n# B\n\nb text here.\n"
        chunks = m.chunk_markdown(src, max_tokens=200, min_tokens=50, tokenizer="estimate")
        for c in chunks:
            self.assertFalse("x y z." in c["text"] and "b text here." in c["text"])


class Cli(unittest.TestCase):
    def run_cli(self, argv, stdin=""):
        out = io.StringIO()
        old = sys.stdin
        sys.stdin = io.StringIO(stdin)
        try:
            with contextlib.redirect_stdout(out):
                code = m.main(argv)
        finally:
            sys.stdin = old
        return code, out.getvalue()

    def test_max_tokens_flag(self):
        code, out = self.run_cli(["--json", "--max-tokens", "200", "--tokenizer", "estimate", "-"], doc())
        data = json.loads(out)
        self.assertEqual(code, 0)
        self.assertLessEqual(max(m.count_tokens(c["text"], "estimate") for c in data["chunks"]), 200)
        self.assertIn("tokens", data["chunks"][0])

    def test_pyproject_extras(self):
        with open(os.path.join(os.path.dirname(HERE), "pyproject.toml"), encoding="utf-8") as f:
            text = f.read()
        extra = text.split("[project.optional-dependencies]", 1)[1].split("\n[", 1)[0]
        self.assertIn("tiktoken", extra)
        self.assertIn("mcp>=1.10", extra)


if __name__ == "__main__":
    unittest.main()
