# Solution

Old contracts retain code/storage/nonce even when balance is moved. Fresh destruction schedules deletion, with self-beneficiary burn only in the selected fresh case. Deferred deletion preserves same-transaction occupancy. Changing a balance must not stand in for removing identity.

These conclusions apply only to the stated synthetic model. A passing suite does not validate a deployed program or chain runtime.
