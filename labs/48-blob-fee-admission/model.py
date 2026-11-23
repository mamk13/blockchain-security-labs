"""Selected EIP-4844 admission/settlement arithmetic; no blob validation."""
from dataclasses import dataclass
GAS_PER_BLOB=131072

@dataclass(frozen=True)
class Result:
    maximum: int
    execution_charge: int
    blob_charge: int
    remaining: int

def settle(balance, value, limit, used, cap, tip, base, count, blob_cap, blob_base,
           *, success=True, max_blobs=6, vulnerable=False):
    numbers=(balance,value,limit,used,cap,tip,base,count,blob_cap,blob_base,max_blobs)
    if any(type(x) is not int or not 0 <= x < 2**256 for x in numbers):
        raise ValueError('uint256 fixture required')
    if (type(success) is not bool or not 1 <= count <= max_blobs or used > limit
            or tip > cap or base > cap or (blob_cap < blob_base and not vulnerable)):
        raise ValueError('invalid fee or count')
    blob_gas=count*GAS_PER_BLOB
    maximum=limit*cap + (0 if vulnerable else blob_gas*blob_cap)
    if balance < value+maximum:
        raise ValueError('cannot afford both maximum commitments')
    execution=used*(base+min(tip,cap-base))
    # Blob data availability charge survives execution failure.
    blob_charge=blob_gas*blob_base if (success or not vulnerable) else 0
    return Result(maximum,execution,blob_charge,
                  balance-execution-blob_charge-(value if success else 0))
