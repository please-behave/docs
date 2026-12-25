# Docs

[![build](https://github.com/please-behave/docs/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/please-behave/docs/actions/workflows/ci.yml) [![license](https://img.shields.io/badge/license-PolyForm%20Noncommercial%201.0.0-3949ab.svg)](https://polyformproject.org/licenses/noncommercial/1.0.0/)

This repository contains the user documentation for Please Behave. Read the [published documentation](https://please-behave.github.io/docs/).

The book is for the people who use Please Behave: it explains what it does, how to
read the cockpit and how to connect repositories, write rules and make them
mandatory. How to run the server is described in the
[platform repository](https://github.com/please-behave/platform). The files that the
book shows are in [`examples/`](examples/).

Please Behave is free for noncommercial use. See
[License and commercial use](https://please-behave.github.io/docs/overview.html#license-and-commercial-use).

The purpose and principles of Please Behave, and the requirements and decisions of each component, are in the [Why repository](https://github.com/please-behave/why).

## Build locally

Run `mise install` to install the pinned tools, then `mise run build` to render the book with mdBook and check internal links with Lychee. Open `book/docs/index.html` to browse the result.

Book sources live in `src/`. Edit `src/SUMMARY.md` to change the navigation.

`mise run setup` fetches the schemas of the CLI version pinned in `mise.toml`. `tests/reference.py` compares the pages *Files* and *Command line* with them and with the CLI, so a CLI update fails until the pages follow.

GitHub Actions builds the book on pull requests and publishes it to GitHub Pages on pushes to `main`.
