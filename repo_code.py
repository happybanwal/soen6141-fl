"""
Local access to project source code at any commit, without the GitHub API.

Each project is cloned once ("blobless": history and folder structure only, file
contents are downloaded on demand) into repos/<owner>__<name>. File lists come from
git's tree objects; file contents come from a sparse checkout of *.py files at the
requested commit.

Also provides:
  * function_index(): every function's qualified name, signature and docstring line (ast)
  * function_source(): the code of one function
  * BM25: a small, dependency-free BM25 ranker over source files
"""
import ast
import math
import re
import subprocess
from collections import Counter
from pathlib import Path

# Same "not source code" rule as mine_benchmark.py.
TEST_PATH_RE = re.compile(
    r"(^|/)(tests?|testing|docs?|examples?|benchmarks?|scripts?)(/|$)"
    r"|(^|/)test_[^/]*\.py$|_test\.py$|(^|/)(conftest|setup|noxfile|conf)\.py$")


def _git(cwd, *args, check=True):
    p = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)
    if check and p.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} failed: {p.stderr.strip()[:300]}")
    return p.stdout


class RepoCode:
    def __init__(self, repo, root="repos"):
        self.repo = repo
        self.path = Path(root) / repo.replace("/", "__")
        self.current = None
        if not (self.path / ".git").exists():
            self.path.parent.mkdir(parents=True, exist_ok=True)
            print(f"  cloning {repo} (blobless, first time only)...")
            subprocess.run(["git", "clone", "--quiet", "--filter=blob:none", "--no-checkout",
                            f"https://github.com/{repo}.git", str(self.path)], check=True)
            _git(self.path, "sparse-checkout", "set", "--no-cone", "*.py")

    def _ensure_commit(self, sha):
        if _git(self.path, "cat-file", "-t", sha, check=False).strip() != "commit":
            _git(self.path, "fetch", "--quiet", "--filter=blob:none", "origin", sha)

    def source_files(self, sha):
        """Non-test .py paths at a commit (no file contents needed)."""
        self._ensure_commit(sha)
        out = _git(self.path, "ls-tree", "-r", "--name-only", sha)
        return sorted(p for p in out.splitlines() if p.endswith(".py") and not TEST_PATH_RE.search(p))

    def checkout(self, sha):
        if self.current != sha:
            self._ensure_commit(sha)
            _git(self.path, "checkout", "--quiet", "--force", sha)
            self.current = sha

    def read(self, sha, path):
        self.checkout(sha)
        f = self.path / path
        try:
            return f.read_text(encoding="utf-8", errors="replace")
        except FileNotFoundError:
            return ""


# ------------------------------------------------------------------ functions (ast)

def function_index(source):
    """[(qualified_name, signature, first docstring line, start, end)] for every def."""
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return []
    out = []

    def sig(node):
        try:
            return f"({ast.unparse(node.args)})"
        except Exception:
            return "(...)"

    def walk(node, prefix):
        for child in ast.iter_child_nodes(node):
            if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
                name = f"{prefix}{child.name}"
                doc = (ast.get_docstring(child) or "").strip().splitlines()
                out.append((name, sig(child), doc[0][:100] if doc else "",
                            child.lineno, child.end_lineno))
                walk(child, name + ".")
            elif isinstance(child, ast.ClassDef):
                walk(child, f"{prefix}{child.name}.")
            else:
                walk(child, prefix)

    walk(tree, "")
    return out


def function_source(source, qualname, max_lines=40):
    for name, _, _, start, end in function_index(source):
        if name == qualname:
            lines = source.splitlines()[start - 1:end]
            if len(lines) > max_lines:
                lines = lines[:max_lines] + [f"    # ... ({len(lines) - max_lines} more lines)"]
            return "\n".join(lines)
    return None


# ------------------------------------------------------------------ BM25

_SPLIT = re.compile(r"[A-Za-z][a-z]+|[A-Z]+(?![a-z])|\d+")
STOP = set("the a an of to in is it and or for on with this that be as are was by not at "
           "self def return import from if else none true false class".split())


def tokenize(text):
    toks = []
    for word in re.findall(r"[A-Za-z_][A-Za-z0-9_]*", text):
        parts = [p.lower() for p in _SPLIT.findall(word)]
        toks.extend(p for p in parts if len(p) > 1 and p not in STOP)
        if "_" in word or len(parts) > 1:
            toks.append(word.lower())
    return toks


class BM25:
    def __init__(self, docs, k1=1.2, b=0.75):
        """docs: {doc_id: text}"""
        self.ids = list(docs)
        self.tf = [Counter(tokenize(docs[i])) for i in self.ids]
        self.len = [sum(c.values()) for c in self.tf]
        self.avg = sum(self.len) / max(1, len(self.len))
        df = Counter(t for c in self.tf for t in c)
        n = len(self.ids)
        self.idf = {t: math.log(1 + (n - d + 0.5) / (d + 0.5)) for t, d in df.items()}
        self.k1, self.b = k1, b

    def rank(self, query, k=10):
        q = Counter(tokenize(query))
        scores = []
        for i, tf in enumerate(self.tf):
            s = 0.0
            norm = self.k1 * (1 - self.b + self.b * self.len[i] / self.avg)
            for t in q:
                if t in tf:
                    s += self.idf[t] * tf[t] * (self.k1 + 1) / (tf[t] + norm)
            scores.append((s, self.ids[i]))
        scores.sort(key=lambda x: -x[0])
        return [d for s, d in scores[:k] if s > 0]


# ------------------------------------------------------------------ answer normalization

def resolve_func(name, files):
    """Normalize a predicted function to 'path.py::Qualified.name' using the project's file list.

    Accepts the requested form (path.py::Q), 'path.py:Q', 'path.py.Q', and dotted module form
    ('rich.panel.Panel.__init__' -> 'rich/panel.py::Panel.__init__'), including src/ layouts and
    package __init__ modules. Applied identically to every model and technique.
    """
    s = (name or "").strip().replace(" ", "").strip("`'\"")
    if "::" in s:
        return s
    if ".py:" in s:
        return s.replace(".py:", ".py::", 1)
    if ".py." in s:
        return s.replace(".py.", ".py::", 1)
    if not files:
        return s
    parts = s.replace("/", ".").split(".")
    by_suffix = {}
    for f in files:
        by_suffix.setdefault(f, f)
        if f.startswith("src/"):
            by_suffix.setdefault(f[4:], f)
    for i in range(len(parts) - 1, 0, -1):
        mod = "/".join(parts[:i])
        for cand in (mod + ".py", mod + "/__init__.py"):
            if cand in by_suffix:
                return by_suffix[cand] + "::" + ".".join(parts[i:])
    return s
