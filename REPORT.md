# Postfiatd Signing Hash and Serialization Evidence Pack

Upstream: postfiatorg/postfiatd
Pinned commit: 0085a1ff885d6a446369cf73a4430f75af22be55
Scope: signing prefixes, canonical serialization, signing-hash construction, domain separation, malformed/mutated negative cases in a synthetic model. No Discord.

## Method and limits

harness.py is a deterministic stdlib-only synthetic serialization model (prefix + sorted fields, SHA-256 truncated), not postfiatd execution or real signature verification. Claims map in INDEX.md to citations, exact substrings checked at the pin, and harness cases. Tamper workflow expected to fail.

## Claims

- C01: STObject::getSigningHash takes a HashPrefix domain separator. Citation src/libxrpl/protocol/STObject.cpp:400-500; harness case signing_hash_prefix.
- C02: Signing serialization starts with a Serializer to which the 32-bit prefix is added first. Citation src/libxrpl/protocol/STObject.cpp:400-500; harness case prefix_first.
- C03: HashPrefix values domain-separate signing hashes by message kind. Citation src/libxrpl/protocol/STObject.cpp:1-500; harness case hash_prefix.
- C04: Transaction signing hash uses HashPrefix::txSign. Citation src/libxrpl/protocol/STTx.cpp:150-250; harness case tx_sign_prefix.
- C05: STTx::getSigningHash delegates to STObject with the tx prefix. Citation src/libxrpl/protocol/STTx.cpp:150-250; harness case sttx_signing_hash.
- C06: Validation signing hash uses HashPrefix::validation, distinct from transactions. Citation src/libxrpl/protocol/STValidation.cpp:50-150; harness case validation_prefix.
- C07: STValidation::getSigningHash delegates to STObject with validation prefix. Citation src/libxrpl/protocol/STValidation.cpp:50-150; harness case validation_signing_hash.
- C08: Serializer is the canonical byte builder for signing preimages. Citation src/libxrpl/protocol/STObject.cpp:1-500; harness case serializer_canonical.

## Reproduce

python3 harness.py
python3 verify_upstream.py
sha256sum -c MANIFEST.sha256
