# Error_404 · RWX Blast Radius

This entry selects and schedules SQLGlot tests for independent patches against commit `eb11aec4be8cb2122afe713a4816662c3f0fb2fa`. The container reads the mounted test catalog and patches, then writes one JSON object per patch.

## Run the sample

Download the organizer’s starter kit. From this repository, point `KIT` at its extracted directory and run:

```sh
docker build --platform linux/amd64 -t rwx-blast-radius .
make -C "$KIT" sample IMAGE=rwx-blast-radius -o build
```

The Makefile command uses the image built on the first line and applies the organizer’s runtime limits.

## How selection works

- Record which base tests execute each Python line and read each fixture. Attribute optimizer pool work to the submitting test, including serialization. Expand shared setup coverage to the tests that share the fixture.
- Parse each patch with `unidiff`. Compare both sides of structural edits. A changed function body can select tests covering its lines or the enclosing function. Changes to definitions or imports can select all tests from dependent files. Direct source readers are included even for cosmetic edits.
- For class settings, record the actual receiver and dictionary keys used in base tests. Widen when initialization or reflection leaves a dependency unclear.
- For inserted parser or generator overrides, intersect concrete receiver use with coverage of the inherited method. For SQL fixture pairs retained in shared class setup, select readers of the changed fields.
- For an isolated comparison-operator or literal change, evaluate it on bounded operand observations from the base. Unknown observations keep their coverage candidates.
- Schedule the chosen tests for each worker count from one to eight. Keep the lowest recorded makespan plus worker charges. Use spare capacity on existing workers for additional tests when the output size permits.

The profiles are plain JSON in Git. The Docker build compresses them for loading by the selector. To replace a profile after regenerating it, use `gzip -dc path/to/profile.json.gz > path/to/profile.json`.

The runtime uses the test numbers and durations from the incoming catalog. All committed profiles were generated offline from the unchanged SQLGlot source on macOS arm64 with Python 3.13 and the organizer’s locked dependencies. The public image uses the organizer’s pinned Linux base. Profile generation details are in [coverage_lab](coverage_lab/README.md) and [precision_lab](precision_lab/README.md).
