# Python

Use Import Linter for dependency policy, one existing type checker for static contracts, and Ruff for useful bug-finding diagnostics. Python module privacy and type annotations are not runtime enforcement.

## Import boundaries

Adapt `.importlinter` to existing packages. Choose independence only where modules genuinely must not depend on each other; do not combine an independence rule with a claim that those same modules may use each other's API.

```ini
[importlinter]
root_package = myapp
include_external_packages = True

[importlinter:contract:training-internals]
name = Only training may import training internals
type = protected
protected_modules =
    myapp.modules.training.internal
allowed_importers =
    myapp.modules.training

[importlinter:contract:training-direction]
name = training must not depend on inference
type = forbidden
source_modules =
    myapp.modules.training
forbidden_modules =
    myapp.modules.inference
allow_indirect_imports = False

[importlinter:contract:pure-domain]
name = Training domain has no infrastructure dependency
type = forbidden
source_modules =
    myapp.modules.training.domain
forbidden_modules =
    myapp.adapters
    requests
    sqlalchemy
    boto3
allow_indirect_imports = False
```

Repeat protected contracts for the real owners. Keep type-only imports in boundary analysis. External package checks require `include_external_packages = True`; indirect imports are checked by default for forbidden contracts, so explicit `False` records policy rather than strengthening the default. Do not use a broad parent as both source and forbidden descendant: overlap semantics can make the intended restriction ineffective.

Name internals consistently (`internal` or `_impl`). `__all__` documents the public surface but does not prevent importing internals or accessing private members.

## Strict types and lint

Keep an existing strict Pyright/mypy setup if it covers the contract. For a new policy, basedpyright adds diagnostics for `Any` and invalid casts. Merge into `pyproject.toml` and adapt paths to the repository:

```toml
[tool.basedpyright]
include = ["src", "tests"]
typeCheckingMode = "strict"
reportAny = "error"
reportExplicitAny = "error"
reportInvalidCast = "error"
reportIgnoreCommentWithoutRule = "error"
reportUnnecessaryTypeIgnoreComment = "error"
reportMatchNotExhaustive = "error"
reportUnusedCoroutine = "error"

[tool.ruff.lint]
select = ["E4", "E7", "E9", "F", "B", "ASYNC", "RUF"]
```

Treat this as a starting profile, not a claim that every rule fits every repository. Ordinary Pyright does not support basedpyright's extra diagnostics. Alternatively use mypy `strict = true`, and add `disallow_any_expr` or targeted Any checks only where useful; strict mode alone does not ban every Any. Use one primary checker, not two by default.

At an untyped dependency, prefer stubs or a typed adapter with runtime checks. Do not disable unknown/Any diagnostics across the domain to accommodate one library. `cast` is a checker assertion, not runtime validation; `TypedDict` does not validate incoming JSON. Choose a validator at the external boundary and declare its owner.

## Compose and prove

Use the installed environment manager to run equivalent commands in the existing gate:

```text
basedpyright
ruff check .
lint-imports
python -m pytest
```

Observe a type/None error and an unused coroutine diagnostic. Test that an outside import of training internals fails while training's own internal import and a permitted public API import pass. Also test a real prohibited third-party dependency. A missing tool or wrong package path is a setup failure, not zero violations. Use fixtures or restore only probe edits.

Sources: [Import Linter protected](https://import-linter.readthedocs.io/en/stable/contract_types/protected/), [forbidden](https://import-linter.readthedocs.io/en/stable/contract_types/forbidden/), [basedpyright](https://docs.basedpyright.com/latest/configuration/config-files/), [Ruff](https://docs.astral.sh/ruff/linter/).
