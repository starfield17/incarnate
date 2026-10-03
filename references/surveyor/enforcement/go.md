# Go

Go needs the least tooling of any language here, because two of the rules you'd
otherwise write tests for are enforced by the compiler.

## Level 1: `internal/`, which is free

Any package under a directory named `internal/` is importable only by code
rooted at that directory's parent. So this:

```text
modules/
  training/
    training.go          # public surface
    internal/
      cache/
      solver/
  inference/
    inference.go
    internal/
```

means `modules/inference` **cannot compile** if it imports
`modules/training/internal/cache`. No config, no lint step, no CI job, nothing
to misconfigure, and no way for an agent to work around it without moving files.

Put an `internal/` in every module and you have already bought most of what
architecture tests are usually for. Cycles are likewise a compile error, so the
"no circular dependencies" rule needs no enforcement at all.

Keep the public surface small and in one file at the module root. If a type has
to cross the boundary, define it there.

## Level 2: depguard, for what `internal/` can't say

`internal/` blocks reaching *past* a module. It does not block module A
depending on module B's public API when it shouldn't. For that, depguard via
golangci-lint:

```yaml
linters:
  enable:
    - depguard
linters-settings:
  depguard:
    rules:
      training:
        files:
          - "**/modules/training/**"
        deny:
          - pkg: "myapp/modules/inference"
            desc: "training must not depend on inference; extract to core instead"
      domain:
        files:
          - "**/modules/*/domain/**"
        deny:
          - pkg: "database/sql"
            desc: "domain stays free of infrastructure"
          - pkg: "net/http"
            desc: "domain stays free of infrastructure"
```

Config layout moved between golangci-lint v1 and v2 (v2 nests settings under
`linters:`). Run `golangci-lint config verify` after writing this, or the whole
block can be silently ignored.

## Wire it up

```makefile
check:
	go build ./...
	go vet ./...
	go test ./...
	golangci-lint run
```

`go build ./...` is doing real boundary work here, not just compiling.

## Proving it works

Use a disposable fixture or preserve original contents before adding a syntactically valid probe import. Confirm cross-module internal access fails to compile, a forbidden public dependency fails depguard, and same-module internal/allowed public imports pass. Restore only probe edits, preserving user changes. Invalid Go syntax is not evidence that the intended boundary was checked.

## Check coverage and bypasses

Pin the Go/linter toolchain and validate configuration for its installed version. Check the actual build tags and deployment targets. Review new `nolint`, build exclusions, `unsafe`, ignored errors, and dependency changes. Add race testing for supported concurrency-sensitive paths when relevant; neither compilation nor vet proves general race freedom. Keep this in the existing check workflow.
