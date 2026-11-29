# Supplied archive checksum provenance

Both loose checksum text files were consolidated under `ORIGINAL_TEXT/` and restored with all eight supplied ZIPs under `../research/archives/`. Safe working extractions are under `../research/extracted/`.

## BUILDATHON_ALL_FILES_MASTER

```text
25b7fc3a36e4d8b04e1f67433427f51810652b394c7646c0bb33b2b7d6fcdbf4  download/BUILDATHON_ALL_FILES_MASTER.zip
```

The recovered archive matches this SHA-256.

## BUILDATHON_PHASE1_SUBMISSION

```text
1089998e980de18957ef1067aa8fd220b317e38be0bfc37ec0740cac951948b2  BUILDATHON_PHASE1_SUBMISSION.zip
```

The recovered archive matches this SHA-256.

All eight restored root ZIPs passed CRC checks and safe-path/symlink screening during extraction. Earlier verification also passed all seven nested A1–A7 internal SHA-256 manifests. The restored references remain available for the research-to-execution audit and are intentionally excluded from Git and Docker. They are not runtime product inputs and must not be packaged in the submission.
