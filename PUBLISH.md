# Publish tzclock to PyPI

This folder is a complete source project. `dist/` in the handoff ZIP contains
the built wheel and source archive for version 0.1.0. Nothing has been uploaded.
The provisional PyPI distribution name is `tzclock-cli`; the PyPI JSON API returned 404 for that name on 13 October 2026
(no existing project record). This does not reserve the name or guarantee
that PyPI will accept it. The shell command is always `tzclock`, independently of that name.

## 1. Name and release details

Confirm that you can use `tzclock-cli` on https://pypi.org/ before uploading.
If it is taken or reserved, change only `[project].name` in pyproject.toml to a
unique name (for example one including your PyPI username), then rebuild.
Optionally add your preferred author name to project metadata. This project
uses the included MIT license; review that before publishing.

## 2. Prepare publishing tools

From this project directory, create a small publishing environment.

macOS / Linux:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade build twine
```

Windows CMD:

```bat
py -m venv .venv
.venv\Scripts\activate.bat
python -m pip install --upgrade build twine
```

Windows PowerShell: use `.\.venv\Scripts\Activate.ps1` instead, or call
`.\.venv\Scripts\python.exe` directly if activation is restricted.

## 3. Build, check, upload

These commands work on each platform. Run from the project directory. The first
command clears only the generated dist directory so stale releases are not
accidentally uploaded. Always rebuild after changing metadata or source.

```sh
python -c "import shutil; shutil.rmtree('dist', ignore_errors=True)"
python -m build
python -m twine check dist/*
python -m twine upload --username __token__ dist/*
```

At the password/API-token prompt, paste your PyPI token. Twine accepts the
`dist/*` pattern on Windows as well. The upload goes to real PyPI by default.
No signing, attestations, CI, GitHub setup, or TestPyPI detour is needed for this
manual workflow. Normal HTTPS and token authentication still apply.

For a brand-new project, your token must permit creating it (an account-wide
token can do that). A token scoped to another existing project cannot create
this one. Keep the token out of source files, this ZIP, and shell command text.

## 4. Give colleagues the install command

After a successful upload, using the actual name you published:

```sh
python -m pip install tzclock-cli
tzclock
```

Windows users can use `py -m pip install tzclock-cli`. The Windows-only dependency
is selected automatically by pip. They need no separate curses installation.
Alternatively send them the wheel directly and have them pip-install its path;
PyPI publication is not necessary for that route. Pip still needs access to any
missing dependencies.

For future releases, change `__version__` in `src/tzclock/__init__.py`, rebuild,
check and upload. PyPI does not allow replacing an already-used release filename.

## Existing standalone installation

Your earlier `/usr/local/bin/tzclock` is a separate manual installation. After
installing the package, check `command -v tzclock` and `tzclock --version`. If the
old manually copied file wins, move that specific old copy aside. The package
can always be launched with `python -m tzclock` using the Python where installed.

## Reference

https://packaging.python.org/en/latest/tutorials/packaging-projects/
https://packaging.python.org/en/latest/specifications/dependency-specifiers/
