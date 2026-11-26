# Solution

Balance is not the collision predicate. A nonzero nonce or nonempty code rejects creation; prefunding alone does not. Setting nonce before the constructor blocks same-destination recursive creation. The unsafe path both rejects valid prefunding and permits a recursion the corrected model rejects.

These conclusions apply only to the stated synthetic model. A passing suite does not validate a deployed program or chain runtime.
