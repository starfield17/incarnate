# Directed graphs as part of the repository map

Read when establishing graph navigation or changing its policy. Start with a module dependency overview and task-scoped queries; do not require a graph service, language-server installation, or complete call graph for ordinary work.

## Sources and granularity

| Information | Source of truth | Presentation |
|---|---|---|
| Capability owner and non-obvious entry | Root/module instructions | Small human-maintained map |
| Allowed dependency edges | Existing boundary configuration | Declared policy graph |
| Observed imports/references | Current source or versioned code index | Generated actual graph |
| Task reading set | Evidence and current questions | Queried local subgraph |

Keep declared and observed graphs separate. An observed edge is evidence of a dependency, not permission to use it. Compare observed edges to policy with the existing boundary command, including any explicit legacy baseline. Human overview diagrams may show selected edges; never use them as the exhaustive policy.

Use modules for the overview. Expand to files/symbols only for a task needing them. Public contracts can be separately named nodes when that helps navigation. Reuse the compiler, language server, or repository's existing analysis tool before introducing a new indexer. A small repository may need only an instruction table and `rg`.

## Edge directions

Every edge has a type; do not mix imports with runtime data flow under an unlabeled arrow.

| Type | Source → target | Interpretation |
|---|---|---|
| `imports` | importer → dependency | Outgoing edges find dependencies; incoming edges find dependents |
| `calls` | caller → callee | Outgoing edges help trace execution; incoming edges find possible callers |
| `uses_type` | consumer → type/schema | Incoming edges help examine contract changes |
| `verifies` | test → tested surface | Candidate verification entry, not proof of coverage |
| `registers` | registry/manifest → implementation | Explicit dynamic binding; may need runtime confirmation |

Default to imports and available symbol references. Add calls, test links, or registrations only when the installed tools can provide useful evidence. Do not invent precise edges from filenames or text proximity. A text match is a candidate reference until resolved or inspected.

A small declared overview may be rendered as follows. Arrows mean permitted
public imports; this is an overview of the policy example below, not a call graph:

```mermaid
flowchart TD
  export["export"] -->|imports public API| records["records"]
```

## Query contract

Prefer compact machine-readable edges/paths over a full visual graph in the agent's context. A human diagram is optional. Record:

- root node, node kind, edge types, direction, depth, and scope queried;
- source revision/index freshness and dirty-file handling;
- total/returned counts, truncation, unresolved references, and relevant exclusions;
- source paths/symbols supporting the returned edges.

Start one hop from a task node; extend only for an unresolved question. One hop is a search default, not a correctness limit. Follow propagation across hops where needed. Include imports, local state, and surrounding code when a symbol excerpt cannot be interpreted alone.

### Concrete result shape

This is an illustrative output contract, not a required file or a bundled command:

```json
{
  "root": "src/export/csv.ts#writeCsvRow",
  "node_kind": "symbol",
  "query": {"edge_types": ["calls"], "direction": "out", "depth": 1},
  "source": {"revision": "abc123", "dirty_files": "read directly"},
  "edges": [
    {"from": "src/export/csv.ts#writeCsvRow", "to": "src/export/csv.ts#escapeCell", "type": "calls", "evidence": "resolved symbol at call site"}
  ],
  "coverage": {
    "scope": ["src/export"], "excluded": ["generated"],
    "total": 1, "returned": 1, "truncated": false,
    "unresolved": ["formatter selected through configuration"]
  }
}
```

For a contract impact query, use incoming `uses_type`/reference edges and extend through consumers whose semantics propagate. For a missing implementation, query the registration source and read config. Neither query proves all runtime relationships were found.

### Minimal policy example

Adapt the existing checker config; do not create a parallel YAML policy merely to match this example:

```yaml
# Direction: importer -> permitted dependency.
modules:
  export:
    public: src/export/index.ts
    may_import: [records]
  records:
    public: src/records/index.ts
    may_import: []
```

Here `export -> records` is allowed through records' public surface; `records -> export` is forbidden. If code emits the forbidden edge, the existing boundary command must fail (or identify a previously recorded legacy violation). The JSON query above describes observations; this YAML describes permission. Neither is automatically executable without integration with the repository's actual checker.

## Freshness, fallback, and verification

Treat stale indexes, dirty files, unsupported languages, aliases, generated code, dynamic dispatch, reflection, and external consumers as coverage limitations. Read current source for edited paths and refresh/requery where needed. An empty query result is not proof of no callers or safe deletion. Never fabricate coverage counts an installed tool cannot report; label them unknown.

When establishing graph navigation, verify a known import/reference is returned in the right direction and a known incoming consumer can be found. If it participates in policy enforcement, also prove a forbidden edge fails and an allowed edge passes. Test truncation/staleness reporting only where such behavior is implemented. Keep these probes small; do not build a graph platform to satisfy the skill.

If graph tooling is unavailable, `rg` path/symbol discovery plus direct source inspection is the fallback. Document only the actual query command/tool and limitations in existing instructions. Graph infrastructure is justified by repeated navigation cost, not repository size alone.
