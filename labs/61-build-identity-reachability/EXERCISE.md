# Exercise
A build identity has no direct permission to read `key`. It can delegate to `ops`, which can delegate to `signer`; `signer` reads `key`.
Predict both admission results before running the tests. Remove one edge, then add a second route. Which cut still protects the selected resource? Explain why stripping environment variables does not change this graph.
Extend the matrix-oracle test to include self-edges. Which assumption would fail if an IAM condition made an edge usable only at a particular time?
