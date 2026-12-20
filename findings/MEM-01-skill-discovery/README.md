# MEM-01 extension · Discovering a skill from a request
20 December 2026 · Synthetic pilot, separate from the [private memory selection study](../MEM-01/).

A frozen BGE-M3 encoder plus a 3,075-parameter logistic classifier routed 22/24 requests correctly. It missed an invoice-reader adaptation and unnecessarily selected project governance for a date-picker edit. The latter failed the zero false activation criterion. Nothing was deployed.

| Method | Model adaptation /8 | Project continuity /8 | Neither /8 | Total /24 |
|---|---:|---:|---:|---:|
| Cognitum automatic | 0 | 0 | 8 | 8 |
| Accept first suggestion | 6 | 3 | 4 | 13 |
| TF-IDF logistic | 7 | 8 | 5 | 20 |
| BGE-M3 logistic | 7 | 8 | 7 | 22 |

One author wrote the test before the training examples. Each class has 16 training and eight test items. No exact overlap, but related scenarios and vocabulary limit generalization. S means Situational Learning, P Project Foundation and N neither. Cognitum Assist used auto mode with execution disabled. The suggestion policy is simulated. Warm median times were 5.29 ms including the GPU encoder and 0.10 ms for the classifier alone.

Training inputs and test labels are synthetic. The public predictions replace a machine path with an encoder revision. The training script pins that snapshot. See [MEM-02](../MEM-02/) for audit and replay instructions.
