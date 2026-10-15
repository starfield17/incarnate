# Fallback: a boundary check you write yourself

Use this when no tool fits the language, when the repository is polyglot, or
when adding a dependency for this is more friction than it's worth. Text
scanning is crude — it will miss dynamic imports and it doesn't understand
transitive dependencies — so treat this as an interim detector only for the forms demonstrated by probes. It cannot be the sole gate when the required boundary depends on unsupported aliases, relative imports, or syntax.

For C/C++, start with [c.md](c.md) or [cpp.md](cpp.md). Adding extensions to a text scanner still leaves macro-expanded includes, search-path resolution, and conditional compilation unresolved.

Put the policy in data, not in the script. The policy is the thing people edit.

Start `tools/boundaries.yaml` from [assets/boundaries.yaml](../../../../assets/boundaries.yaml), replacing the example owners and paths with the repository's actual policy.

The runner requires Python 3.10+ and PyYAML in the interpreter used by the gate.

Copy the bundled checker from [scripts/check_boundaries.py](../../../../scripts/check_boundaries.py) into `tools/check_boundaries.py` (adapting `IMPORT` and `SUFFIXES` if needed) and wire it into the aggregate `check` target:

```bash
cp <skill-dir>/scripts/check_boundaries.py tools/check_boundaries.py
python3 tools/check_boundaries.py tools/boundaries.yaml
```

The bundled script already fails on missing config, invalid root/modules, or zero discovered owned files (exit code `2`), and exits `1` on any forbidden dependency or cross-module internal import.

## Making the failure message useful

The agent that hits this reads only the last few lines of output. Say what was
violated and what to do instead, not just that something failed:

```text
src/modules/training/train.py: training -> inference (not allowed)
  training may depend on: core
  If this dependency is real, update tools/boundaries.yaml in its own commit and say why.
```

That last sentence is doing the important work. Without it the agent's next move
is to add `inference` to `may_depend_on` inside the same commit as the feature,
and the policy quietly becomes whatever the code already does.

## Proving it works

Test the actual import forms in this repository, including alias/relative paths. Add a forbidden import, run `python3 tools/check_boundaries.py`, confirm the exit code is `1` and the message names the right pair, then remove it. Also add an *allowed* import and confirm it passes — a regex that matches nothing exits `0` on everything, which looks identical to success.
