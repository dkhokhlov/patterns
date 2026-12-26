# Installation

This document covers plugin installation, standalone installation, update,
removal, pinning, and troubleshooting. Commands below were verified against
the installed client versions noted at the end.

## Plugin installation

### Claude Code

```bash
# Add the marketplace (owner/repo shorthand, URL, or local path)
claude plugin marketplace add dkhokhlov/patterns

# Install the plugin
claude plugin install patterns@dkhokhlov-patterns
```

In-session equivalents:

```text
/plugin marketplace add dkhokhlov/patterns
/plugin install patterns@dkhokhlov-patterns
```

Invoke the skill:

```text
/patterns:pat <task>
```

Claude Code also resolves the bare name. After marketplace installation, both
`/patterns:pat` and `/pat` invoke the same skill (verified on Claude Code CLI
2.1.284). The bare name may not appear in the `/` autocomplete menu, but typing
`/pat <task>` resolves and works. If another plugin or skill already owns the
bare `pat` name, use `/patterns:pat`.

### Codex

```bash
# Add the marketplace (owner/repo shorthand, URL, or local path)
codex plugin marketplace add dkhokhlov/patterns

# Install the plugin
codex plugin add patterns@dkhokhlov-patterns
```

Invoke the skill from the host's skill menu, or by name. After marketplace
installation the skill appears as `pat` in the Codex skill menu (verified on
Codex CLI 0.180.0). On a standalone install the short form `$pat` is also
available.

## Standalone installation

Standalone installation copies the canonical skill directory into a host's
skill location. It gives the unqualified `/pat` (Claude Code) or `$pat`
(Codex) command. Use this when you want the short command or when a host does
not support plugins.

The canonical source is `plugins/patterns/skills/pat` in this repository.

| Scope | Claude Code | Codex |
| --- | --- | --- |
| User | `~/.claude/skills/pat` | `~/.agents/skills/pat` |
| Project | `.claude/skills/pat` | `.agents/skills/pat` |

Before copying, check that the target does not already exist. Never overwrite
an unrelated skill silently.

### Copy install (portable)

```bash
# Clone the repository
git clone https://github.com/dkhokhlov/patterns.git
cd patterns

# User scope, Claude Code
cp -r plugins/patterns/skills/pat ~/.claude/skills/pat

# User scope, Codex
cp -r plugins/patterns/skills/pat ~/.agents/skills/pat
```

For a specific revision, check out a tag or SHA before copying:

```bash
git clone https://github.com/dkhokhlov/patterns.git
cd patterns
git checkout v0.1.0
cp -r plugins/patterns/skills/pat ~/.claude/skills/pat
```

### Symlink install (development, Unix)

A symlink lets `git pull` update the skill without copying. Use this for
development only; copies are the portable fallback (including Windows).

```bash
ln -s "$PWD/plugins/patterns/skills/pat" ~/.claude/skills/pat
ln -s "$PWD/plugins/patterns/skills/pat" ~/.agents/skills/pat
```

Codex follows symlinks in its skill discovery paths. Claude Code resolves
symlinked skill directories on supported platforms.

### Plugin and standalone install

A single marketplace plugin install exposes both the namespaced command
(`/patterns:pat`) and the bare command (`/pat`) for the same skill. This is
expected and harmless: both names invoke one skill.

Do not install a standalone copy and the marketplace plugin for the same host.
That causes two `pat` skills to be discovered. If you switch methods, remove the
other first.

## Update

### Claude Code

```bash
claude plugin marketplace update dkhokhlov-patterns
claude plugin update patterns@dkhokhlov-patterns
```

### Codex

```bash
codex plugin marketplace upgrade dkhokhlov-patterns
```

Refreshing a Codex marketplace may not replace an already installed cached
plugin. To refresh the installed plugin, remove and re-add it:

```bash
codex plugin remove patterns@dkhokhlov-patterns
codex plugin add patterns@dkhokhlov-patterns
```

### Standalone copy update

Fetch the desired ref, inspect it, then replace only a previously installed
Patterns skill:

```bash
cd patterns && git fetch --tags && git checkout v0.1.0
rm -rf ~/.claude/skills/pat && cp -r plugins/patterns/skills/pat ~/.claude/skills/pat
```

### Symlink update

Advance the checkout; the symlink follows it:

```bash
cd patterns && git pull --ff-only && git checkout v0.1.0
```

## Pinning a revision

Marketplace install accepts a ref where supported:

```bash
claude plugin marketplace add dkhokhlov/patterns#v0.1.0
codex plugin marketplace add dkhokhlov/patterns --ref v0.1.0
```

For a standalone copy, pin by checking out a tag or SHA before copying (shown
above). Git tags and SHAs are immutable; a marketplace's cached snapshot is
not, so prefer tags for reproducibility.

## Removal

### Claude Code

```bash
claude plugin uninstall patterns@dkhokhlov-patterns
claude plugin marketplace remove dkhokhlov-patterns
```

### Codex

```bash
codex plugin remove patterns@dkhokhlov-patterns
codex plugin marketplace remove dkhokhlov-patterns
```

### Standalone

Remove only the specific installed skill directory or symlink. Do not delete
the referenced checkout when removing a symlink.

```bash
rm -rf ~/.claude/skills/pat        # copy install
rm ~/.claude/skills/pat             # symlink install (removes link only)
```

## Troubleshooting

- The skill does not appear: run `claude plugin list` (or
  `codex plugin list`) and confirm the plugin is installed and enabled.
- The wrong skill version is active: for Codex, remove and re-add the plugin
  after upgrading the marketplace (see Update). For Claude Code, run
  `claude plugin update patterns@dkhokhlov-patterns`.
- `/pat` conflicts with another skill: another plugin or skill may own the bare
  `pat` name. Use `/patterns:pat` instead, or remove the other `pat` skill. If a
  standalone copy and the marketplace plugin are both installed, remove one.
- Paths in this document assume a Unix shell. On Windows, use `copy`/`xcopy`
  or `robocopy` instead of `cp -r`, and junctions instead of symlinks where
  supported.

## Verified client versions

Commands above were verified against these installed versions:

- Claude Code CLI: 2.1.284
- Codex CLI: 0.180.0
- OS: Linux

The plugin carries no `engines` constraint, so it is not restricted to these
versions; the commands shown match these versions' syntax. Verify the exact
spelling in your installed client, especially across major CLI releases.
