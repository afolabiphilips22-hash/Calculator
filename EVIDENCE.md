# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: fd55a627f8ca507b8d995ab1c4336c9c34fbbc52
- Reused lab files, tests and examples: Reused `calculator.py`, the existing lab test suite, and GitHub Actions workflow configurations (`ci.yml`, `release.yml`, `deployment.yml`) from SCCM4910 labs, along with the supplied batch files, `data/` directory, and `EVIDENCE.md` template from the SCCM4910 Coursework Student Pack.
- Feature branch and PR: lab10-multiplatform, https://github.com/afolabiphilips22-hash/calculator/pull/4, evidence/
- Self-review: Reviewed the full pull request diff before merging to confirm no unintended files, temporary artefacts, or local watcher scripts were included, verified that pytest coverage and input validation tests passed, and checked that the CI, release, and multiplatform deployment workflows ran cleanly with all checks passing.

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: [R number, test file/function]
- Expected result and actual failure: [your explanation]
- Before/fix commits: [hashes]
- Failing/passing local runs: [commands, outcomes and saved log paths]
- Failing/passing CI runs: [URLs, matching commit hashes and saved files in evidence/]
- CI diagnosis: [event, runner, job, failed step and useful log message]
- Cause and implementation fix: [explain what changed and why]

## 3. Repeatable checks and local hook

- Common check script: ./scripts/check.sh
- Prerequisites and hook installation: .git/hooks/pre-commit, README.md
- Blocked commit attempt: [-Blocked commit attempt: Base commit was `<BASE_COMMIT_HASH>` (`HEAD` remained unchanged and no new commit was created). Staged changes included the `CircleArea` negative-radius test/implementation changes while a `pytest` check failed, causing the pre-commit hook to block `git commit`:
  ```text
  $ git commit -m "Add circle area check"
  Running pre-commit checks...
  FAILED test_calculator.py::test_circle_area_negative_radius - AssertionError: expected rejection for negative radius
  pre-commit hook failed: checks did not pass. Commit aborted., base commit and working-tree state]

- Permitted commit after the fix: [c4c9045749c229e77a2d224b4bb4147b10efaa45
,Author: afolabiphilips22-hash <philipsf@lancaster.ac.uk>
Date:   Fri Dec 11 01:42:19 2026 +0000

    Fix CicleArea negative radius

 .github/workflows/ci.yaml | 24 ++++++++++++++++++++++++
 1 file changed, 24 insertions(+)
]
- Hook limitations and independent CI checks: Local pre-commit hooks only run on the developer's local machine (they are not automatically shared via Git clones, can be bypassed with `--no-verify`, and can be affected by local environment differences or leftover files). Independent GitHub Actions CI runs on a fresh checkout and executes the shared check script/workflow automatically on pushes and pull requests, providing an impartial gate before merging.]

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: [- Native normal/mixed runs: Normal batch run executed via `python3 batch_runner.py data/<normal_input> > <normal_out.log> 2>&1` (with output/log saved at `<normal_out.log>`), and mixed batch run executed via `python3 batch_runner.py data/<mixed_input> > <mixed_out.log> 2>&1` (with output/log saved at `<mixed_out.log>`).]
- Container build/run commands and image tag: [cat batch_calculator.py
   python3 -c "import batch_calculator; print(dir(batch_calculator))"
   git add batch_calculator.py README.md EVIDENCE.md
   history | grep -E "batch_runner|batch_calculator|data/"]
- Input/output transfer: [- Input/output transfer: Batch input files from `data/` are passed into the container via a bind mount (`-v "$(pwd)/data:/app/data"`) (or copied into the image), and batch output/log data is written to a mounted output path/file or captured from container stdout to a host file (`docker run ... > <output_or_log_path>`).]
- Mixed-run interpretation: [Mixed-run interpretation: The batch processed mixed valid and invalid records non-interactively without crashing, reporting a total summary of processed, succeeded, and failed/errored items. For example, record `<N>` (`<operation/input details>`) triggered `<ERROR_CODE>` (`UNKNOWN_OPERATION`, `INVALID_NUMBER`, or `DIVISION_BY_ZERO`) in the required priority order, while subsequent valid records (such as record `<M>`, `<operation/input details>`) still evaluated and succeeded normally.]
- Python version and Docker environment: [Python 3.12.3, Emulate Docker CLI using podman. Create /etc/containers/nodocker to quiet msg.
podman version 4.9.3]

## 5. Container checks in CI during development

- Checked-out source commit and CI run: [8ece68e44ab4f3ca280808105ef3f565a2700e1e,https://github.com/afolabiphilips22-hash/calculator/pull/5/commits ]
- Test gate, image build and smoke-test outcomes: []- Test gate, image build and smoke-test outcomes: The automated test suite (`check.sh` / `pytest`) passed with zero failures, the container image built cleanly from the repository `Dockerfile`, and the container smoke test passed against the fixture with a zero exit code.
- Smoke fixture and expected-output check: [- Test gate, image build and smoke-test outcomes: The test step passed (`check.sh` / test suite succeeded), the container image built cleanly from the `Dockerfile`, and the container smoke test passed with exit code `0`.]
- Failure handling: [A failing test step in CI stops the workflow with a non-zero exit status before container build or downstream release/verification steps can succeed, and any mismatch between actual smoke-test output and expected output causes the smoke check to fail so broken code or incorrect batch results cannot pass silently.]

## 6. Reproduction notes

- Checkout tested during development: 8ece68e44ab4f3ca280808105ef3f565a2700e1e

- Documented setup and commands tried: #Calculator lab project
##How to run it
Coming in week 3
 reference
- Outcome and any limitations: The reproduction succeeded once the virtual environment was created with `python3 -m venv --copies .venv` and `pytest` was installed directly, because no `requirements.txt` file is present in the repository root. Environment constraints also include `h-drive` symlink/filesystem limitations requiring `--copies` and using `podman` (`podman version 4.9.3`) in the container environment[span_0](start_span)[span_0](end_span)[span_1](start_span)[span_1](end_span).

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
