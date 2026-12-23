# Viper

Use `aN-<short-name>/` per assignment with the statement in `README.md`. Shared `mise.toml` pins Java and ViperTools. Report missing `~/opt/ViperTools` without installing it. In `a0-demo/` only `bad` should fail.

Run inside an assignment folder. Omitting files selects all local `*.vpr`.

- `mise verify [files]`: verify with Silicon
- `mise verify -b carbon [files]`: verify with Carbon, use it to cross-check or when Silicon times out
- `mise verify:watch [files]` (alias `mise vw`): re-verify on every `.vpr` save, keep it open in a terminal split while editing
- in Zed, the Viper extension (`~/dev/personal/zed-viper`) verifies on open and save and shows errors inline; `cmd-shift-r` → `viper: silicon` / `viper: carbon` runs the task on the current file

Verification failures exit non-zero. `(demo.vpr@17.11--17.30)` spans columns 11 to 30 on line 17.

Verify every `.vpr` change with `mise verify` and report actual output. Never weaken specs by dropping postconditions or adding `assume` or `inhale` of the goal unless asked.
