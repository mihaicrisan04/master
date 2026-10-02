# pp

Viper (`.vpr`) verification assignments. See `README.md` for course details.

## layout

- one folder per assignment: `aN-<short-name>/` (e.g. `a1-linked-lists/`), holding the `.vpr` files and a `README.md` with the assignment statement
- `mise.toml` at this level is shared by every assignment: it pins java, points at ViperTools in `~/opt/ViperTools` and defines the tasks below
- `a0-demo/` is a smoke test for the setup: `bad` fails on purpose, everything else verifies

## workflow

run tasks from inside an assignment folder; with no files given they take every `*.vpr` in the current dir

- `mise verify [files]`: verify with Silicon
- `mise verify -b carbon [files]`: verify with Carbon, use it to cross-check or when Silicon times out
- `mise verify:watch [files]` (alias `mise vw`): re-verify on every `.vpr` save, keep it open in a terminal split while editing
- in Zed, the Viper extension (`~/dev/personal/zed-viper`) verifies on open and save and shows errors inline; `cmd-shift-r` → `viper: silicon` / `viper: carbon` runs the task on the current file

a run exits non-zero when verification fails. Errors look like `(demo.vpr@17.11--17.30)`, meaning line 17, column 11 to line 17, column 30.

## for agents

- verify every `.vpr` change with `mise verify` before calling it done, and report the real output
- don't weaken specs (drop postconditions, add `assume`, add `inhale` of the goal) to make a method verify unless asked
- the setup lives outside the repo: if `~/opt/ViperTools` is missing, say so instead of installing it
