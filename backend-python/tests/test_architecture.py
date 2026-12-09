"""Structural sensor: enforces the layer rules in docs/ARCHITECTURE.md.

Layers: models -> schemas -> services -> api (rest, graphql). Imports only point "down".
Each failure message says how to fix it, because the reader is usually a coding agent.
"""

import ast
from collections.abc import Iterator
from pathlib import Path

APP = Path(__file__).resolve().parents[1] / "src" / "app"

FRAMEWORKS = ("fastapi", "strawberry", "starlette")
SQL_BUILDERS = {"select", "insert", "update", "delete", "func", "text"}


def _modules(folder: str) -> Iterator[tuple[Path, ast.Module]]:
    for path in sorted((APP / folder).rglob("*.py")):
        yield path, ast.parse(path.read_text(), filename=str(path))


def _imports(tree: ast.Module) -> Iterator[tuple[str, list[str]]]:
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                yield alias.name, []
        elif isinstance(node, ast.ImportFrom):
            prefix = "." * node.level + (node.module or "")
            yield prefix, [alias.name for alias in node.names]


def _rel(path: Path) -> str:
    return str(path.relative_to(APP.parent))


def test_services_do_not_depend_on_web_frameworks() -> None:
    offenders = [
        f"{_rel(path)} imports {module}"
        for path, tree in _modules("services")
        for module, _ in _imports(tree)
        if module.split(".")[0] in FRAMEWORKS
    ]
    assert not offenders, (
        "Services must stay framework-agnostic so REST and GraphQL share them. "
        "Fix: raise app.core.errors.* instead of HTTPException; keep request parsing in api/.\n"
        + "\n".join(offenders)
    )


def test_api_layer_has_no_sql() -> None:
    offenders = [
        f"{_rel(path)} imports {sorted(SQL_BUILDERS & set(names))} from {module}"
        for path, tree in _modules("api")
        for module, names in _imports(tree)
        if module.startswith("sqlalchemy") and SQL_BUILDERS & set(names)
    ] + [
        f"{_rel(path)}:{node.lineno} calls .{node.func.attr}()"
        for path, tree in _modules("api")
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr in {"query", "scalars", "execute", "commit", "add"}
    ]
    assert not offenders, (
        "API modules must not query or write the database directly. "
        "Fix: move the query/transaction into a function in app/services/ and call it.\n"
        + "\n".join(offenders)
    )


def test_models_do_not_import_upper_layers() -> None:
    offenders = [
        f"{_rel(path)} imports {module}"
        for path, tree in _modules("models")
        for module, _ in _imports(tree)
        if any(layer in module for layer in ("schemas", "services", "api"))
    ]
    assert not offenders, (
        "Models are the bottom layer. Fix: move the logic into a service.\n" + "\n".join(offenders)
    )


def test_every_model_module_is_registered() -> None:
    registry = (APP / "models" / "__init__.py").read_text()
    missing = [
        path.stem
        for path in (APP / "models").glob("*.py")
        if path.stem not in {"__init__", "base"} and f".{path.stem} import" not in registry
    ]
    assert not missing, (
        "Models not imported in app/models/__init__.py are never created by create_all. "
        f"Fix: add `from .<module> import <Model>` there for: {missing}"
    )
