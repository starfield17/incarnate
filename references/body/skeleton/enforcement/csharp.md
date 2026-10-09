# C# / .NET

Use assembly visibility and project references for real ownership boundaries, then nullable analysis and build analyzers for static contracts. Do not assume strict TypeScript is stronger than configured C#.

## Boundaries

Keep internal implementation types/members `internal` or private and expose a small public API. Assembly `internal` protects against other assemblies; namespaces or folders inside one assembly are not compiler privacy boundaries. Stay in one project when that is sufficient; split only for a real ownership/build event.

A project reference declares a dependency but does not by itself encode every forbidden direction. `InternalsVisibleTo`, transitive references, re-exports, reflection, and visibility expansion change coverage. Keep friend assemblies narrow (often tests). Where assembly boundaries do not express the policy, use the repository's existing Roslyn analyzer or an architecture test based on compiled dependencies. Select a tool against an actual gap; do not invent a custom scanner by default.

## Static checks

Merge into an SDK-style `.csproj` or `Directory.Build.props`:

```xml
<Project>
  <PropertyGroup>
    <Nullable>enable</Nullable>
    <TreatWarningsAsErrors>true</TreatWarningsAsErrors>
    <EnableNETAnalyzers>true</EnableNETAnalyzers>
    <AnalysisLevel>latest-recommended</AnalysisLevel>
    <EnforceCodeStyleInBuild>true</EnforceCodeStyleInBuild>
  </PropertyGroup>
</Project>
```

Pin the SDK via the existing `global.json` policy. `latest-recommended` follows the installed SDK; upgrade deliberately. Do not set `EnableNETAnalyzers` alongside a separately installed NetAnalyzers package without checking the SDK guidance. Build style enforcement only affects configured supported diagnostics; hidden suggestions do not become errors just because warnings are errors.

Run the solution's build with `-warnaserror` when all MSBuild warnings should block the gate; the project property is narrower. Configure selected analyzer severities in `.editorconfig` for concrete risks such as resource disposal. Avoid `latest-all` or every style diagnostic merely to maximize strictness. Use checked integer arithmetic only where overflow is a domain invariant, not as a universal safety flag.

```text
dotnet build <solution> -warnaserror
dotnet test <solution>
<existing architecture check, if the build cannot express its policy>
```

## Escape hatches and probes

Review new null-forgiving `!`, `dynamic`, `#nullable disable`, pragmas, `NoWarn`, `SuppressMessage`, `unsafe`, friend assemblies, and expanded public visibility. A null-forgiving operator suppresses analysis; it does not check for null. Runtime casts/serializers have their own failure behavior and still require validation of domain constraints on external inputs.

Prove that a possible-null dereference fails the build, an intended selected analyzer warning blocks it, and valid checked code passes. For a cross-assembly policy, show that outside access to an internal type fails while a public API call succeeds. Probe a forbidden dependency direction separately if an architecture tool enforces it. Save/restore only probe edits; do not discard user changes.

The compiler/analyzers do not establish Rust-style ownership or general race freedom. Behavior, failure handling, authorization and idempotency remain Metabolism's verification work.

Sources: [nullable references](https://learn.microsoft.com/en-us/dotnet/csharp/nullable-references), [code analysis](https://learn.microsoft.com/en-us/dotnet/fundamentals/code-analysis/overview), [warnings](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/compiler-options/errors-warnings).
