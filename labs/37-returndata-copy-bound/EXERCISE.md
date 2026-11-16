# Exercise — Return-data copy bound

Compare collect(..., guarded=False) with the default. Both reject 257 bytes at cap 256. Why is only one rejection early enough? Add a test at cap 32 with 33 bytes of failure data. Should a truncated diagnostic ever be passed to a semantic decoder as a complete result?

Predict the negative control before running it. Identify a trust assumption the tests do not establish.
