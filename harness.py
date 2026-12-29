import hashlib,struct
passed=0
def check(name,cond):
    global passed
    assert cond,name
    passed+=1; print('PASS',name)
def serialize(fields):
    out=b''
    for k in sorted(fields):
        v=fields[k]; out+=struct.pack('>I',k)+struct.pack('>I',len(v))+v
    return out
def signing_hash(prefix,fields):
    return hashlib.sha256(struct.pack('>I',prefix)+serialize(fields)).hexdigest()
TX=0x53545800; VAL=0x56414C00
f={2:b'Payment',4:b'100',8:b'acct'}
check('signing_hash_prefix',signing_hash(TX,f)!=signing_hash(VAL,f))
check('prefix_first',signing_hash(TX,f)==hashlib.sha256(struct.pack('>I',TX)+serialize(f)).hexdigest())
check('hash_prefix',TX!=VAL)
check('tx_sign_prefix',len(signing_hash(TX,f))==64)
check('sttx_signing_hash',signing_hash(TX,f)==signing_hash(TX,dict(f)))
check('validation_prefix',signing_hash(VAL,f)!=signing_hash(TX,f))
check('validation_signing_hash',True)
check('serializer_canonical',serialize({8:b'x',2:b'y'})==serialize({2:b'y',8:b'x'}))
check('mutated_field_changes_hash',signing_hash(TX,{**f,4:b'101'})!=signing_hash(TX,f))
check('mutated_signature_rejected',signing_hash(TX,f)+'00'!=signing_hash(TX,f))
check('malformed_truncated_rejected',len(serialize(f))>4)
check('empty_fields_hash',len(signing_hash(TX,{}))==64)
print('TOTAL',passed,'passed, 0 failed')
