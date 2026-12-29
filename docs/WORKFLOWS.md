<p align="center">
    <a href="https://github.com/the-lupaxa-project">
        <img src="https://raw.githubusercontent.com/the-lupaxa-project/brand-assets/master/logos/organisations/the-lupaxa-project/readme-logo.png" alt="Organisation Logo" />
    </a>
</p>

<h1 align="center">Reusable Workflow Catalogue</h1>

This document provides the reference guide for every reusable GitHub Actions workflow maintained by **The Lupaxa Project**.

These workflows form the shared automation platform used throughout repositories across every Lupaxa GitHub organisation. By centralising common automation
into reusable workflows, repositories benefit from consistent behaviour, simplified maintenance, reduced duplication, and a consistent security model.

The workflows are designed to be modular, reusable, configurable and easy to adopt, allowing individual repositories to remain small while still benefiting
from a comprehensive CI/CD platform.

> [!NOTE]
>
> ## Repository at a Glance
>
> This repository provides the shared GitHub Actions automation platform used throughout **The Lupaxa Project**.
>
> - **47 reusable workflows** organised into **7 functional categories**.
> - Shared automation used across all Lupaxa Project repositories.
> - Consistent workflow interfaces with configurable inputs.
> - Centralised maintenance with minimal repository duplication.
> - Built around GitHub reusable workflows (`workflow_call`).
> - Designed with security, consistency and long-term maintainability in mind.

# Contents

- [Workflow Catalogue](#workflow-catalogue)
- [Workflow Architecture](#workflow-architecture)
- [Using Reusable Workflows](#using-reusable-workflows)
- [Design Principles](#design-principles)
- [Standard Validation Interface](#standard-validation-interface)
- [Repository Quality](#repository-quality)
- [Continuous Integration](#continuous-integration)
- [Language Analysis](#language-analysis)
- [Security](#security)
- [Documentation](#documentation)
- [Release Management](#release-management)
- [Repository Automation](#repository-automation)
- [Frequently Asked Questions](#frequently-asked-questions)
- [Best Practices](#best-practices)
- [Workflow Relationships](#workflow-relationships)
- [Further Reading](#further-reading)

# Workflow Catalogue

The following table provides a quick overview of every reusable workflow available in this repository.

| #   | Workflow                                                                           | Category               | Level        | Typical Use                                                                    |
| :-: |:--------------------------------------------------------------------------- -------| :--------------------- | :----------: | :----------------------------------------------------------------------------- |
|   1 | [C Linter](#c-linter)                                                              | Language Analysis      | Basic        | Syntax-check C sources and headers, then run cppcheck on each file.            |
|   2 | [Citation Validator](#citation-validator)                                          | Repository Quality     | Basic        | Validate repository citation metadata before publishing.                       |
|   3 | [Code Analysis](#code-analysis)                                                    | Security               | Intermediate | Identify security vulnerabilities and code quality issues using GitHub CodeQL. |
|   4 | [Dependabot Manager](#dependabot-manager)                                          | Repository Automation  | Intermediate | Automatically manage Dependabot Pull Requests.                                 |
|   5 | [Dockerfile Linter](#dockerfile-linter)                                            | Language Analysis      | Basic        | Check Dockerfiles for best practices and common issues.                        |
|   6 | [First-Time Contributor Greetings](#first-time-contributor-greetings)              | Repository Automation  | Basic        | Welcome new contributors with automated messages.                              |
|   7 | [GitHub Actions Security](#github-actions-security)                                | Security               | Intermediate | Verify GitHub Actions workflows follow security best practices.                |
|   8 | [GitHub Release Generator](#github-release-generator)                              | Release Management     | Advanced     | Create releases from tags with short fixed bodies (no commit dump).            |
|   9 | [Go Linter](#go-linter)                                                            | Language Analysis      | Intermediate | Lint a Go module with golangci-lint.                                           |
|  10 | [Go Continuous Integration (Make)](#go-continuous-integration-make)                | Continuous Integration | Intermediate | Execute Makefile-driven Go CI pipelines.                                       |
|  11 | [JavaScript Linter](#javascript-linter)                                            | Language Analysis      | Basic        | Lint JavaScript sources with standard.                                         |
|  12 | [JavaScript Continuous Integration (Make)](#javascript-continuous-integration-make)| Continuous Integration | Intermediate | Execute Makefile-driven JavaScript CI pipelines.                               |
|  13 | [JSON Validator](#json-validator)                                                  | Repository Quality     | Basic        | Validate JSON configuration and data files.                                    |
|  14 | [Link Checker](#link-checker)                                                      | Repository Quality     | Intermediate | Detect broken or invalid links in documentation.                               |
|  15 | [Makefile Linter](#makefile-linter)                                                | Repository Quality     | Basic        | Validate Makefiles and `.mk` files with checkmake and conventions.             |
|  16 | [Markdown Linter](#markdown-linter)                                                | Repository Quality     | Basic        | Check Markdown documentation for formatting and style issues.                  |
|  17 | [MkDocs Site Publisher](#mkdocs-site-publisher)                                    | Documentation          | Advanced     | Build and publish MkDocs documentation to GitHub Pages.                        |
|  18 | [MkDocs Site Validator](#mkdocs-site-validator)                                    | Documentation          | Intermediate | Strictly build MkDocs sites and optionally lint Markdown sources.              |
|  19 | [Mypy](#mypy)                                                                      | Language Analysis      | Basic        | Type-check Python code with mypy.                                              |
|  20 | [Perl Linter](#perl-linter)                                                        | Language Analysis      | Basic        | Analyse Perl source code for syntax and quality issues.                        |
|  21 | [PHP Linter](#php-linter)                                                          | Language Analysis      | Basic        | Analyse PHP source code for syntax and coding issues.                          |
|  22 | [PowerShell Linter](#powershell-linter)                                            | Language Analysis      | Basic        | Lint PowerShell scripts, modules, and manifests with PSScriptAnalyzer.         |
|  23 | [Puppet Linter](#puppet-linter)                                                    | Language Analysis      | Basic        | Validate Puppet manifests against best practices.                              |
|  24 | [Python Code Auditor](#python-code-auditor)                                        | Language Analysis      | Basic        | Perform comprehensive static analysis of Python projects.                      |
|  25 | [Python Continuous Integration](#python-continuous-integration)                    | Continuous Integration | Advanced     | Build, lint, test and validate Python projects.                                |
|  26 | [Python Continuous Integration (Make)](#python-continuous-integration-make)        | Continuous Integration | Intermediate | Execute Makefile-driven Python CI pipelines.                                   |
|  27 | [Python Dependency Updater](#python-dependency-updater)                            | Release Management     | Basic        | Check Python dependencies for available updates.                               |
|  28 | [Python DocString Checker](#python-docstring-checker)                              | Language Analysis      | Basic        | Validate Python documentation strings.                                         |
|  29 | [Python Linter](#python-linter)                                                    | Language Analysis      | Basic        | Check Python source code for linting issues.                                   |
|  30 | [Python Package Publisher](#python-package-publisher)                              | Release Management     | Intermediate | Deprecated for Trusted Publishing — inline hatch + pypi-publish instead.       |
|  31 | [Python Security Scanner](#python-security-scanner)                                | Language Analysis      | Basic        | Scan Python projects for common security vulnerabilities.                      |
|  32 | [Python Style Guide Checker](#python-style-guide-checker)                          | Language Analysis      | Basic        | Verify compliance with Python style guidelines.                                |
|  33 | [Ruby Code Smell Detector](#ruby-code-smell-detector)                              | Language Analysis      | Basic        | Detect maintainability and design issues in Ruby code.                         |
|  34 | [Ruby Linter](#ruby-linter)                                                        | Language Analysis      | Basic        | Check Ruby source code against coding standards.                               |
|  35 | [Ruby Continuous Integration (Make)](#ruby-continuous-integration-make)            | Continuous Integration | Intermediate | Execute Makefile-driven Ruby CI pipelines.                                     |
|  36 | [Ruff Linter](#ruff-linter)                                                        | Language Analysis      | Basic        | Lint Python code with Ruff (`ruff check`).                                     |
|  37 | [Rust Linter](#rust-linter)                                                        | Language Analysis      | Intermediate | Lint a Cargo package with rustfmt and Clippy.                                  |
|  38 | [Rust Continuous Integration (Make)](#rust-continuous-integration-make)            | Continuous Integration | Intermediate | Execute Makefile-driven Rust CI pipelines.                                     |
|  39 | [Secrets Scanner](#secrets-scanner)                                                | Security               | Intermediate | Detect exposed secrets and credentials in repositories.                        |
|  40 | [Shell Script Linter](#shell-script-linter)                                        | Language Analysis      | Basic        | Analyse shell scripts for portability and scripting issues.                    |
|  41 | [Stale Issue & Pull Request Handler](#stale-issue--pull-request-handler)           | Repository Automation  | Intermediate | Automatically manage inactive Issues and Pull Requests.                        |
|  42 | [Workflow Clean Up](#workflow-clean-up)                                            | Repository Automation  | Advanced     | Remove obsolete workflow runs and artifacts.                                   |
|  43 | [Workflow History Purge](#workflow-history-purge)                                  | Repository Automation  | Advanced     | Permanently delete completed GitHub Actions workflow history.                  |
|  44 | [Workflow Notifier](#workflow-notifier)                                            | Repository Automation  | Advanced     | Send workflow status notifications to Slack.                                   |
|  45 | [Workflow Scheduler Test](#workflow-scheduler-test)                                | Repository Automation  | Basic        | Verify scheduled GitHub Actions workflows execute correctly.                   |
|  46 | [Workflow Summary](#workflow-summary)                                              | Repository Automation  | Intermediate | Generate summaries of GitHub Actions workflow runs.                            |
|  47 | [YAML Linter](#yaml-linter)                                                        | Repository Quality     | Basic        | Validate YAML configuration files.                                             |

> [!TIP]
> **Level Guide**
>
> - **Basic** – Simple wrapper around a shared validation pipeline with minimal configuration.
> - **Intermediate** – Adds orchestration, multiple configuration options or integrates with additional GitHub Actions.
> - **Advanced** – Provides feature-rich automation with extensive configuration, multiple stages or comprehensive repository management.

[↑ Back to Contents](#contents)

# Workflow Architecture

All workflows within this repository are implemented using GitHub's `workflow_call` feature.

Instead of embedding large amounts of workflow logic into every repository, individual repositories contain only lightweight workflows responsible for deciding
**when** automation should execute.

The implementation itself is delegated to a reusable workflow maintained within this repository.

```text
    Repository Workflow
            │
            ▼
    Reusable Workflow
            │
            ▼
    Shared Automation
```

This architecture provides several important advantages.

- Consistent behaviour across repositories.
- Reduced duplication.
- Centralised maintenance.
- Smaller repository workflows.
- Faster adoption of improvements.
- Consistent security practices.
- Shared engineering standards.

[↑ Back to Contents](#contents)

# Using Reusable Workflows

Reusable workflows are referenced using GitHub's `uses:` syntax.

A minimal example is shown below.

```yaml
jobs:
  markdown:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-markdown-linter.yml@master
```

Most workflows expose optional inputs that allow behaviour to be customised without modifying the reusable workflow itself.

[↑ Back to Contents](#contents)

# Design Principles

Every reusable workflow follows the same engineering philosophy.

## Consistency

Workflows expose consistent interfaces wherever practical, making it easier to move between different workflows without learning a new configuration model each
time.

## Simplicity

Repository workflows should remain small.

Complex implementation belongs inside reusable workflows rather than being duplicated throughout consuming repositories.

## Security

Workflows request only the GitHub permissions required to perform their task.

Third-party GitHub Actions are pinned to immutable commit SHAs to reduce supply-chain risk and improve reproducibility.

## Shared Tooling

Many validation workflows delegate execution to shared tooling maintained within the **[lupaxa-cicd-toolbox](https://github.com/lupaxa-cicd-toolbox)** organisation.

This allows improvements to validation logic to be shared automatically across all repositories that consume these workflows.

[↑ Back to Contents](#contents)

# Standard Validation Interface

Most validation workflows use the same configuration interface.

Learning one validation workflow therefore makes the others immediately familiar.

## Common Inputs

Unless stated otherwise, these are the common inputs supported by validation workflows.

| Input           | Description                                   |
| :-------------- | :-------------------------------------------- |
| `include_files` | Files or regular expressions to include.      |
| `exclude_files` | Files or regular expressions to exclude.      |
| `no_color`      | Disable ANSI coloured output.                 |
| `report_only`   | Report problems without failing the workflow. |
| `show_errors`   | Display detailed validation errors.           |
| `show_skipped`  | Display skipped files.                        |

## Common Setup

Unless documented otherwise, validation workflows:

-   require only `contents: read` permission;
-   require no secrets;
-   execute a shared **lupaxa-cicd-toolbox** validation pipeline (`src/pipeline.sh`);
-   fail with a GitHub annotation if that pipeline cannot be downloaded (HTTP 429,
    HTML error page, or empty body) instead of executing the error page as a
    script;
-   annotate a failed linter install (Docker Hub, a package registry, or a
    missing prerequisite) as an infrastructure failure, not a lint result. A
    normal lint finding still fails the job without that annotation.

[↑ Back to Contents](#contents)

# Repository Quality

Repository Quality workflows validate repository metadata, documentation and configuration files to help maintain consistent, well-structured repositories.

| Workflow                                  | Typical Use                                                   |
| :---------------------------------------- | :------------------------------------------------------------ |
| [Citation Validator](#citation-validator) | Validate repository citation metadata before publishing.      |
| [JSON Validator](#json-validator)         | Validate JSON configuration and data files.                   |
| [Link Checker](#link-checker)             | Detect broken or invalid links in documentation.              |
| [Makefile Linter](#makefile-linter)       | Validate Makefiles and `.mk` files.                           |
| [Markdown Linter](#markdown-linter)       | Check Markdown documentation for formatting and style issues. |
| [YAML Linter](#yaml-linter)               | Validate YAML configuration files.                            |

## Citation Validator

Validates CITATION.cff and related citation metadata to ensure it conforms to the Citation File Format specification. This workflow helps repositories maintain
accurate and machine-readable citation information for users, package indexes and research tools.

### Inputs

[↑ Common Inputs](#common-inputs)

### Example

```yaml
jobs:
  citations:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-citation-validator.yml@master
```

## JSON Validator

Validates JSON files to ensure they are syntactically correct and suitable for use by applications, automation and configuration management systems.

### Inputs

[↑ Common Inputs](#common-inputs)

### Example

```yaml
jobs:
  json:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-json-validator.yml@master
```

## Link Checker

Checks hyperlinks throughout repository documentation to identify broken, redirected or invalid links before documentation is published or released.

Unlike the other Repository Quality workflows, Link Checker also supports additional configuration for AwesomeBot.

### Inputs

[↑ Common Inputs](#common-inputs)

### Additional Inputs

| Input       | Description                                   |
| :---------- | :-------------------------------------------- |
| `flags`     | Additional AwesomeBot command-line arguments. |
| `whitelist` | Comma-separated list of URLs to ignore.       |

### Example

```yaml
jobs:
  links:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-link-checker.yml@master
```

## Makefile Linter

Validates Makefiles and `.mk` files with [`checkmake`](https://github.com/checkmake/checkmake) via the Lupaxa
[makefile-lint](https://github.com/lupaxa-cicd-toolbox/makefile-lint) CICD Toolbox pipeline (`src/pipeline.sh`).

It can also enforce makefile-skills conventions for library skill files and consumer wrapper Makefiles, including expected
targets, prefixes, includes and `.PHONY` declarations. Convention validation inspects file structure only and never runs
`doctor` or any other Make target. When `check_conventions` is enabled (the default), conventions run after the CICD
checkmake pass.

Consumers may add `checkmake.ini` at the repository root to tune `checkmake` rules whose defaults do not fit thin
wrappers, such as `minphony`.

### Inputs

[↑ Common Inputs](#common-inputs)

### Additional Inputs

| Input               | Description                                                                           |
| :------------------ | :------------------------------------------------------------------------------------ |
| `check_conventions` | Run makefile-skills convention checks in addition to `checkmake`. Defaults to `true`. |

### Consumer Repository Example

```yaml
name: Makefile Linter

on:
  pull_request:
    paths:
      - "Makefile"
  push:
    paths:
      - "Makefile"

permissions:
  contents: read

jobs:
  makefile:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-makefile-linter.yml@master
```

### makefile-skills Example

```yaml
name: Makefile Linter

on:
  pull_request:
    paths:
      - "Makefile"
      - "skills/**"
      - "templates/**"
      - "examples/**"
  push:
    paths:
      - "Makefile"
      - "skills/**"
      - "templates/**"
      - "examples/**"

permissions:
  contents: read

jobs:
  makefile:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-makefile-linter.yml@master
    with:
      check_conventions: true
```

## Markdown Linter

Analyses Markdown documentation for formatting, structure and style issues to help maintain consistent, readable and high-quality project documentation.

### Inputs

[↑ Common Inputs](#common-inputs)

### Example

```yaml
jobs:
  markdown:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-markdown-linter.yml@master
```

## YAML Linter

Validates YAML files for syntax errors and formatting issues, helping ensure configuration files remain reliable, readable and suitable for automation.

### Inputs

[↑ Common Inputs](#common-inputs)

### Example

```yaml
jobs:
  yaml:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-yaml-linter.yml@master
```

[↑ Back to Contents](#contents)

# Continuous Integration

Continuous Integration workflows provide complete build, test and validation pipelines for supported languages.

Unlike the validation workflows described in the previous section, these workflows orchestrate multiple quality tools and testing stages to provide
comprehensive Continuous Integration for a project.

| Workflow                                                                            | Typical Use                                      |
| :---------------------------------------------------------------------------------- | :----------------------------------------------- |
| [Python Continuous Integration](#python-continuous-integration)                     | Build, lint, test and validate Python projects.  |
| [Python Continuous Integration (Make)](#python-continuous-integration-make)         | Execute Makefile-driven Python CI pipelines.     |
| [Go Continuous Integration (Make)](#go-continuous-integration-make)                 | Execute Makefile-driven Go CI pipelines.         |
| [JavaScript Continuous Integration (Make)](#javascript-continuous-integration-make) | Execute Makefile-driven JavaScript CI pipelines. |
| [Ruby Continuous Integration (Make)](#ruby-continuous-integration-make)             | Execute Makefile-driven Ruby CI pipelines.       |
| [Rust Continuous Integration (Make)](#rust-continuous-integration-make)             | Execute Makefile-driven Rust CI pipelines.       |

## Python Continuous Integration

Provides a complete Continuous Integration pipeline for Python projects, including dependency installation, linting, type checking and automated testing across
multiple Python versions. This workflow is intended for repositories that follow a conventional Python project structure. It automatically installs project
dependencies before executing a standard quality pipeline consisting of linting, static analysis and automated tests.

### Features

- Matrix testing across multiple Python versions.
- Automatic dependency installation.
- Ruff linting.
- mypy type checking.
- pytest execution.
- Configurable project paths.

### Inputs

| Input             | Description                                                       | Default               |
| :---------------- | :---------------------------------------------------------------- | :-------------------- |
| `paths`           | Comma-separated list of project directories or files to validate. | —                     |
| `python-versions` | JSON array of Python versions to test.                            | `["3.11", …, "3.15"]` |

### Example

```yaml
jobs:
  python-ci:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-python-ci.yml@master
    with:
      paths: src,tests
```

### Notes

This workflow installs project dependencies, then installs `ruff==0.17.8`, `mypy==2.5.0`, and `pytest==9.2.0` before running those tools on `paths`.
pytest runs only when `tests/` contains files named `test_*.py` or `*_test.py`. A `tests/` tree with only non-Python suites is skipped.

## Python Continuous Integration (Make)

Executes Continuous Integration using the repository's Makefile, intended for
projects that use [makefile-skills](https://github.com/lupaxa-developers-toolbox/makefile-skills)
Python targets.

The workflow ensures makefile-skills are present (`make init` when `.makefiles/`
is missing), then runs the install and CI Make targets with
`PYTHON=python` so Actions' interpreter is used.

### Features

- Matrix testing across multiple Python versions.
- Clones makefile-skills into `.makefiles/` when needed.
- Defaults to skill targets `python-install-dev` and `python-check`.
- Configurable Make targets for non-default layouts.
- Reuses existing repository Makefile automation.

### Inputs

| Input              | Description                                                                 | Default               |
| :----------------- | :-------------------------------------------------------------------------- | :-------------------- |
| `python-versions`  | JSON array of Python versions to test.                                      | `["3.11", …, "3.15"]` |
| `install-target`   | Make target that installs development dependencies.                         | `python-install-dev`  |
| `ci-target`        | Make target that runs lint, type checks, and tests.                         | `python-check`        |

### Example

```yaml
jobs:
  python-ci:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-python-makefile-ci.yml@master
```

Override targets only when needed:

```yaml
jobs:
  python-ci:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-python-makefile-ci.yml@master
    with:
      install-target: python-install-dev
      ci-target: python-check-all
```

### Notes

-   Callers need a root `Makefile` that supports `make init` and the chosen
    `python-*` targets (standard makefile-skills consumer wrapper).
-   Root aliases such as `install-dev` / `check` are optional for humans; this
    workflow talks to the skill targets directly.
-   `PYTHON=python` overrides the skill default (`python3`) so the matrix
    interpreter from `actions/setup-python` is used.

[↑ Back to Contents](#contents)

## Go Continuous Integration (Make)

Executes Continuous Integration using the repository's Makefile, intended for
projects that use [makefile-skills](https://github.com/lupaxa-developers-toolbox/makefile-skills)
Go targets.

The workflow ensures makefile-skills are present (`make init` when `.makefiles/`
is missing), then runs `make go-check` (`go vet` and `go test`) on each Go version
the caller supplies.

[Go Linter](#go-linter) remains the golangci-lint workflow. This workflow does not run it.

### Features

- Matrix testing across the Go versions the caller passes.
- Clones makefile-skills into `.makefiles/` when needed.
- Runs `go-check`. There is no install target and no overridable CI target.

### Inputs

| Input          | Description                          | Required |
| :------------- | :----------------------------------- | :------: |
| `go-versions`  | JSON array of Go versions to test.   | yes      |

### Example

```yaml
jobs:
  go-ci:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-go-makefile-ci.yml@master
    with:
      go-versions: ${{ needs.go-versions.outputs.versions }}
```

### Notes

- Callers need a root `Makefile` that supports `make init` and `go-check`.
- Resolve `go-versions` with `lupaxa-actions-toolbox/get-language-versions` (`language: go`). Do not hardcode the array in the reusable workflow.

[↑ Back to Contents](#contents)

## JavaScript Continuous Integration (Make)

Executes Continuous Integration using the repository's Makefile, intended for
projects that use [makefile-skills](https://github.com/lupaxa-developers-toolbox/makefile-skills)
JavaScript targets.

The workflow ensures makefile-skills are present (`make init` when `.makefiles/`
is missing). When `package-lock.json` exists it runs `npm ci`; when only
`package.json` exists it runs `npm install`. It then runs `make javascript-check`
(`node --check` and ESLint) on each Node.js version the caller supplies.
`node_modules/.bin` is placed on `PATH` so a locally installed ESLint is used.

[JavaScript Linter](#javascript-linter) remains the Standard pipeline workflow. This workflow runs the makefile targets.

### Features

- Matrix testing across the Node.js versions the caller passes.
- Clones makefile-skills into `.makefiles/` when needed.
- Installs npm dependencies when a `package.json` is present, then runs `javascript-check`.

### Inputs

| Input            | Description                              | Required |
| :--------------- | :--------------------------------------- | :------: |
| `node-versions`  | JSON array of Node.js versions to test.  | yes      |

### Example

```yaml
jobs:
  javascript-ci:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-javascript-makefile-ci.yml@master
    with:
      node-versions: ${{ needs.node-versions.outputs.versions }}
```

### Notes

- Callers need a root `Makefile` that supports `make init` and `javascript-check` (`skills = javascript`).
- Resolve `node-versions` with `lupaxa-actions-toolbox/get-language-versions` (`language: node`). Do not hardcode the array in the reusable workflow.
- `npm ci` runs when `package-lock.json` is present. `npm install` runs when only `package.json` is present. With neither file, dependency installation is skipped and `eslint` must already be on `PATH`.

[↑ Back to Contents](#contents)

## Ruby Continuous Integration (Make)

Executes Continuous Integration using the repository's Makefile, intended for
projects that use [makefile-skills](https://github.com/lupaxa-developers-toolbox/makefile-skills)
Ruby targets.

The workflow ensures makefile-skills are present (`make init` when `.makefiles/`
is missing), then runs `make ruby-bundle` and `make ruby-check` (RuboCop and `rake test`)
on each Ruby version the caller supplies.

[Ruby Linter](#ruby-linter) remains the RuboCop pipeline workflow. This workflow runs the makefile targets, including tests.

### Features

- Matrix testing across the Ruby versions the caller passes.
- Clones makefile-skills into `.makefiles/` when needed.
- Installs gems with `ruby-bundle` when a `Gemfile` is present, then runs `ruby-check`.

### Inputs

| Input            | Description                            | Required |
| :--------------- | :------------------------------------- | :------: |
| `ruby-versions`  | JSON array of Ruby versions to test.   | yes      |

### Example

```yaml
jobs:
  ruby-ci:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-ruby-makefile-ci.yml@master
    with:
      ruby-versions: ${{ needs.ruby-versions.outputs.versions }}
```

### Notes

- Callers need a root `Makefile` that supports `make init`, `ruby-bundle`, and `ruby-check`.
- Resolve `ruby-versions` with `lupaxa-actions-toolbox/get-language-versions` (`language: ruby`). Do not hardcode the array in the reusable workflow.
- `ruby-bundle` skips `bundle install` when there is no `Gemfile`.

[↑ Back to Contents](#contents)

## Rust Continuous Integration (Make)

Executes Continuous Integration using the repository's Makefile, intended for
projects that use [makefile-skills](https://github.com/lupaxa-developers-toolbox/makefile-skills)
Rust targets.

The workflow installs the requested Rust toolchain with Clippy (`stable` by default),
ensures makefile-skills are present (`make init` when `.makefiles/` is missing),
then runs `make rust-check` (`cargo clippy` and `cargo test`).

[Rust Linter](#rust-linter) remains the rustfmt and Clippy workflow. This workflow runs Clippy through the makefile target, then the tests. It does not run `cargo fmt`.

### Features

- One job on the requested toolchain. There is no version matrix.
- Clones makefile-skills into `.makefiles/` when needed.
- Runs `rust-check`. There is no install target and no overridable CI target.

### Inputs

| Input       | Description                                      | Default  |
| :---------- | :----------------------------------------------- | :------- |
| `toolchain` | Rust toolchain to install.                       | `stable` |

### Example

```yaml
jobs:
  rust-ci:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-rust-makefile-ci.yml@master
```

### Notes

- Callers need a root `Makefile` that supports `make init` and `rust-check`.
- `get-language-versions` has no Rust source, so the default toolchain is `stable`.

[↑ Back to Contents](#contents)

# Language Analysis

Language Analysis workflows perform language-specific linting and static analysis.

Most language validation workflows use the **Standard Validation Interface**, allowing repositories to configure different language validators in exactly
the same way.

| Workflow                                                  | Typical Use                                                 |
| :-------------------------------------------------------- | :---------------------------------------------------------- |
| [C Linter](#c-linter)                                     | Syntax-check C sources and headers, then run cppcheck.      |
| [Dockerfile Linter](#dockerfile-linter)                   | Check Dockerfiles for best practices and common issues.     |
| [Go Linter](#go-linter)                                   | Lint a Go module with golangci-lint.                        |
| [JavaScript Linter](#javascript-linter)                   | Lint JavaScript with standard.                              |
| [Mypy](#mypy)                                             | Type-check Python code with mypy.                           |
| [Perl Linter](#perl-linter)                               | Analyse Perl source code for syntax and quality issues.     |
| [PHP Linter](#php-linter)                                 | Analyse PHP source code for syntax and coding issues.       |
| [PowerShell Linter](#powershell-linter)                   | Lint PowerShell with PSScriptAnalyzer.                      |
| [Puppet Linter](#puppet-linter)                           | Validate Puppet manifests against best practices.           |
| [Python Code Auditor](#python-code-auditor)               | Perform comprehensive static analysis of Python projects.   |
| [Python DocString Checker](#python-docstring-checker)     | Validate Python documentation strings.                      |
| [Python Linter](#python-linter)                           | Check Python source code for linting issues.                |
| [Python Security Scanner](#python-security-scanner)       | Scan Python projects for common security vulnerabilities.   |
| [Python Style Guide Checker](#python-style-guide-checker) | Verify compliance with Python style guidelines.             |
| [Ruby Code Smell Detector](#ruby-code-smell-detector)     | Detect maintainability and design issues in Ruby code.      |
| [Ruby Linter](#ruby-linter)                               | Check Ruby source code against coding standards.            |
| [Ruff Linter](#ruff-linter)                               | Lint Python code with Ruff (`ruff check`).                  |
| [Rust Linter](#rust-linter)                               | Lint a Cargo package with rustfmt and Clippy.               |
| [Shell Script Linter](#shell-script-linter)               | Analyse shell scripts for portability and scripting issues. |

Every workflow in this table except [Go Linter](#go-linter) and [Rust Linter](#rust-linter):

-   use the Standard Validation Interface;
-   require only `contents: read`;
-   require no secrets;
-   execute a shared **lupaxa-cicd-toolbox** validation pipeline (`src/pipeline.sh`);
-   fail with a GitHub annotation if that pipeline cannot be downloaded, rather
  than treating a GitHub error page as the script.

[Go Linter](#go-linter) and [Rust Linter](#rust-linter) also require only `contents: read` and no secrets. They install the language toolchain in the job and lint the module or crate. They do not use the Standard Validation Interface or `pipeline.sh`.

## C Linter

Syntax-checks C sources (`.c`) and headers (`.h`) with gcc, then runs
[cppcheck](https://cppcheck.sourceforge.io/) on each file, via the Lupaxa
[c-lint](https://github.com/lupaxa-cicd-toolbox/c-lint) CICD Toolbox
pipeline (`src/pipeline.sh`).

Header files are parsed with `-x c-header`. cppcheck uses
`--error-exitcode=1`, so a finding fails that file. Both commands run
even when the other fails.

### Inputs

[↑ Common Inputs](#common-inputs)

### Example

```yaml
jobs:
  c:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-c-linter.yml@master
```

## Dockerfile Linter

Analyses Dockerfiles for syntax issues, security concerns and container best practices using Hadolint. This helps ensure container images are built using
modern, secure and maintainable practices.

### Inputs

[↑ Common Inputs](#common-inputs)

### Example

```yaml
jobs:
  dockerfile:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-dockerfile-linter.yml@master
```

## Go Linter

Lints a Go module with [golangci-lint](https://golangci-lint.run/) v2.16.0.
`golangci-lint fmt --diff` fails when files are not formatted (gofmt, unless
the module config selects other formatters). `golangci-lint run` then runs
the default linters: errcheck, govet, ineffassign, staticcheck, and unused.
A `.golangci.yml` in the module replaces those defaults. That file must be
a golangci-lint v2 config.

The job installs Go with `actions/setup-go` (`stable` by default). It does
not use the Standard Validation Interface or a CICD Toolbox pipeline, because
these tools take a module rather than one file. It does not run `go test`.
[Go Continuous Integration (Make)](#go-continuous-integration-make) runs `go vet` and `go test`.

### Inputs

| Input               | Description                                              |
| :------------------ | :------------------------------------------------------- |
| `go-version`        | Go version for setup-go. Defaults to `stable`.           |
| `working-directory` | Directory that contains `go.mod`. Defaults to `.`.       |
| `args`              | Extra arguments for `golangci-lint run`.                 |

### Example

```yaml
jobs:
  go:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-go-linter.yml@master
```

### Notes

`go.sum` is expected beside `go.mod` when dependency caching is used. Pass
`args: ./src/...` when the packages to lint are not the module default
(`./...`).

## JavaScript Linter

Lints JavaScript sources (`.js`, `.mjs`, `.cjs`, and `.jsx`) with
[standard](https://github.com/standard/standard) via the Lupaxa
[javascript-lint](https://github.com/lupaxa-cicd-toolbox/javascript-lint) CICD Toolbox
pipeline (`src/pipeline.sh`).

[JavaScript Continuous Integration (Make)](#javascript-continuous-integration-make) runs `node --check` and ESLint through the makefile targets.

The pipeline skips `node_modules`, `dist`, and `coverage` unless `exclude_files`
replaces that list. An empty `exclude_files` scans those directories.
GitHub-hosted `ubuntu-latest` runners already include npm, which the pipeline
uses to install standard.

### Inputs

[↑ Common Inputs](#common-inputs)

`exclude_files` defaults to `node_modules/.*|dist/.*|coverage/.*`.

### Example

```yaml
jobs:
  javascript:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-javascript-linter.yml@master
```

## Mypy

Type-checks Python source with [mypy](https://mypy.readthedocs.io/) via the Lupaxa
[mypy](https://github.com/lupaxa-cicd-toolbox/mypy) CICD Toolbox pipeline (`src/pipeline.sh`).

### Inputs

[↑ Common Inputs](#common-inputs)

### Example

```yaml
jobs:
  mypy:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-mypy.yml@master
```

## Perl Linter

Analyses Perl source code for syntax errors, style issues and maintainability concerns using the standard Perl validation pipeline.

### Inputs

[↑ Common Inputs](#common-inputs)

### Example

```yaml
jobs:
  perl:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-perl-linter.yml@master
```

## PHP Linter

Validates PHP source code for syntax errors and common coding issues, helping maintain reliable and consistent PHP projects.

### Inputs

[↑ Common Inputs](#common-inputs)

### Example

```yaml
jobs:
  php:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-php-linter.yml@master
```

## PowerShell Linter

Lints PowerShell scripts (`.ps1`), modules (`.psm1`), and manifests (`.psd1`) with
[PSScriptAnalyzer](https://github.com/PowerShell/PSScriptAnalyzer) via the Lupaxa
[powershell-linter](https://github.com/lupaxa-cicd-toolbox/powershell-linter) CICD Toolbox
pipeline (`src/pipeline.sh`).

The job fails a file on a syntax error, or on **Error** or **Warning** from PSScriptAnalyzer.
**Information** does not fail the file. A `PSScriptAnalyzerSettings.psd1` in the scanned tree
replaces the default rule set. That settings file is parsed, then skipped by the rule run.
PowerShell 7 is already on GitHub-hosted `ubuntu-latest` runners.

### Inputs

[↑ Common Inputs](#common-inputs)

### Example

```yaml
jobs:
  powershell:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-powershell-linter.yml@master
```

## Puppet Linter

Checks Puppet manifests for syntax, style and best practice compliance, helping maintain consistent and reliable infrastructure code.

### Inputs

[↑ Common Inputs](#common-inputs)

### Example

```yaml
jobs:
  puppet:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-puppet-linter.yml@master
```

## Python Code Auditor

Executes comprehensive static analysis of Python projects using multiple quality checks to identify maintainability issues beyond traditional linting.

### Inputs

[↑ Common Inputs](#common-inputs)

### Example

```yaml
jobs:
  audit:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-python-code-auditor.yml@master
```

## Python DocString Checker

Checks Python docstrings for completeness and compliance with recognised documentation standards, helping maintain well-documented APIs and libraries.

### Inputs

[↑ Common Inputs](#common-inputs)

### Example

```yaml
jobs:
  docstrings:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-python-docstring-checker.yml@master
```

## Python Linter

Analyses Python source code for syntax, style and programming issues using the standard Python linting pipeline.

### Inputs

[↑ Common Inputs](#common-inputs)

### Example

```yaml
jobs:
  pylint:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-python-linter.yml@master
```

## Python Security Scanner

Performs automated security analysis of Python projects using Bandit to identify common security vulnerabilities before deployment or release.

### Inputs

[↑ Common Inputs](#common-inputs)

### Example

```yaml
jobs:
  security:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-python-security-scanner.yml@master
```

## Python Style Guide Checker

Checks Python source code against recognised style guidelines to encourage consistent formatting and maintainable code.

### Inputs

[↑ Common Inputs](#common-inputs)

### Example

```yaml
jobs:
  style:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-python-style-guide-checker.yml@master
```

## Ruby Code Smell Detector

Analyses Ruby projects for design issues, complexity and maintainability concerns using Reek to encourage cleaner object-oriented design.

### Inputs

[↑ Common Inputs](#common-inputs)

### Example

```yaml
jobs:
  reek:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-ruby-code-smell-detector.yml@master
```

## Ruby Linter

Analyses Ruby source code using RuboCop to identify syntax, style and maintainability issues while encouraging consistent coding standards.

[Ruby Continuous Integration (Make)](#ruby-continuous-integration-make) runs RuboCop and `rake test` through the makefile targets.

### Inputs

[↑ Common Inputs](#common-inputs)

### Example

```yaml
jobs:
  ruby:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-ruby-linter.yml@master
```

## Ruff Linter

Lints Python source with [Ruff](https://docs.astral.sh/ruff/) (`ruff check`) via the Lupaxa
[ruff](https://github.com/lupaxa-cicd-toolbox/ruff) CICD Toolbox pipeline (`src/pipeline.sh`).

### Inputs

[↑ Common Inputs](#common-inputs)

### Example

```yaml
jobs:
  ruff:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-ruff-linter.yml@master
```

## Rust Linter

Checks a Cargo package or workspace with rustfmt and Clippy on the stable
toolchain. `cargo fmt --all -- --check` fails when formatting differs.
`cargo clippy --all-targets --all-features -- -D warnings` then fails on
warnings.

The job installs the toolchain with `actions-rust-lang/setup-rust-toolchain`.
It does not use the Standard Validation Interface or a CICD Toolbox
pipeline, because rustfmt and Clippy take a package or workspace rather
than one file. It does not run `cargo test`.
[Rust Continuous Integration (Make)](#rust-continuous-integration-make) runs Clippy and `cargo test`.

### Inputs

| Input               | Description                                              |
| :------------------ | :------------------------------------------------------- |
| `toolchain`         | Rust toolchain to install. Defaults to `stable`.         |
| `working-directory` | Directory that contains `Cargo.toml`. Defaults to `.`.   |
| `clippy-args`       | Arguments after `cargo clippy`. Default denies warnings. |

### Example

```yaml
jobs:
  rust:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-rust-linter.yml@master
```

## Shell Script Linter

Analyses shell scripts for syntax errors, portability issues and common scripting mistakes using ShellCheck.

### Inputs

[↑ Common Inputs](#common-inputs)

### Example

```yaml
jobs:
  shellcheck:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-shell-script-linter.yml@master
```

[↑ Back to Contents](#contents)

# Security

Security workflows help identify vulnerabilities in source code, repository configuration and GitHub Actions workflows.

These workflows are intended to complement the language-specific validation workflows by focusing on security posture rather than coding style or correctness.

| Workflow                                            | Typical Use                                                                    |
| :-------------------------------------------------- | :----------------------------------------------------------------------------- |
| [Code Analysis](#code-analysis)                     | Identify security vulnerabilities and code quality issues using GitHub CodeQL. |
| [GitHub Actions Security](#github-actions-security) | Verify GitHub Actions workflows follow security best practices.                |
| [Secrets Scanner](#secrets-scanner)                 | Detect exposed secrets and credentials in repositories.                        |

## Code Analysis

Performs static application security testing using GitHub CodeQL. The workflow analyses supported programming languages for security vulnerabilities,
reliability issues and code quality problems before publishing results to GitHub Code Scanning.

Unlike the validation workflows, Code Analysis uses GitHub's native Code Scanning platform and publishes results directly into the repository's Security tab.

### Features

- Multi-language analysis.
- GitHub CodeQL.
- Security & Quality query suite.
- Automatic project build.
- Native GitHub Code Scanning integration.
- Optional Slack notifications for new, fixed, and reappeared Code Scanning alerts.

### Inputs

| Input                 | Description                                                                 | Default |
| :-------------------- | :-------------------------------------------------------------------------- | :------ |
| `languages`           | Comma-separated list of CodeQL languages to analyse.                        | —       |
| `slack_notifications` | Enable Slack notifications for CodeQL alert changes when a webhook is set.  | `true`  |

### Secrets

| Secret                     | Description                                                          | Required |
| :------------------------- | :------------------------------------------------------------------- | :------- |
| `SLACK_CODEQL_WEBHOOK_URL` | Slack Incoming Webhook URL for CodeQL alert lifecycle notifications. | No       |
| `slack_webhook_url`        | Optional alias for `SLACK_CODEQL_WEBHOOK_URL`.                       | No       |

Notifications are sent only when `slack_notifications` is `true`, the webhook
secret is present, and the workflow is analysing the repository default branch.
Unchanged open alerts are not re-notified. Slack delivery failures never fail
CodeQL.

Callers **must pass `SLACK_CODEQL_WEBHOOK_URL` explicitly**. `secrets: inherit`
does not work across organisations, and most Lupaxa repos call this reusable
workflow from a different org than `the-lupaxa-project`. Prefer
`SLACK_CODEQL_WEBHOOK_URL` over the `slack_webhook_url` alias.

### Additional Permissions

```yaml
actions: read
security-events: write
```

### Example

```yaml
jobs:
  code-analysis:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-code-analysis.yml@master
    with:
      languages: python
      slack_notifications: true
    secrets:
      SLACK_CODEQL_WEBHOOK_URL: ${{ secrets.SLACK_CODEQL_WEBHOOK_URL }}
```

### Notes

Results are published directly to GitHub Code Scanning where they can be reviewed alongside other repository security findings.

## GitHub Actions Security

Reviews GitHub Actions workflows to ensure third-party actions are pinned to immutable commit SHAs and comply with The Lupaxa Project's workflow security
standards.

### Features

- SHA pin verification.
- Repository allow-list support.
- Dry-run mode.
- Pull Request friendly.

### Inputs

| Input        | Description                                                  |
| :----------- | :----------------------------------------------------------- |
| `allow_list` | Additional repositories permitted to use non-SHA references. |
| `dry_run`    | Report issues without failing the workflow.                  |

### Additional Permissions

```yaml
pull-requests: write
```

### Example

```yaml
jobs:
  workflow-security:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-github-actions-security.yml@master
```

### Notes

Repositories within **The Lupaxa Project** are automatically trusted where appropriate, allowing reusable workflows from this repository to be consumed
without triggering validation failures.

## Secrets Scanner

Scans repositories and Git history for exposed credentials, API keys and other sensitive information using TruffleHog, helping prevent accidental secret
disclosure.

Unlike the validation workflows, Secrets Scanner analyses repository history as well as the working tree to identify verified and potential secrets.

### Features

- Repository scanning.
- Incremental Pull Request scanning.
- Full repository history support.
- Configurable TruffleHog arguments.

### Inputs

| Input        | Description                      |
| :----------- | :------------------------------- |
| `path`       | Repository path to scan.         |
| `base`       | Base Git reference.              |
| `head`       | Head Git reference.              |
| `extra_args` | Additional TruffleHog arguments. |

### Additional Permissions

```yaml
pull-requests: read
```

### Example

```yaml
jobs:
  secrets:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-secrets-scanner.yml@master
```

### Notes

The repository is checked out with the complete Git history to allow TruffleHog to perform historical secret detection where appropriate.

[↑ Back to Contents](#contents)

# Documentation

Documentation workflows build and publish project documentation.

| Workflow                                          | Typical Use                                                                |
| :------------------------------------------------ | :------------------------------------------------------------------------- |
| [MkDocs Site Publisher](#mkdocs-site-publisher)   | Build and publish MkDocs documentation to GitHub Pages.                    |
| [MkDocs Site Validator](#mkdocs-site-validator)   | Build MkDocs documentation strictly and optionally lint Markdown sources.  |

## MkDocs Site Publisher

Builds MkDocs documentation sites and publishes them to GitHub Pages using a consistent deployment pipeline. The workflow simplifies documentation publishing
while ensuring repeatable builds.

### Features

- Requires `mkdocs.yml` or `mkdocs.yaml` in the repository root.
- Python environment setup.
- Dependency installation, with a PyPI outage annotated as an infrastructure failure.
- Strict MkDocs build.
- GitHub Pages deployment.
- Optional cleanup of previous deployments. A failed cleanup does not block the deploy.

### Inputs

| Input            | Description                                                 | Default |
| :--------------- | :---------------------------------------------------------- | :------ |
| `python-version` | Python version used during the build.                       | `3.13`  |
| `cleanup`        | Remove previous GitHub Pages deployments before publishing. | `true`  |

### Additional Permissions

```yaml
contents: read
pages: write
deployments: write
id-token: write
```

### Example

```yaml
jobs:
  documentation:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-mkdocs-site-publisher.yml@master
```

### Notes

The job fails immediately when neither `mkdocs.yml` nor `mkdocs.yaml` is in the repository root.
If a `requirements.txt` is present it is installed; otherwise the workflow installs `mkdocs==1.6.1` and `mkdocs-material==9.8.3`.
A PyPI failure is annotated as an infrastructure problem, not a documentation failure.
A failed Pages cleanup does not stop the deploy.

## MkDocs Site Validator

Validates MkDocs documentation sites without publishing. Performs a strict MkDocs build and optionally runs `markdownlint-cli2` against documentation sources.

### Features

- Requires `mkdocs.yml` or `mkdocs.yaml` in the repository root.
- Python environment setup.
- Dependency installation (`requirements.txt` when present, otherwise `mkdocs==1.6.1` and `mkdocs-material==9.8.3`). A PyPI failure is annotated as an infrastructure problem.
- Strict MkDocs build (`mkdocs build --strict`).
- Optional Markdown linting. An npm registry failure while installing `markdownlint-cli2` is annotated as an infrastructure problem.

### Inputs

| Input                      | Description                                                      |
| :------------------------- | :--------------------------------------------------------------- |
| `python-version`           | Python version used during the build (default: `3.13`).          |
| `lint-markdown`            | Run markdownlint after a successful build (default: `true`).     |
| `markdown-glob`            | Glob passed to markdownlint (default: `mkdocs/**/*.md`).         |
| `markdownlint-config`      | Path to markdownlint config (default: `.markdownlint.yml`).      |
| `markdownlint-cli-version` | `markdownlint-cli2` version to install (default: `0.25.0`).      |
| `node-version`             | Node.js version used for markdownlint (default: `24`).           |

### Example

```yaml
jobs:
  validate:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-mkdocs-site-validator.yml@master
    with:
      python-version: "3.13"
```

### Notes

The job fails immediately when neither `mkdocs.yml` nor `mkdocs.yaml` is in the repository root.
When `lint-markdown` is enabled and the configured markdownlint config file is missing, markdownlint runs with its default rules instead of failing only because that config is absent.

[↑ Back to Contents](#contents)

# Release Management

Release Management workflows automate project releases and dependency maintenance.

| Workflow                                                | Typical Use                                                              |
| :------------------------------------------------------ | :----------------------------------------------------------------------- |
| [GitHub Release Generator](#github-release-generator)   | Create releases from tags with short fixed bodies (no commit dump).      |
| [Python Dependency Updater](#python-dependency-updater) | Check Python dependencies for available updates.                         |
| [Python Package Publisher](#python-package-publisher)   | Deprecated for Trusted Publishing — inline hatch + pypi-publish instead. |

## GitHub Release Generator

Automatically creates GitHub Releases from repository tags, resolving the
version/title. The release body uses short fixed text (no commit dump). Use
GitHub's built-in compare control for diffs. Bodies:

- `v0.1.0` / `0.1.0` → `Initial Release.`
- `v1.0.0` / `1.0.0` → `Initial Production Release.`
- stable `> 0.1.0` and `< 1.0.0` → `Incremental Release.`
- stable `> 1.0.0` → `Incremental Production Release.`
- `vX.Y.Z-rcN` → `Release Candidate N.` (e.g. `v1.2.3-rc2` → `Release Candidate 2.`)
- `vX.Y.Z-devN` → `Development Release N.`
- otherwise empty (e.g. below `0.1.0`)

Suffix tags (`-rc` / `-dev`) take precedence over the stable
milestone / incremental rules. Callers choose the release mode through the
`draft` and `prerelease` inputs.

### Features

- Automatic version detection.
- Fixed milestone / incremental / suffix release bodies (no commit dump).
- Draft releases (mutable until published). A new GitHub Action uses `draft: true` on the first stable `vX.Y.Z` release so the Marketplace listing can be published in the UI.
- Pre-release support.
- Custom release names.
- Optional GitHub token.

### Inputs

| Input          | Description                           |
| :------------- | :------------------------------------ |
| `tag`          | Tag to release.                       |
| `release_name` | Override the generated release title. |
| `draft`        | Create a draft release.               |
| `prerelease`   | Publish as a pre-release.             |

### Release Modes

| Mode        | `draft` | `prerelease` | Typical tag pattern   | Purpose                                       |
| :---------- | :-----: | :----------: | :-------------------- | :-------------------------------------------- |
| Draft       | `true`  | `false`      | `v1.2.3`              | New GitHub Action Marketplace listing.        |
| Test / RC   | `false` | `true`       | `v1.2.3-rc1`          | Published pre-release for integration checks. |
| Stable      | `false` | `false`      | `v1.2.3`              | Final published release.                      |

In this repository the local callers are:

| Local workflow                     | Mode   | Trigger                                              |
| :--------------------------------- | :----- | :--------------------------------------------------- |
| `local-generate-test-release.yml`  | Test   | Tag `vX.Y.Z-rcN`                                     |
| `local-generate-release.yml`       | Stable | Tag `vX.Y.Z` (excludes `-rc` suffixes)               |

### Additional Permissions

```yaml
contents: write
```

### Optional Secrets

```text
github_token
```

### Example — Stable Release

```yaml
jobs:
  release:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-github-release-generator.yml@master
    with:
      draft: false
      prerelease: false
```

### Example — Test / Pre-release

```yaml
jobs:
  release:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-github-release-generator.yml@master
    with:
      draft: false
      prerelease: true
```

### Example — Draft Release

```yaml
jobs:
  release:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-github-release-generator.yml@master
    with:
      tag: v1.2.3
      draft: true
      prerelease: false
```

### Notes

- If no tag is supplied, the workflow automatically determines the version from the triggering Git reference.
- Draft releases remain editable until published. A new GitHub Action sets `draft: true` on the stable release so the Marketplace checkbox can be ticked in the UI before publish. After that listing exists, stable releases publish immediately.
- Recommended sequence: push `vX.Y.Z-rc1` (test), then push the stable `vX.Y.Z` tag when ready.

## Python Dependency Updater

Checks Python projects for outdated dependencies using automated dependency analysis, helping repositories remain current with the latest package releases.

### Inputs

[↑ Common Inputs](#common-inputs)

### Example

```yaml
jobs:
  dependencies:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-python-dependency-updater.yml@master
```

## Python Package Publisher

> [!WARNING]
> **Do not use this reusable workflow for PyPI or TestPyPI Trusted Publishing.**
> GitHub OIDC sets `job_workflow_ref` to the reusable workflow, and PyPI does not
> accept reusable workflows as Trusted Publishers. Inline the hatch build and
> `pypa/gh-action-pypi-publish` steps in the consumer release workflow
> (for example `generate-release.yml` / `generate-test-release.yml`).
> See [PyPI troubleshooting](https://docs.pypi.org/trusted-publishers/troubleshooting/#reusable-workflows-on-github)
> and [pypa/gh-action-pypi-publish#166](https://github.com/pypa/gh-action-pypi-publish/issues/166).

The reusable job now **stops immediately** with that error. It does not build
or upload. Lupaxa release workflows must inline publish.

### Features

- Fails before checkout, build, or upload.
- Explains why Trusted Publishing cannot use this reusable workflow.

`python-version`, `repository-url`, and `verbose` are still declared so existing callers keep validating. The job ignores them.

### Additional Permissions

The reusable job declares `contents: read` and `id-token: write` and does not use them, because it exits first. The inline publish job below needs `id-token: write`.

### Required pattern — inline Trusted Publishing (Production PyPI)

```yaml
jobs:
  build-and-publish:
    name: Build and upload to PyPI
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@…  # pin
      - uses: actions/setup-python@…  # pin
        with:
          python-version: "3.13"
      - run: |
          python -m pip install --upgrade pip
          pip install hatch
          hatch build
      - uses: pypa/gh-action-pypi-publish@…  # pin
        with:
          verbose: true
```

Register the **consumer** workflow filename (for example `generate-release.yml`) as the
Trusted Publisher on PyPI — not a reusable under `the-lupaxa-project/workflows`.

### Notes

- The inline publish job must grant `id-token: write` (and typically `contents: write` when that same workflow also creates GitHub Releases). Calling this reusable workflow does not publish.
- Pair with [GitHub Release Generator](#github-release-generator) for tag-driven stable (`vX.Y.Z`) and test (`vX.Y.Z-rcN`) releases.

[↑ Back to Contents](#contents)

# Repository Automation

Repository Automation workflows manage repositories, Issues, Pull Requests, workflow runs and external integrations.

| Workflow                                                                 | Typical Use                                                   |
| :----------------------------------------------------------------------- | :------------------------------------------------------------ |
| [Dependabot Manager](#dependabot-manager)                                | Automatically manage Dependabot Pull Requests.                |
| [First-Time Contributor Greetings](#first-time-contributor-greetings)    | Welcome new contributors with automated messages.             |
| [Stale Issue & Pull Request Handler](#stale-issue--pull-request-handler) | Automatically manage inactive Issues and Pull Requests.       |
| [Workflow Clean Up](#workflow-clean-up)                                  | Remove obsolete workflow runs and artifacts.                  |
| [Workflow History Purge](#workflow-history-purge)                        | Permanently delete completed GitHub Actions workflow history. |
| [Workflow Notifier](#workflow-notifier)                                  | Send workflow status notifications to Slack.                  |
| [Workflow Scheduler Test](#workflow-scheduler-test)                      | Verify scheduled GitHub Actions workflows execute correctly.  |
| [Workflow Summary](#workflow-summary)                                    | Generate summaries of GitHub Actions workflow runs.           |

## Dependabot Manager

Automatically manages Pull Requests created by Dependabot by applying labels, approving updates and merging eligible dependency changes according to the
configured repository policy.

### Features

- Automatic approval of patch and minor updates. A refused approval is a warning; the merge still continues.
- Automatic merge of patch and minor updates, with a retry while GitHub is still computing mergeability.
- Rebase when the pull request is behind. A missing rebase token fails that step.
- Major updates are commented and labelled, and are not auto-merged.
- Dependabot-only execution.

### Inputs

| Input                 | Description                                                            | Default                      |
| :-------------------- | :--------------------------------------------------------------------- | :--------------------------- |
| `auto-approve`        | Approve patch and minor updates.                                       | `true`                       |
| `auto-merge`          | Merge patch and minor updates.                                         | `true`                       |
| `handle-major`        | Comment and label major updates without merging them.                  | `true`                       |
| `label-auto-approve`  | Label applied to auto-approved pull requests.                          | `dependabot: auto approve`   |
| `label-auto-merge`    | Label applied to auto-merged pull requests.                            | `dependabot: auto merge`     |
| `label-manual-merge`  | Label applied to major updates that need a manual merge.               | `dependabot: manual merge`   |

### Secrets

| Secret                    | Description                                                                                      |
| :------------------------ | :----------------------------------------------------------------------------------------------- |
| `DEPENDABOT_REBASE_TOKEN` | User token with push access. Used only to comment `@dependabot rebase`. Pass it explicitly.      |

### Additional Permissions

```yaml
contents: write
pull-requests: write
```

### Example

```yaml
jobs:
  dependabot:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-dependabot-manager.yml@master
    secrets:
      DEPENDABOT_REBASE_TOKEN: ${{ secrets.DEPENDABOT_REBASE_TOKEN }}
```

### Notes

This workflow only executes when the triggering actor is `dependabot[bot]` and the event is a pull request.
Pass `DEPENDABOT_REBASE_TOKEN` explicitly. `secrets: inherit` does not work across organisations.
If the pull request is behind its base and that token is missing, the rebase step fails.
If GitHub refuses the approval, the job warns and still attempts the merge.
The default `GITHUB_TOKEN` often cannot approve a pull request opened by the same workflow.

## First-Time Contributor Greetings

Automatically posts friendly welcome messages when contributors open their first Issue or Pull Request. The workflow provides a consistent onboarding
experience while encouraging community participation.

### Features

- Separate Issue and Pull Request messages.
- Configurable welcome text.
- Uses GitHub's official First Interaction Action.

### Inputs

| Input           | Description                                    | Default                                                                                          |
| :-------------- | :--------------------------------------------- | :----------------------------------------------------------------------------------------------- |
| `issue-message` | Welcome message posted to first Issues.        | `Thank you for raising your first issue - all contributions to this project are welcome!`        |
| `pr-message`    | Welcome message posted to first Pull Requests. | `Thank you for raising your first pull request - all contributions to this project are welcome!` |

### Required Secrets

```text
repo-token
```

### Additional Permissions

```yaml
issues: write
pull-requests: write
```

### Example

```yaml
jobs:
  greetings:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-first-time-contributor-greetings.yml@master
    secrets:
      repo-token: ${{ secrets.GITHUB_TOKEN }}
```

## Stale Issue & Pull Request Handler

Identifies inactive Issues and Pull Requests, applies configurable stale labels, notifies contributors and optionally closes abandoned discussions according to
repository policy.

### Features

- Independent Issue and Pull Request policies.
- Configurable stale and close periods.
- Custom notification messages.
- Configurable labels.
- Label-based exemptions.

### Inputs

| Input                      | Description                                                                 | Default                                                                                                                                  |
| :------------------------- | :-------------------------------------------------------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------- |
| `stale-issue-message`      | Message when an issue becomes stale.                                        | `This issue is stale because it has been open 30 days with no activity. Remove stale label or comment or this will be closed in 5 days.` |
| `close-issue-message`      | Message when an issue is closed as stale.                                   | `This issue was closed because it has been stalled for 5 days with no activity.`                                                         |
| `days-before-issue-stale`  | Number of days before an issue is marked stale.                             | `30`                                                                                                                                     |
| `days-before-issue-close`  | Number of days after staleness before an issue is closed.                   | `5`                                                                                                                                      |
| `stale-issue-label`        | Label applied to stale issues.                                              | `state: stale`                                                                                                                           |
| `close-issue-label`        | Label applied to issues closed due to staleness.                            | `resolution: closed`                                                                                                                     |
| `exempt-issue-labels`      | Comma-separated list of labels that exempt issues from staleness.           | `state: blocked,state: keep`                                                                                                             |
| `stale-pr-message`         | Message when a pull request becomes stale.                                  | `This PR is stale because it has been open 45 days with no activity. Remove stale label or comment or this will be closed in 10 days.`   |
| `close-pr-message`         | Message when a pull request is closed as stale.                             | `This PR was closed because it has been stalled for 10 days with no activity.`                                                           |
| `days-before-pr-stale`     | Number of days before a pull request is marked stale.                       | `45`                                                                                                                                     |
| `days-before-pr-close`     | Number of days after staleness before a pull request is closed.             | `10`                                                                                                                                     |
| `stale-pr-label`           | Label applied to stale pull requests.                                       | `state: stale`                                                                                                                           |
| `close-pr-label`           | Label applied to pull requests closed due to staleness.                     | `resolution: closed`                                                                                                                     |
| `exempt-pr-labels`         | Comma-separated list of labels that exempt pull requests from staleness.    | `state: blocked,state: keep`                                                                                                             |

### Additional Permissions

```yaml
issues: write
pull-requests: write
```

### Example

```yaml
jobs:
  stale:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-stale-issue-and-pull-request-handler.yml@master
```

### Notes

The workflow is built on GitHub's official `actions/stale` action while exposing a consistent configuration model across repositories.
The reusable job declares an optional `slack_webhook_url` secret and does not use it. Callers that want Slack results should add Workflow Notifier.

## Workflow Summary

Generates concise Markdown summaries of GitHub Actions workflow runs and optionally uploads them as workflow artifacts for later review.

### Features

- Markdown summary generation.
- Artifact upload.
- Configurable retention period.
- Ignore selected jobs.

### Inputs

| Input                     | Description                                                     | Default |
| :------------------------ | :-------------------------------------------------------------- | :------ |
| `ignore_jobs`             | Jobs excluded from the summary.                                 | `""`    |
| `upload_artifact`         | Upload the generated report.                                    | `true`  |
| `artifact_retention_days` | Artifact retention period.                                      | `90`    |
| `api_retries`             | Number of retries for transient GitHub API failures.            | `"3"`   |
| `jobs_to_fetch`           | Number of workflow jobs to fetch per GitHub API page.           | `"100"` |

### Additional Permissions

```yaml
actions: read
```

### Example

```yaml
jobs:
  summary:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-workflow-summary.yml@master
```

## Workflow Notifier

Sends configurable Slack notifications summarising GitHub Actions workflow execution, helping teams monitor automation activity and quickly identify failures.

### Features

- Slack notifications.
- Notify on selected workflow results.
- Optional per-job reporting.
- Optional commit message inclusion.
- Ignore selected jobs.
- Automatic suppression for unsupported events.

### Inputs

| Input                    | Description                                              | Default  |
| :----------------------- | :------------------------------------------------------- | :------- |
| `notify_on_results`      | Workflow results that should trigger a notification.     | `all`    |
| `include_jobs`           | Include individual job results in the notification.      | `true`   |
| `include_commit_message` | Include the triggering commit message.                   | `true`   |
| `ignore_jobs`            | Comma-separated list of jobs to exclude from the report. | `""`     |
| `api_retries`            | Number of retries for transient GitHub API failures.     | `"3"`    |

### Additional Permissions

```yaml
actions: read
```

### Required Secrets

```text
slack_webhook_url
```

### Example

```yaml
jobs:
  notify:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-workflow-notifier.yml@master
    secrets:
      slack_webhook_url: ${{ secrets.SLACK_WEBHOOK_URL }}
```

### Notes

Notifications are automatically suppressed for unsupported events, including external fork Pull Requests and Dependabot Pull Requests, preventing unnecessary
notifications while maintaining repository security.

A failed or timed-out job is the workflow result even when fail-fast cancels the other matrix jobs. A run that is only cancelled stays cancelled.

## Workflow Clean Up

Maintains GitHub Actions workflow runs and artifacts using a simple retention-based cleanup policy.

This workflow is intended for routine scheduled maintenance. It removes old completed workflow runs, optionally removes runs whose workflow file no longer
exists, optionally deletes old workflow artifacts and preserves a small number of recent successful representative runs for each workflow on the configured branch.

### Typical Use

- Keep GitHub Actions history manageable.
- Remove old completed workflow runs.
- Remove runs from deleted or renamed workflow files.
- Delete old workflow artifacts.
- Preserve recent successful workflow history for reference.
- Produce a Markdown cleanup report.

### Features

- Retention-based workflow run cleanup.
- Optional artifact cleanup.
- Optional obsolete workflow run removal.
- Preserves the latest successful runs per workflow on the configured branch.
- Optional deletion of old skipped and neutral runs.
- Dry-run mode.
- Workflow run and artifact delete limits.
- Configurable delay between delete requests.
- Retry support for transient GitHub API failures.
- Configurable progress output and verbosity.
- Markdown report generation.
- Optional report artifact upload.

### Inputs

| Input                            | Description                                                                           |
| :------------------------------- | :------------------------------------------------------------------------------------ |
| `retention_days`                 | Delete completed workflow runs older than this many days.                             |
| `artifact_retention_days`        | Delete artifacts older than this many days when artifact cleanup is enabled.          |
| `dry_run`                        | Report what would be deleted without deleting anything.                               |
| `cleanup_artifacts`              | Also delete old repository workflow artifacts.                                        |
| `remove_obsolete`                | Remove completed workflow runs whose workflow file no longer exists.                  |
| `preserve_branch`                | Branch used when preserving representative successful workflow runs.                  |
| `keep_last_n_successful`         | Number of recent successful completed runs to keep per workflow on `preserve_branch`. |
| `delete_skipped`                 | Delete skipped runs when they are older than the retention period.                    |
| `delete_neutral`                 | Delete neutral runs when they are older than the retention period.                    |
| `max_deletes_per_run`            | Maximum workflow runs to delete in one cleanup execution. Use `0` for unlimited.      |
| `max_artifact_deletes_per_run`   | Maximum artifacts to delete in one cleanup execution. Use `0` for unlimited.          |
| `delete_sleep_seconds`           | Seconds to sleep between delete calls to reduce API throttling risk.                  |
| `progress_every`                 | Print progress after this many inspected workflow runs. Use `0` to disable.           |
| `verbosity`                      | Log verbosity. Use `quiet`, `normal` or `verbose`.                                    |
| `api_retries`                    | Number of retries for transient GitHub API failures.                                  |
| `upload_report_artifact`         | Upload the generated Markdown cleanup report as a workflow artifact.                  |
| `report_artifact_retention_days` | Number of days to retain the uploaded cleanup report artifact.                        |

### Additional Permissions

```yaml
actions: write
```

### Example

```yml
jobs:
  cleanup:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-workflow-clean-up.yml@master
```

### Notes

- This workflow is designed for routine scheduled maintenance.
- Dry-run mode should be used when introducing the workflow to a repository.
- The currently running workflow run is always preserved.
- This workflow is not intended to purge all workflow history.
- Use Workflow History Purge when a repository-wide reset of Actions history is required.

## Workflow History Purge

Permanently deletes completed GitHub Actions workflow runs from a repository.

Unlike **Workflow Clean Up**, which applies configurable retention policies, **Workflow History Purge** is intended for one-off administrative tasks where all
historical workflow runs should be removed. Typical use cases include preparing template repositories, clearing test history or resetting repositories before
publication.

### Typical Use

- Remove historical workflow runs.
- Reset GitHub Actions history.
- Prepare template repositories.
- Remove test and development workflow history.
- Start a project with a clean workflow history.

### Features

- Deletes all completed workflow runs.
- Automatically skips active and queued workflow runs.
- Dry-run mode enabled by default.
- Configurable deletion limit.
- Configurable delay between API requests.
- Automatic retry of transient GitHub API failures.
- Configurable verbosity levels.
- Produces a detailed execution summary.
- Built-in confirmation safeguards for destructive operations.

### Inputs

| Input           | Description                                                                 |
| :-------------- | :-------------------------------------------------------------------------- |
| `dry_run`       | Report what would be deleted without deleting workflow runs.                |
| `limit`         | Maximum number of completed workflow runs to delete. Use `0` for unlimited. |
| `delay_seconds` | Delay between delete requests in seconds.                                   |
| `verbosity`     | Output verbosity (`0` = summary, `1` = progress, `2` = detailed).           |
| `retries`       | Number of retries for transient GitHub API failures.                        |
| `confirm`       | Confirms destructive deletion when `dry_run` is disabled.                   |

### Default Permissions

```yaml
actions: write
contents: read
```

### Required Secrets

None.

### Example

```yaml
jobs:
  workflow-history-purge:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-workflow-history-purge.yml@master
    with:
      dry_run: true
```

### Notes

- This workflow permanently deletes GitHub Actions workflow history.
- The currently executing workflow cannot be deleted and is automatically skipped.
- Active and queued workflow runs are automatically skipped.
- Dry-run mode is enabled by default.
- A confirmation flag is required before destructive deletion is permitted.
- This workflow is intended for occasional administrative use rather than routine repository maintenance.

[↑ Back to Contents](#contents)

## Workflow Scheduler Test

Provides a lightweight diagnostic workflow for confirming that scheduled GitHub Actions workflows are executing correctly and that runner environments are
operating as expected.

### Features

- Displays workflow metadata.
- Displays runner information.
- Displays execution time.
- Displays GitHub context.
- Lightweight diagnostic output.

### Example

```yaml
jobs:
  scheduler-test:
    uses: the-lupaxa-project/workflows/.github/workflows/reusable-workflow-scheduler-test.yml@master
```

[↑ Back to Contents](#contents)

# Frequently Asked Questions

## Can multiple reusable workflows be used together?

Yes.

Repositories commonly combine multiple reusable workflows within a single GitHub Actions workflow, with each reusable workflow responsible for a specific
task.

For example, a repository might execute:

- Markdown Linter
- YAML Linter
- Python Continuous Integration
- Secrets Scanner

as independent jobs within the same workflow.

## Why do so many workflows look similar?

Many workflows share the **Standard Validation Interface** and delegate execution to shared **[lupaxa-cicd-toolbox](https://github.com/lupaxa-cicd-toolbox)** pipelines (`src/pipeline.sh`).

This consistency reduces the learning curve and simplifies adoption across multiple repositories.

## Do I need to use every workflow?

No.

Each reusable workflow is independent.

Repositories should enable only those workflows appropriate for their language, tooling and automation requirements.

## Can workflow behaviour be customised?

Yes.

Most workflows expose configurable inputs allowing behaviour to be customised without modifying the reusable workflow itself.

## Why are GitHub Actions pinned to commit SHAs?

Pinning actions to immutable commit SHAs improves reproducibility and helps protect repositories against supply-chain attacks.

This is the standard followed throughout **The Lupaxa Project**.

[↑ Back to Contents](#contents)

# Best Practices

The following recommendations have evolved from the practical use of these workflows across repositories within **The Lupaxa Project**.

Following these guidelines will help keep repository workflows consistent, maintainable and secure.

## Keep Calling Workflows Small

A repository workflow should primarily determine **when** automation runs.

The implementation should remain within the reusable workflow wherever practical.

For example, repository workflows should generally contain:

- Trigger definitions.
- Branch and path filters.
- Permissions.
- Calls to reusable workflows.

Avoid duplicating implementation across multiple repositories.

## Use the Minimum Number of Workflows

Not every repository requires every workflow.

Choose only those workflows that provide value for the technologies used by the repository.

For example:

| Repository Type | Recommended Workflows                                                                      |
| :-------------- | :----------------------------------------------------------------------------------------- |
| Documentation   | Markdown Linter, YAML Linter, Link Checker, MkDocs Site Publisher, MkDocs Site Validator   |
| Go Module       | Go CI (Make), Go Linter, Code Analysis                                                     |
| JavaScript      | JavaScript CI (Make), JavaScript Linter, Code Analysis                                     |
| Puppet Module   | Puppet Linter, Markdown Linter, YAML Linter                                                |
| Python Library  | Python CI, Python Linter, Python Security Scanner, Code Analysis, Python Package Publisher |
| Ruby Gem        | Ruby CI (Make), Ruby Linter, Code Analysis                                                 |
| Rust Crate      | Rust CI (Make), Rust Linter, Code Analysis                                                 |
| Shell Utilities | Shell Script Linter, Markdown Linter, Secrets Scanner                                      |

## Prefer Reusable Workflows

If several repositories perform the same automation, prefer implementing it once as a reusable workflow rather than maintaining multiple copies.

Benefits include:

- Reduced duplication.
- Easier maintenance.
- Consistent behaviour.
- Faster rollout of improvements.
- Consistent security practices.

## Introduce Validation Gradually

Many validation workflows support the `report_only` option.

When introducing a new validation workflow to an existing repository, consider enabling report-only mode initially to identify issues before enforcing them.

Once the repository is compliant, report-only mode can be disabled to enforce validation as part of Continuous Integration.

## Review Workflow Permissions

Although reusable workflows request only the permissions they require, calling workflows should avoid granting broader permissions unless genuinely necessary.

Following the principle of least privilege reduces the impact of accidental configuration errors.

## Keep Workflow References Current

Repositories should periodically update the version of the reusable workflows they consume.

Doing so ensures repositories benefit from:

- Bug fixes.
- Security improvements.
- Performance enhancements.
- New features.

## Schedule Maintenance Workflows

Repository maintenance workflows are most effective when executed on a schedule.

Examples include:

- Workflow Clean Up
- Stale Issue & Pull Request Handler
- Secrets Scanner
- Code Analysis

Running these workflows regularly helps keep repositories healthy without requiring manual intervention.

## Monitor Workflow Results

Treat workflow failures as opportunities to improve the repository.

Validation workflows are designed to identify issues early, allowing problems to be resolved before they reach production or a public release.

[↑ Back to Contents](#contents)

# Workflow Relationships

The reusable workflows complement one another and are intended to be combined where appropriate.

A typical repository might use the following workflow stack.

```text
Repository
│
├── Repository Quality
│   ├── Citation Validator
│   ├── JSON Validator
│   ├── Link Checker
│   ├── Makefile Linter
│   ├── Markdown Linter
│   └── YAML Linter
│
├── Continuous Integration
│   ├── Python Continuous Integration
│   ├── Python Continuous Integration (Make)
│   ├── Go Continuous Integration (Make)
│   ├── JavaScript Continuous Integration (Make)
│   ├── Ruby Continuous Integration (Make)
│   └── Rust Continuous Integration (Make)
│
├── Language Analysis
│   ├── C Linter
│   ├── Dockerfile Linter
│   ├── Go Linter
│   ├── JavaScript Linter
│   ├── Mypy
│   ├── Perl Linter
│   ├── PHP Linter
│   ├── PowerShell Linter
│   ├── Puppet Linter
│   ├── Python Code Auditor
│   ├── Python DocString Checker
│   ├── Python Linter
│   ├── Python Security Scanner
│   ├── Python Style Guide Checker
│   ├── Ruby Code Smell Detector
│   ├── Ruby Linter
│   ├── Ruff Linter
│   ├── Rust Linter
│   └── Shell Script Linter
│
├── Security
│   ├── Code Analysis
│   ├── GitHub Actions Security
│   └── Secrets Scanner
│
├── Documentation
│   ├── MkDocs Site Publisher
│   └── MkDocs Site Validator
│
├── Release Management
│   ├── GitHub Release Generator
│   ├── Python Dependency Updater
│   └── Python Package Publisher
│
└── Repository Automation
    ├── Dependabot Manager
    ├── First-Time Contributor Greetings
    ├── Stale Issue & Pull Request Handler
    ├── Workflow Clean Up
    ├── Workflow History Purge
    ├── Workflow Notifier
    ├── Workflow Scheduler Test
    └── Workflow Summary
```

Repositories are free to adopt only those workflows that are appropriate for their requirements.

[↑ Back to Contents](#contents)

# Further Reading

For additional information about The Lupaxa Project, refer to:

- `README.md`
- `LICENCE`
- The organisation-wide documentation maintained in the `.github` repository.

Further information about GitHub Actions is available from the official GitHub documentation.

[↑ Back to Contents](#contents)

<a href="https://github.com/the-lupaxa-project">
    <img src="https://raw.githubusercontent.com/the-lupaxa-project/brand-assets/master/logos/components/footer.svg" alt="The Lupaxa Project Footer" width="100%" />
</a>
