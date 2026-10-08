# a0-demo

smoke test for the Viper setup

- `mise verify` (or in Zed: `cmd-shift-r` → `viper: silicon`)
- expected: 1 error, the postcondition of `bad` (line 17)
- fix it (e.g. line 16: `requires acc(x.f) && x.f > 1`) and rerun, it should verify
- `mise vw` re-verifies on every save
