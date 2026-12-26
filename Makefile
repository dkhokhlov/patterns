# Makefile - Patterns. All dev/validation commands go through here.
# See AGENTS.md for invariants and docs/development.md for the release checklist.
#
# Patterns ships NO runtime Python and NO runtime dependencies. This Makefile
# provisions dev tooling only (ruff, pyright via uv) and runs the offline
# structural tests. The runtime artifact is plugins/patterns/, which this
# Makefile never touches.

PY ?= python3.11

# PATTERNS_HOME - this Makefile's own directory. Self-located via firstword
# MAKEFILE_LIST so `make -f <path>/Makefile` resolves correctly regardless
# of the caller's cwd.
PATTERNS_HOME := $(abspath $(dir $(firstword $(MAKEFILE_LIST))))

# Runtime Python: prefer uv's project interpreter (honors .python-version +
# requires-python >=3.11 in pyproject.toml); fall back to $(PY) on PATH when
# uv is absent.
PY_RUN := $(shell command -v uv >/dev/null 2>&1 && echo 'uv run --quiet --project $(PATTERNS_HOME) python' || echo '$(PY)')

## Dev environment -------------------------------------------------------------

venv:           ## Create .venv with Python 3.11 and sync dev deps from uv.lock
	cd $(PATTERNS_HOME) && uv sync --python 3.11 --all-groups

deps: venv      ## Provision the dev environment (alias of venv)

## Tests -----------------------------------------------------------------------

test:           ## Run the offline structural test suite (unittest, stdlib)
	@if command -v uv >/dev/null 2>&1; then \
	  cd $(PATTERNS_HOME) && uv run --quiet python -m unittest discover -s tests -v; \
	else \
	  cd $(PATTERNS_HOME) && $(PY) -m unittest discover -s tests -v; \
	fi

test-pytest:    ## Run the test suite through pytest (uv test dep)
	@if command -v uv >/dev/null 2>&1; then \
	  cd $(PATTERNS_HOME) && uv run --quiet pytest tests/ -q; \
	else \
	  cd $(PATTERNS_HOME) && $(PY) -m pytest tests/ -q; \
	fi

## Static checks ---------------------------------------------------------------
# pyright and ruff are uv lint dev deps; shellcheck is a system binary.
# Standalone targets; `lint` runs all three.

lint-pyright:    ## Type-check tests/ with pyright (uv lint dep)
	cd $(PATTERNS_HOME) && uv run --quiet pyright tests/

lint-ruff:      ## Lint tests/ with ruff (HARD-error select, per ruff.toml)
	cd $(PATTERNS_HOME) && uv run --quiet ruff check tests/

lint-shellcheck: ## Shell-lint any *.sh in the repo (system binary)
	@command -v shellcheck >/dev/null 2>&1 || \
	  { echo "lint-shellcheck: shellcheck not found on PATH" >&2; exit 1; }
	@sh_files=$$(find $(PATTERNS_HOME) -name '*.sh' \
	  -not -path '*/.venv/*' -not -path '*/.git/*' -not -path '*/build/*'); \
	if [ -n "$$sh_files" ]; then \
	  shellcheck $$sh_files; \
	else \
	  echo "lint-shellcheck: no .sh files to check"; \
	fi

lint: lint-pyright lint-ruff lint-shellcheck ## Static checks: pyright + ruff + shellcheck

## Manifest validation --------------------------------------------------------
# Validates Claude Code packaging against the installed CLI. Optional: the
# offline tests in tests/test_repository.py validate manifests by JSON parsing
# without the CLI. Run `validate` locally before a packaging change.

validate:      ## Validate Claude plugin + marketplace manifests (needs claude CLI)
	@command -v claude >/dev/null 2>&1 || \
	  { echo "validate: claude CLI not found on PATH" >&2; exit 1; }
	claude plugin validate $(PATTERNS_HOME)/plugins/patterns --strict
	claude plugin validate $(PATTERNS_HOME) --strict

## Behavioral eval (opt-in, model calls, not in CI) ---------------------------
# Lays down a fresh toy project in build/ from tests/eval/metrics, installs the
# patterns plugin from the local marketplace into an isolated agent config, and
# runs a real non-interactive agent (plain `claude` or `codex`, default model)
# with the pat skill discovered via the plugin registry alone: no --plugin-dir
# and no skills/ symlink. The stream-json trace is captured as routing evidence.
# See tests/eval/README.md.
#
# Auth: plain `claude` and `codex` need credentials. The install step copies the
# user's own ~/.claude/.credentials.json and ~/.codex/auth.json into the isolated
# config dirs (read-only copy; the user's real config is never modified). Run
# `make eval-config-clean` to drop the isolated configs and force a fresh install.

EVAL_CLAUDE_CONFIG ?= /tmp/eval-patterns-claude
EVAL_CODEX_CONFIG  ?= /tmp/eval-patterns-codex
EVAL_PROJ    := $(PATTERNS_HOME)/build/metrics
EVAL_PROMPT  := $(PATTERNS_HOME)/tests/eval/prompt.txt
CLAUDE_BIN   ?= claude
CODEX_BIN    ?= codex
MARKETPLACE  := dkhokhlov-patterns
MKT_SOURCE   := $(PATTERNS_HOME)
EVAL_TRACE   ?= $(EVAL_PROJ)/.eval-claude.jsonl

# Clean env for headless `claude plugin` / `codex plugin` subcommands: strips
# inherited CLAUDE_* session vars that otherwise force --print mode and break the
# subcommand. Auth lives in the config dir, copied in separately.
EVAL_ENV = env -i HOME=$(HOME) PATH=$(PATH) TERM=$(TERM)

eval-install-claude: ## Add the marketplace and install the plugin into an isolated Claude config
	@mkdir -p $(EVAL_CLAUDE_CONFIG)
	@$(EVAL_ENV) CLAUDE_CONFIG_DIR=$(EVAL_CLAUDE_CONFIG) \
	  claude plugin marketplace add $(MKT_SOURCE) 2>/dev/null || true
	@$(EVAL_ENV) CLAUDE_CONFIG_DIR=$(EVAL_CLAUDE_CONFIG) \
	  claude plugin install patterns@$(MARKETPLACE) 2>/dev/null || true
	@if [ -f $(HOME)/.claude/.credentials.json ]; then \
	  cp $(HOME)/.claude/.credentials.json $(EVAL_CLAUDE_CONFIG)/.credentials.json; \
	  chmod 600 $(EVAL_CLAUDE_CONFIG)/.credentials.json; \
	else echo "eval-install-claude: no ~/.claude/.credentials.json; the run may fail to authenticate" >&2; fi

eval-install-codex: ## Add the marketplace and install the plugin into an isolated Codex config
	@mkdir -p $(EVAL_CODEX_CONFIG)
	@$(EVAL_ENV) CODEX_HOME=$(EVAL_CODEX_CONFIG) \
	  codex plugin marketplace add $(MKT_SOURCE) 2>/dev/null || true
	@$(EVAL_ENV) CODEX_HOME=$(EVAL_CODEX_CONFIG) \
	  codex plugin add patterns@$(MARKETPLACE) 2>/dev/null || true
	@if [ -f $(HOME)/.codex/auth.json ]; then \
	  cp $(HOME)/.codex/auth.json $(EVAL_CODEX_CONFIG)/auth.json; \
	  chmod 600 $(EVAL_CODEX_CONFIG)/auth.json; \
	else echo "eval-install-codex: no ~/.codex/auth.json; the run may fail to authenticate" >&2; fi

eval-setup: eval-clean ## Lay down a fresh toy project in build/metrics
	@mkdir -p $(EVAL_PROJ)
	@cp -r $(PATTERNS_HOME)/tests/eval/metrics/. $(EVAL_PROJ)/

eval-claude: eval-install-claude eval-setup ## Run the from-scratch build eval with plain Claude (default model)
	@command -v $(CLAUDE_BIN) >/dev/null 2>&1 || \
	  { echo "eval-claude: $(CLAUDE_BIN) not found on PATH" >&2; exit 1; }
	cd $(EVAL_PROJ) && \
	  $(EVAL_ENV) CLAUDE_CONFIG_DIR=$(EVAL_CLAUDE_CONFIG) \
	  $(CLAUDE_BIN) --verbose --print --output-format stream-json \
	  --permission-mode bypassPermissions \
	  < $(EVAL_PROMPT) > .eval-claude.jsonl 2> .eval-claude.err
	@echo "Trace: $(EVAL_PROJ)/.eval-claude.jsonl"
	@echo "Run 'make eval-report' to summarize routing from the trace."

eval-codex: eval-install-codex eval-setup ## Run the from-scratch build eval with plain Codex (default model)
	@command -v $(CODEX_BIN) >/dev/null 2>&1 || \
	  { echo "eval-codex: $(CODEX_BIN) not found on PATH" >&2; exit 1; }
	cd $(EVAL_PROJ) && \
	  $(EVAL_ENV) CODEX_HOME=$(EVAL_CODEX_CONFIG) \
	  $(CODEX_BIN) exec --json --sandbox workspace-write --approvals-reviewer auto_review \
	  -C $(EVAL_PROJ) \
	  < $(EVAL_PROMPT) > .eval-codex.jsonl 2> .eval-codex.err
	@echo "Trace: $(EVAL_PROJ)/.eval-codex.jsonl"
	@echo "Run 'make eval-report TRACE=$(EVAL_PROJ)/.eval-codex.jsonl' to summarize."

eval-report: ## Summarize routing from a trace (default: Claude; override with TRACE=path)
	@cd $(PATTERNS_HOME) && ./tests/eval/summarize_trace.py $(EVAL_TRACE)

eval: eval-claude ## Run the behavioral eval (Claude track)

eval-config-clean: ## Remove the isolated agent config dirs (forces a fresh marketplace install)
	rm -rf $(EVAL_CLAUDE_CONFIG) $(EVAL_CODEX_CONFIG)

## CI gate ---------------------------------------------------------------------

ci: deps lint test ## CI gate: provision env + static checks + structural tests

## Cleanup ---------------------------------------------------------------------

clean:          ## Remove Python caches and repo-local build artifacts
	find $(PATTERNS_HOME) -type d \( -name __pycache__ -o -name .pytest_cache -o -name .ruff_cache \) \
	  -prune -exec rm -rf {} +
	rm -rf $(PATTERNS_HOME)/build

eval-clean:     ## Remove only the build/ eval workspace (toy projects)
	rm -rf $(PATTERNS_HOME)/build

## Help ------------------------------------------------------------------------

help:           ## Show available targets
	@awk 'BEGIN {FS = ":.*##"; printf "Usage:\n  make <target>\n\nTargets:\n"} \
	/^[a-zA-Z_-]+:.*?##/ { printf "  %-18s %s\n", $$1, $$2 }' $(MAKEFILE_LIST)

.PHONY: help venv deps test test-pytest lint-pyright lint-ruff lint-shellcheck lint validate ci clean eval-clean eval-config-clean eval-install-claude eval-install-codex eval-setup eval-claude eval-codex eval-report eval
