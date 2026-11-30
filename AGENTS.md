`krita-batch-manager` is a Krita Python plugin for batch-managing folders of image/`.kra` files and reusing Krita assets via a project- or user-scoped "rucksack" (layers, masks, vector shapes, text shapes, and layer styles).

## Environment

The dev environment uses `uv` with Python 3.12 (`.python-version`, `pyproject.toml`).

- Install/sync dev tooling: `uv sync`
- Type-check: `uv run mypy .`
- Lint (including import sorting): `uv run ruff check`
- Format / check formatting: `uv run ruff format` / `uv run ruff format --check`
- Unit tests (`json_cursor` only): `uv run python krita_batch_manager/json_cursor.py`
  - **Do not** run `python -m unittest krita_batch_manager.json_cursor`; importing the package executes `krita_batch_manager/__init__.py`, which imports `krita` (only available inside Krita's embedded Python runtime).

There is no automated integration test suite because UI and document operations require a running Krita instance. For manual testing in Krita on Unix:

1. Symlink `krita_batch_manager` and `krita_batch_manager.desktop` into `~/.local/share/krita/pykrita`.
2. Create the gitignored sentinel file `krita_batch_manager/dev_mode` to enable the docker's **Reload** button and automatic module reloading when triggering **Open Rucksack**.

Always run `uv run mypy .`, `uv run ruff check`, and `uv run ruff format --check` after making changes.

## Repository Layout

- `krita_batch_manager.desktop` — Krita plugin manifest (`X-KDE-Library=krita_batch_manager`).
- `krita_batch_manager/batch_manager.action` — Krita action XML (`open_rucksack`, default shortcut `r`).
- `krita_batch_manager/__init__.py` — Plugin entrypoint registering `DockWidget` ("Batch Manager"), `Extension` ("Open Rucksack"), and `dev_mode` hot-reloading.
- `krita_batch_manager/qt.py` — PyQt6/PyQt5 compatibility re-export layer.
- `krita_batch_manager/docker.py` — Batch Manager docker (`Widget`), folder file list/navigation, batch import/export (`ExportSettings`, incremental mtime checks, optional `oxipng`), delete/rename, and layer distribution ("Copy current layer to file(s)").
- `krita_batch_manager/open_rucksack.py` — Rucksack popup (`Dialog`, `Entry`), unique-prefix quick selection, and Krita document/node/SVG/ASL integration (`Driver`).
- `krita_batch_manager/rucksack.py` — Rucksack data structures (`Rucksack`, `Item`, `Node`, `NodeKind`, `Vector`, `LayerStyle`) and JSON read/write.
- `krita_batch_manager/json_cursor.py` — Strict, path-reporting JSON parser (`Any`, `Object`, `List`, `Str`, `Int`, `Float`) with `deny_unknown()`.
- `krita_batch_manager/async_hack.py` — Runs `asyncio` I/O coroutines on a dedicated background thread (`Wrap`) while driving coroutine resumption on the Qt main thread via `pyqtSignal` (`Task`, `TaskSet`).
- `krita.pyi` — SIP-generated type stubs for Krita's Python API. Do not hand-edit or format this file (it is excluded in `pyproject.toml`).

## Conventions & Constraints

### Runtime Dependencies
- At runtime the plugin executes inside Krita's embedded Python interpreter. **Do not add third-party runtime dependencies.** Only import the Python standard library, `krita`, and Qt symbols via `.qt`.
- `pyqt5` and `pyqt5-stubs` in `pyproject.toml` exist only for local type-checking.

### PyQt5 & PyQt6 Compatibility (Krita 5.3/6)
- **Always import Qt symbols from `.qt`** (adding new re-exports to `krita_batch_manager/qt.py` as needed) rather than importing from `PyQt5` or `PyQt6` directly. `qt.py` types against `PyQt5` under `TYPE_CHECKING` and prefers `PyQt6` at runtime with a `PyQt5` fallback.
- **Always use fully scoped Qt enums** (e.g. `Qt.ItemDataRole.UserRole`, `QDialog.DialogCode.Accepted`, `QMessageBox.StandardButton.Yes`, `QPalette.ColorRole.Base`) and call `.exec()` instead of `.exec_()`.

### Threading & Krita API Safety
- All Qt widget operations and Krita API calls must run on the Qt main thread (calling them from worker threads can segfault Krita).
- When awaiting non-blocking sleeps or subprocesses (such as `oxipng` or the export delay workaround for KDE bug 465691), wrap the coroutine in `async_hack.Wrap(...)` and schedule the outer coroutine with `async_hack.TaskSet.spawn(...)`.
- Consult `krita.pyi` for Krita API signatures, keeping in mind that PyQt5 stubs require occasional targeted `# type: ignore[...]` comments.

### On-Disk Schemas & Persistence
- Export settings live per folder at `<current_dir>/export_settings.json`.
- Global rucksack lives at `<Krita.getAppDataLocation()>/rucksack/rucksack.json` (saved nodes stored alongside as `<n>.kra`).
- Local rucksack resolves to the nearest ancestor `krita-rucksack/` directory, falling back to `<document_dir>/krita-rucksack/`.
- JSON parsing uses `json_cursor`: `Object.get(key)` removes the key in place, and `deny_unknown()` rejects leftover keys. Be careful not to break existing user `export_settings.json` or `rucksack.json` files when evolving schemas.

### Code Style
- **Tabs** for indentation and **double quotes** for strings (configured in `pyproject.toml` under `[tool.ruff.format]`).
- Full type annotations throughout, using Python 3.12 features (`type Alias = ...`, PEP 695 generic functions, `X | Y` unions, structural `match`/`case`).
- When logging filesystem paths via `qInfo`/`qWarning`, guard against `UnicodeEncodeError` where relevant (see `docker.py`).
