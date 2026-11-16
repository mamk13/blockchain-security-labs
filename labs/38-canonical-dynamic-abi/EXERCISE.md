# Exercise — Canonical dynamic ABI policy

Why does the negative decoder accept a declared33-byte payload containing only one byte? Test a pointer into the head, a valid payload behind a 32-byte gap, and an extra trailing word. Which checks express bounds, and which deliberately enforce one canonical application format?

Predict the negative control before running it. Identify a trust assumption the tests do not establish.
