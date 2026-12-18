# Build commands (LLM Envoy default)

LLM Envoy uses this file only when the Project has no `guide:build-commands.md` of its own.

This fallback cannot know the Project's commands. Stop and ask the Managing Intelligence to write a real `build-commands.md`, using project-setup to settle it.

For every code folder, the first four sections must contain a runnable command or `none: <reason>`. A shared guide identifies each folder's commands. Include `## Model check` when formal modelling is needed. For a check that runs outside the session, make its run command return once the job is submitted, and also give the command that blocks until it ends and one that reports without blocking whether it has ended.

## Compile

Give the command that compiles or type-checks the code.

## Lint

Give the command that checks lint and formatting without changing files.

## Unit tests

Give the command that runs the full unit test suite.

## Integration tests

Give the command that runs the integration suites.

## Fast checks

Optional: say how to run tests for only what changed, and name the quick repo-wide guards, such as format or size checks, to run with them at every commit, so commit checks catch in minutes what a full run would catch later.

## Model check

Optional: name the formal-modelling language, the checker command and a parse-only command, needed before any Formal Model is checked. We suggest TLA+ with the TLC model checker, for example `java -cp tla2tools.jar tlc2.TLC -config <Model>.cfg <Model>.tla`, parsed with `java -cp tla2tools.jar tla2sany.SANY <Model>.tla`.

Optionally give the time cap for one gating checker run, and a longer one for during-build runs, sized to how long the Project can wait, within the limits of the Model Check term in `~/.sdlc/install/workflow-models.md`.

### Symbolic induction (Apalache)

Optionally name a symbolic checker for inductive checks, including where TLC enumeration can't fit the gating cap. Keep TLC for reachability witnesses, counterexample configurations and `SYMMETRY` runs, because Apalache ignores `SYMMETRY` and its other runs search only to a fixed `--length`. We suggest Apalache 0.63.0, run only as a job outside the session from this image, never on the host, with the job's network off; only the base-image pull needs network:

```dockerfile
FROM eclipse-temurin:25.0.5.1_2-jre-noble@sha256:4d4dcd22a86e89648ddee73ca484ae307df38d26c33a7475fe0b0458d2da2c0e
COPY apalache-0.63.0.tgz /tmp/apalache-0.63.0.tgz
RUN echo "a756e96af249bf33cd7629667a49472cb26ac8227c48583da139b414834d59df  /tmp/apalache-0.63.0.tgz" | sha256sum -c - \
 && tar -xzf /tmp/apalache-0.63.0.tgz -C /opt && mv /opt/apalache-0.63.0 /opt/apalache && rm /tmp/apalache-0.63.0.tgz
COPY spec/ /spec/
COPY run.sh plan.tsv /job/
WORKDIR /spec
CMD ["bash", "/job/run.sh"]
```

Name one place to keep the tarball, Apalache's GitHub release asset, rather than a copy per Model Doc, because it is 192 MB and the Dockerfile's sha256 check already pins its bytes. A pin change, which only the User makes, reruns every check whose verdict depends on it.

`run.sh` runs `plan.tsv`, one tab-separated line per check: name, timeout in seconds, expected result (`pass`, `violation` or `any`) and Apalache arguments. It makes one `/opt/apalache/bin/apalache-mc` call per line, with the global `--out-dir` before the subcommand, under `timeout` and with stdin from `/dev/null`. A `check` line meets `pass` only on exit 0 with the log's `The outcome is:` line saying `NoError`, and `violation` only on exit 12 with it saying `Error`, a counterexample, because exit 0 also covers solver timeouts and runs with no state or step, and exit 12 covers deadlocks and solver failures. A `typecheck` line meets `pass` on exit 0 with `Type checker [OK]` in its log, because only `check` logs an outcome. An `any` line is a diagnostic and passes no check. It writes each line's exit code, outcome, seconds and whether it met its expectation to a summary, then prints `VERDICT: PASS` or `VERDICT: FAIL` as its last line, exiting non-zero on FAIL. The parse-only command is `typecheck <Model>.tla`, which takes no `--config`; check with `check --cinit=<ConstInit> --init=<Init> [--next=<one Next disjunct>] --inv=<Invariant> --length=<0 or 1> --no-deadlock <Model>.tla`.

Keep each line's timeout within the gating cap, give the job their sum plus start-up time, set `JVM_ARGS=-Xmx12g` and give the job 16 GiB of memory: a 0.63.0 trial peaked at 0.9 GiB, or 9.3 GiB when checking membership of a large typed state set. Record each line's job ID, verdict and seconds under the Model Doc's `## Checks`, as for TLC runs.

Copy `### TLA+ and Apalache` from LLM Envoy's default test guide into a Project test guide with this recipe, because its rules exclude Apalache's known false verdicts.
