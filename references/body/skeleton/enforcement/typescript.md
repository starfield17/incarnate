# TypeScript

## Contents

- [Level 1: package `exports`](#level-1-package-exports)
- [Level 2: dependency-cruiser](#level-2-dependency-cruiser)
- [Wire it up](#wire-it-up)
- [Proving it works](#proving-it-works)
- [Not worth it](#not-worth-it)
- [Strict typing](#strict-typing)
- [Typed lint](#typed-lint)

Use package exports for package-name imports and dependency-cruiser for resolved source boundaries. Add strict typing and typed lint through the same check entry point. Package exports alone do not block relative filesystem imports or aliases.

## Level 1: package `exports`

For existing package boundaries, let an exports-aware resolver enforce the surface. Do not split a small project into packages only for this setting:

```json
{
  "name": "@app/training",
  "exports": {
    ".": "./src/index.ts"
  }
}
```

With no subpath entries, `@app/training/internal/cache` does not resolve. Relative imports and tsconfig aliases can still reach the source. Test the actual compiler/bundler resolution, and have dependency-cruiser cover those routes. The source export below is a workspace example; production packages may export built JS and declaration files.

## Level 2: dependency-cruiser

```bash
npm i -D dependency-cruiser
```

`.dependency-cruiser.cjs` (CommonJS even when package type is module):

```js
module.exports = {
  forbidden: [
    {
      name: 'no-circular',
      severity: 'error',
      comment: 'Cycles make every change global.',
      from: {},
      to: { circular: true },
    },
    {
      name: 'no-cross-module-internals',
      severity: 'error',
      comment: 'Import a module through its index, never past it.',
      from: { path: '^src/modules/([^/]+)/' },
      to: { path: '^src/modules/(?!$1/)[^/]+/(?!index\\.ts$)' },
    },
    {
      name: 'domain-is-pure',
      severity: 'error',
      comment: 'Domain code must stay testable without infrastructure.',
      from: { path: '^src/modules/[^/]+/domain/' },
      to: { path: '^src/adapters/|^node_modules/(axios|pg|aws-sdk)' },
    },
    {
      name: 'no-orphans',
      severity: 'warn',
      comment: 'Dead file, or a missing import.',
      from: { orphan: true, pathNot: '\\.d\\.ts$|^src/index\\.ts$' },
      to: {},
    },
  ],
  options: {
    doNotFollow: { path: 'node_modules' },
    tsConfig: { fileName: 'tsconfig.json' },
    tsPreCompilationDeps: true,
  },
};
```

The `$1` in `no-cross-module-internals` back-references the capture group from
`from.path`, so one rule covers every module and keeps covering new ones. Rules
written per-module have to be edited each time someone adds a module, and they
won't be.

`tsPreCompilationDeps: true` matters — without it, type-only imports are
invisible, and a type-only import across a boundary is still a boundary
violation.

## Wire it up

```json
{
  "scripts": {
    "check": "npm run types && npm run lint && npm run boundaries && npm run test",
    "lint": "eslint . --max-warnings 0",
    "types": "tsc --noEmit",
    "boundaries": "depcruise --config .dependency-cruiser.cjs src"
  }
}
```

## Proving it works

Use a disposable fixture or save the original contents before adding a real import. The boundary command must reject a cross-module internal import, including type-only and alias/relative forms used here, and accept same-module internals plus another module's public index. Check that a file named `index.ts.backup.ts` is not mistaken for the public surface and a different module sharing a name prefix is still protected. Restore only the probe edit; do not use whole-file checkout.

A silent pass can mean incorrect source roots or unmatched rules. Inspect the resolved graph with `depcruise --output-type dot src`. Run a type-error and floating-Promise probe separately to establish that the aggregate gate runs more than the bundler.

## Not worth it

`eslint-plugin-boundaries` does a subset of this and needs its own layer
taxonomy declared. If dependency-cruiser is already running, adding it buys
little.

## Strict typing

Merge into the framework's existing tsconfig; preserve target, module resolution, JSX, and referenced projects. Ensure all owned source and relevant tests are checked, using the repository's multi-project command when one `tsc --noEmit` is insufficient.

```json
{
  "compilerOptions": {
    "strict": true,
    "noUncheckedIndexedAccess": true,
    "exactOptionalPropertyTypes": true,
    "noImplicitOverride": true,
    "noImplicitReturns": true,
    "noFallthroughCasesInSwitch": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "allowUnreachableCode": false,
    "allowUnusedLabels": false,
    "noEmitOnError": true
  }
}
```

`strict` does not include all these additional flags. Keep an explicit type-check step even if another tool emits JS. Treat `skipLibCheck` as a scoped dependency/declaration compromise, not a reason to skip owned source; follow the existing framework constraints and state its coverage limit.

## Typed lint

Use the installed typescript-eslint version's `strictTypeChecked` preset with type information, not only syntax lint. For a current flat-config TS project, merge this pattern into the existing config; adapt file globs and project service to its checked projects:

```js
import tseslint from 'typescript-eslint';

export default tseslint.config({
  files: ['**/*.ts', '**/*.tsx'],
  extends: [...tseslint.configs.strictTypeChecked],
  languageOptions: {
    parserOptions: {
      projectService: true,
      tsconfigRootDir: import.meta.dirname,
    },
  },
  rules: {
    '@typescript-eslint/no-explicit-any': 'error',
    '@typescript-eslint/no-unsafe-assignment': 'error',
    '@typescript-eslint/no-unsafe-argument': 'error',
    '@typescript-eslint/no-unsafe-call': 'error',
    '@typescript-eslint/no-unsafe-member-access': 'error',
    '@typescript-eslint/no-unsafe-return': 'error',
    '@typescript-eslint/no-non-null-assertion': 'error',
    '@typescript-eslint/no-floating-promises': ['error', { ignoreVoid: false }],
    '@typescript-eslint/no-misused-promises': 'error',
    '@typescript-eslint/switch-exhaustiveness-check': 'error',
    '@typescript-eslint/ban-ts-comment': 'error',
  },
});
```

This example needs a Node version supporting `import.meta.dirname`; use the installed version's equivalent otherwise. Ensure root ESLint ignore patterns exclude generated/build/dependency output without excluding owned code. If assertions are forbidden on a particular public surface, add `consistent-type-assertions` with `assertionStyle: 'never'` for that scope, and prove the rule works. Do not ban every `as` with a text regex: const assertions and justified adapter conversions need different treatment.

Static types are erased. Validate external JSON at runtime; `as User` and `satisfies` do not perform that validation. Promise lint catches common misuse, not every async business error.

Sources: [TSConfig](https://www.typescriptlang.org/tsconfig/), [typed lint](https://typescript-eslint.io/getting-started/typed-linting/), [dependency rules](https://github.com/sverweij/dependency-cruiser/blob/main/doc/rules-reference.md).
