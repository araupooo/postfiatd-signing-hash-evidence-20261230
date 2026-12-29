# Claim Index

Upstream pin: 0085a1ff885d6a446369cf73a4430f75af22be55
Format: claim | citation | exact source substring checked by verify_upstream.py | harness case

- C01 | src/libxrpl/protocol/STObject.cpp:400-500 | `getSigningHash` | signing_hash_prefix
- C02 | src/libxrpl/protocol/STObject.cpp:400-500 | `add32` | prefix_first
- C03 | src/libxrpl/protocol/STObject.cpp:1-500 | `HashPrefix` | hash_prefix
- C04 | src/libxrpl/protocol/STTx.cpp:150-250 | `txSign` | tx_sign_prefix
- C05 | src/libxrpl/protocol/STTx.cpp:150-250 | `STTx::getSigningHash` | sttx_signing_hash
- C06 | src/libxrpl/protocol/STValidation.cpp:50-150 | `HashPrefix::validation` | validation_prefix
- C07 | src/libxrpl/protocol/STValidation.cpp:50-150 | `STValidation::getSigningHash` | validation_signing_hash
- C08 | src/libxrpl/protocol/STObject.cpp:1-500 | `Serializer` | serializer_canonical

Artifacts: REPORT.md, INDEX.md, harness.py, verify_upstream.py, logs/harness.log, logs/verify.log, logs/clean-rerun.log, logs/tamper.log, MANIFEST.sha256, .github/workflows/evidence.yml, .github/workflows/tamper.yml.
