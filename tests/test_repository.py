"""Offline structural tests for the Patterns repository.

Deterministic, standard-library only. Validates skill structure, manifests,
routing, references, and packaging isolation. A passing run confirms
structure, not actual agent execution.

Run with: python3 -m unittest discover -s tests -v
"""

import json
import os
import re
import shutil
import tempfile
import unittest

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir))
PLUGIN_DIR = os.path.join(REPO_ROOT, "plugins", "patterns")
SKILL_DIR = os.path.join(PLUGIN_DIR, "skills", "pat")
SKILL_MD = os.path.join(SKILL_DIR, "SKILL.md")
REFERENCES_DIR = os.path.join(SKILL_DIR, "references")

EXPECTED_LANGUAGES = [
    "c", "cpp", "python", "rust", "typescript", "go", "java", "scala",
]
EXPECTED_APPLICATIONS = [
    "cli", "library", "web-service", "daemon",
    "frontend", "systems", "scientific-computing",
]
EXPECTED_SCOPES = [
    "code", "design", "project-structure", "architecture", "design-patterns",
    "code-smells", "refactoring", "testing", "api", "concurrency",
    "data", "distributed-systems",
]

VERSION = "0.1.0"
PLUGIN_NAME = "patterns"
MARKETPLACE_NAME = "dkhokhlov-patterns"

# Agent Skills spec: name must be lowercase a-z0-9-, 1-64 chars, no
# leading/trailing/consecutive hyphens, and must match the parent directory.
NAME_RE = re.compile(r"^[a-z0-9]([a-z0-9-]{0,62}[a-z0-9])?$")


# --- minimal YAML helpers (sufficient for this repo's two YAML files) --------

def parse_frontmatter(text):
    """Return (dict, body) for a leading ```---\n...\n---``` block, or ({}, text)."""
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end == -1:
        raise ValueError("frontmatter not closed")
    block = text[4:end]
    body = text[end + 4:]
    if body.startswith("\n"):
        body = body[1:]
    data = {}
    for line in block.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            raise ValueError("bad frontmatter line: %r" % line)
        key, _, value = line.partition(":")
        data[key.strip()] = value.strip()
    return data, body


def parse_simple_yaml(text):
    """Parse a small two-level YAML mapping (top-level keys whose children are
    scalar key:value pairs). Sufficient for agents/openai.yaml; not a general
    YAML parser."""
    root = {}
    current_map = None
    for raw in text.splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        indent = len(raw) - len(raw.lstrip())
        line = raw.strip()
        if ":" not in line:
            raise ValueError("bad yaml line: %r" % raw)
        key, _, value = line.partition(":")
        key = key.strip()
        value = value.strip()
        if indent == 0:
            if value:
                root[key] = _scalar(value)
                current_map = None
            else:
                current_map = {}
                root[key] = current_map
        else:
            if current_map is None:
                raise ValueError("indented line with no parent: %r" % raw)
            current_map[key] = _scalar(value)
    return root


def _scalar(value):
    if value == "":
        return ""
    if value.lower() in ("true", "false"):
        return value.lower() == "true"
    if value.isdigit():
        return int(value)
    return value


def read_file(path):
    with open(path, "r", encoding="utf-8") as fh:
        return fh.read()


# --- tests -------------------------------------------------------------------

class SkillStructureTests(unittest.TestCase):

    def test_exactly_one_skill_md(self):
        skills = []
        for dirpath, _, files in os.walk(PLUGIN_DIR):
            if "SKILL.md" in files:
                skills.append(os.path.join(dirpath, "SKILL.md"))
        self.assertEqual(skills, [SKILL_MD],
                         "expected exactly one SKILL.md in the plugin")

    def test_skill_directory_name(self):
        self.assertEqual(os.path.basename(SKILL_DIR), "pat")

    def test_frontmatter_name_matches_directory(self):
        fm, _ = parse_frontmatter(read_file(SKILL_MD))
        self.assertEqual(fm.get("name"), "pat")
        self.assertEqual(fm.get("name"), os.path.basename(SKILL_DIR))

    def test_frontmatter_name_is_portable(self):
        fm, _ = parse_frontmatter(read_file(SKILL_MD))
        name = fm.get("name", "")
        self.assertTrue(NAME_RE.match(name),
                        "name %r violates Agent Skills naming rules" % name)

    def test_frontmatter_description_present_and_bounded(self):
        fm, _ = parse_frontmatter(read_file(SKILL_MD))
        desc = fm.get("description", "")
        self.assertTrue(desc, "description is required")
        self.assertGreaterEqual(len(desc), 20, "description too short")
        self.assertLessEqual(len(desc), 1024, "description exceeds 1024 chars")

    def test_frontmatter_portable_fields_only(self):
        fm, _ = parse_frontmatter(read_file(SKILL_MD))
        allowed = {"name", "description", "license", "compatibility",
                   "metadata", "allowed-tools"}
        extra = set(fm) - allowed
        self.assertFalse(extra,
                         "non-portable frontmatter fields: %s" % sorted(extra))

    def test_skill_md_under_500_lines(self):
        lines = read_file(SKILL_MD).splitlines()
        self.assertLessEqual(len(lines), 500,
                             "SKILL.md exceeds 500-line design bound")

    def test_no_duplicate_skill_trees(self):
        pat_dirs = []
        for dirpath, dirnames, _ in os.walk(PLUGIN_DIR):
            if os.path.basename(dirpath) == "pat" and os.path.exists(
                    os.path.join(dirpath, "SKILL.md")):
                pat_dirs.append(dirpath)
        self.assertEqual(pat_dirs, [SKILL_DIR],
                         "duplicate pat skill trees: %s" % pat_dirs)


class ManifestTests(unittest.TestCase):

    def _load_json(self, rel):
        with open(os.path.join(REPO_ROOT, rel), "r", encoding="utf-8") as fh:
            return json.load(fh)

    def test_claude_marketplace(self):
        m = self._load_json(".claude-plugin/marketplace.json")
        self.assertEqual(m["name"], MARKETPLACE_NAME)
        self.assertIn("owner", m)
        self.assertEqual(len(m["plugins"]), 1)
        entry = m["plugins"][0]
        self.assertEqual(entry["name"], PLUGIN_NAME)
        self.assertEqual(entry["source"], "./plugins/patterns")

    def test_codex_marketplace(self):
        m = self._load_json(".agents/plugins/marketplace.json")
        self.assertEqual(m["name"], MARKETPLACE_NAME)
        self.assertEqual(len(m["plugins"]), 1)
        entry = m["plugins"][0]
        self.assertEqual(entry["name"], PLUGIN_NAME)
        src = entry["source"]
        self.assertEqual(src["source"], "local")
        self.assertEqual(src["path"], "./plugins/patterns")
        self.assertEqual(entry["policy"]["installation"], "AVAILABLE")
        self.assertEqual(entry["policy"]["authentication"], "ON_INSTALL")

    def test_claude_plugin_manifest(self):
        p = self._load_json("plugins/patterns/.claude-plugin/plugin.json")
        self.assertEqual(p["name"], PLUGIN_NAME)
        self.assertEqual(p["version"], VERSION)
        self.assertEqual(p["license"], "MIT")
        self.assertIn("description", p)
        self.assertIn("author", p)

    def test_codex_portable_manifest(self):
        p = self._load_json("plugins/patterns/plugin.json")
        self.assertEqual(p["name"], PLUGIN_NAME)
        self.assertEqual(p["version"], VERSION)
        self.assertEqual(p["license"], "MIT")
        self.assertIn("description", p)
        self.assertNotIn("skills", p,
                         "portable manifest must not declare skills; auto-discovered")

    def test_codex_overlay_manifest(self):
        p = self._load_json("plugins/patterns/.codex-plugin/plugin.json")
        self.assertEqual(p["name"], PLUGIN_NAME)
        self.assertEqual(p["version"], VERSION)
        self.assertEqual(p["license"], "MIT")
        self.assertEqual(p["skills"], "./skills/")

    def test_versions_synchronized(self):
        versions = [
            self._load_json("plugins/patterns/.claude-plugin/plugin.json")["version"],
            self._load_json("plugins/patterns/plugin.json")["version"],
            self._load_json("plugins/patterns/.codex-plugin/plugin.json")["version"],
        ]
        self.assertEqual(len(set(versions)), 1)
        self.assertEqual(versions[0], VERSION)

    def test_marketplace_entry_matches_plugin_name(self):
        cm = self._load_json(".claude-plugin/marketplace.json")
        om = self._load_json(".agents/plugins/marketplace.json")
        self.assertEqual(cm["plugins"][0]["name"], PLUGIN_NAME)
        self.assertEqual(om["plugins"][0]["name"], PLUGIN_NAME)

    def test_marketplace_paths_inside_repo(self):
        for rel in (".claude-plugin/marketplace.json",
                     ".agents/plugins/marketplace.json"):
            m = self._load_json(rel)
            for entry in m["plugins"]:
                src = entry["source"]
                path = src["path"] if isinstance(src, dict) else src
                self.assertTrue(path.startswith("./"),
                                "source path must be relative: %r" % path)
                self.assertNotIn("..", path,
                                  "source path must not escape repo: %r" % path)
                resolved = os.path.normpath(os.path.join(REPO_ROOT, path))
                self.assertTrue(resolved.startswith(REPO_ROOT),
                                "source path escapes repo: %r" % path)
                self.assertTrue(os.path.isdir(resolved),
                                "source path does not exist: %r" % path)

    def test_no_forbidden_runtime_fields(self):
        forbidden = {"mcpServers", "hooks", "apps", "onboardingSkill",
                     "mcp", "dependencies"}
        for rel in ("plugins/patterns/.claude-plugin/plugin.json",
                     "plugins/patterns/plugin.json",
                     "plugins/patterns/.codex-plugin/plugin.json"):
            p = self._load_json(rel)
            present = set(p) & forbidden
            self.assertFalse(present,
                             "%s declares forbidden runtime field(s): %s"
                             % (rel, sorted(present)))


class RoutingTests(unittest.TestCase):

    def _routing_paths(self):
        text = read_file(SKILL_MD)
        paths = set()
        for line in text.splitlines():
            if "|" not in line or "Reference" in line:
                continue
            cells = [c.strip().strip("`") for c in line.split("|")]
            for c in cells:
                if c.startswith("references/") and c.endswith(".md"):
                    paths.add(c)
        return paths

    def test_every_routing_path_exists(self):
        paths = self._routing_paths()
        self.assertGreaterEqual(len(paths), 27,
                                "expected at least 27 routed references")
        for p in paths:
            resolved = os.path.join(SKILL_DIR, p)
            self.assertTrue(os.path.isfile(resolved),
                            "routing path missing: %s" % p)

    def test_no_orphan_references(self):
        routed = self._routing_paths()
        on_disk = set()
        for dirpath, _, files in os.walk(REFERENCES_DIR):
            for f in files:
                if f.endswith(".md"):
                    rel = os.path.relpath(
                        os.path.join(dirpath, f), SKILL_DIR)
                    on_disk.add(rel.replace(os.sep, "/"))
        orphans = on_disk - routed
        self.assertFalse(orphans,
                         "references not in any routing table: %s"
                         % sorted(orphans))

    def test_routing_paths_inside_skill_root(self):
        for p in self._routing_paths():
            resolved = os.path.normpath(os.path.join(SKILL_DIR, p))
            self.assertTrue(resolved.startswith(SKILL_DIR),
                            "routing path escapes skill root: %s" % p)

    def test_all_references_resolve_from_skill_md(self):
        # Every routed path is under references/ (one hop from SKILL.md).
        for p in self._routing_paths():
            self.assertTrue(p.startswith("references/"),
                            "non-references routing path: %s" % p)


class ReferenceInventoryTests(unittest.TestCase):

    def test_language_guides_present(self):
        for lang in EXPECTED_LANGUAGES:
            p = os.path.join(REFERENCES_DIR, "languages", lang + ".md")
            self.assertTrue(os.path.isfile(p),
                            "missing language guide: languages/%s.md" % lang)

    def test_application_guides_present(self):
        for app in EXPECTED_APPLICATIONS:
            p = os.path.join(REFERENCES_DIR, "applications", app + ".md")
            self.assertTrue(os.path.isfile(p),
                            "missing application guide: applications/%s.md" % app)

    def test_scope_guides_present(self):
        for scope in EXPECTED_SCOPES:
            p = os.path.join(REFERENCES_DIR, scope + ".md")
            self.assertTrue(os.path.isfile(p),
                            "missing scope guide: %s.md" % scope)

    def test_references_have_source_links(self):
        refs = []
        for dirpath, _, files in os.walk(REFERENCES_DIR):
            for f in files:
                if f.endswith(".md"):
                    refs.append(os.path.join(dirpath, f))
        self.assertGreaterEqual(len(refs), 27)
        for r in refs:
            text = read_file(r)
            self.assertIn("## ", text,
                          "%s has no headings" % os.path.relpath(r, SKILL_DIR))
            self.assertIn("http", text,
                          "%s has no source link" % os.path.relpath(r, SKILL_DIR))

    def test_no_references_outside_skill_root_needed(self):
        # SKILL.md must not reference files outside its own directory.
        text = read_file(SKILL_MD)
        for line in text.splitlines():
            for c in line.split("|"):
                c = c.strip()
                if c.startswith("references/") and c.endswith(".md"):
                    resolved = os.path.normpath(os.path.join(SKILL_DIR, c))
                    self.assertTrue(
                        resolved.startswith(SKILL_DIR),
                        "SKILL.md references outside skill root: %s" % c)


class OpenAiMetadataTests(unittest.TestCase):

    def test_openai_yaml_structure(self):
        p = os.path.join(SKILL_DIR, "agents", "openai.yaml")
        self.assertTrue(os.path.isfile(p))
        data = parse_simple_yaml(read_file(p))
        self.assertIn("interface", data)
        iface = data["interface"]
        self.assertEqual(iface.get("display_name"), "Patterns")
        self.assertIn("short_description", iface)
        self.assertIn("default_prompt", iface)
        self.assertIn("policy", data)
        self.assertIn("allow_implicit_invocation", data["policy"])

    def test_openai_yaml_does_not_disable_auto_activation(self):
        p = os.path.join(SKILL_DIR, "agents", "openai.yaml")
        data = parse_simple_yaml(read_file(p))
        # The skill is model- and user-invocable; auto-activation must stay on.
        self.assertNotEqual(data["policy"].get("allow_implicit_invocation"),
                             False)


class PackagingIsolationTests(unittest.TestCase):

    def test_skill_loads_from_copied_plugin(self):
        """The skill must be self-contained: copy the plugin to a temp
        location and confirm every routed reference resolves there."""
        with tempfile.TemporaryDirectory() as tmp:
            dest = os.path.join(tmp, "patterns")
            shutil.copytree(PLUGIN_DIR, dest)
            skill_md = os.path.join(dest, "skills", "pat", "SKILL.md")
            self.assertTrue(os.path.isfile(skill_md))
            text = read_file(skill_md)
            for line in text.splitlines():
                for c in line.split("|"):
                    c = c.strip()
                    if c.startswith("references/") and c.endswith(".md"):
                        resolved = os.path.join(
                            os.path.dirname(skill_md), c)
                        self.assertTrue(os.path.isfile(resolved),
                                        "copied skill missing ref: %s" % c)

    def test_no_external_symlink_dependencies(self):
        for dirpath, dirnames, files in os.walk(SKILL_DIR):
            for name in dirnames + files:
                p = os.path.join(dirpath, name)
                if os.path.islink(p):
                    self.assertTrue(
                        os.path.realpath(p).startswith(SKILL_DIR),
                        "symlink escapes skill: %s" % p)

    def test_no_secret_files_in_skill(self):
        secret_patterns = re.compile(
            r"(^|\.)(env|key|pem|p12|secret|credentials|token)$", re.I)
        for dirpath, _, files in os.walk(SKILL_DIR):
            for f in files:
                self.assertFalse(secret_patterns.search(f),
                                "suspected secret file in skill: %s" % f)


class CaseCatalogTests(unittest.TestCase):

    def test_case_catalog_loads(self):
        p = os.path.join(REPO_ROOT, "tests", "cases", "cases.json")
        with open(p, "r", encoding="utf-8") as fh:
            cases = json.load(fh)
        self.assertGreaterEqual(len(cases), 15,
                                "expected at least 15 evaluation cases")
        langs_covered = set()
        special = set()
        for case in cases:
            self.assertIn("id", case)
            self.assertIn("task", case)
            self.assertIn("mandatory", case)
            self.assertIn("permitted", case)
            self.assertIn("irrelevant", case)
            for ref in case["mandatory"] + case["permitted"]:
                self.assertTrue(ref.startswith("references/"),
                                "case %s references non-skill path: %s"
                                % (case["id"], ref))
            langs_covered.update(
                c.get("language") for c in cases if c.get("language"))
            if case.get("special"):
                special.add(case["special"])
        for lang in EXPECTED_LANGUAGES:
            self.assertIn(lang, langs_covered,
                            "no case covers language: %s" % lang)
        required_special = {
            "polyglot-monorepo", "nonstandard-structure-preserve",
            "pattern-lookup-no-project", "trivial-no-activation",
            "unrelated-nonprogramming", "architecture-review-no-modify",
            "pattern-unnecessary", "new-evidence-additional-scope",
        }
        self.assertTrue(required_special <= special,
                        "missing special cases: %s"
                        % sorted(required_special - special))


if __name__ == "__main__":
    unittest.main()
