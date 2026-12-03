# Vice (COPR package)

> [!CAUTION]
> **This is not the source repository for Vice. This repository holds the RPM
> spec files used to build Vice in COPR. Report software issues
> [upstream](https://github.com/splitshotz/Vice/issues).**

This COPR builds `vice-clipper`, the Fedora 43, 44 and 45 package for
[Vice](https://github.com/splitshotz/Vice), a Medal.tv-style instant replay
game clip recorder for Wayland and X11.

It also builds two Python dependencies that Fedora does not ship:

- `python3-pywebview` (native window and JavaScript bridge)
- `python3-proxy-tools` (required by pywebview)

## Install

```bash
sudo dnf copr enable lezetho/vice-clipper
sudo dnf install vice-clipper
```
