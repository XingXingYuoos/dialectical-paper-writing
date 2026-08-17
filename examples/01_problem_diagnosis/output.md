# Output

## Replacement argument blueprint

Cross-dataset transfer failure can reflect several forms of distribution shift. In this scenario, two accounts deserve separate tests: performance may primarily follow dataset identity, or it may depend on whether the training data cover the physiological variation represented in the target cases. These accounts are not distinguished by proposing a profile-aware model or by observing an aggregate improvement. They diverge only if a pre-specified measure of profile similarity explains transfer variation beyond dataset identity under the same splits, preprocessing, information access, and tuning budget. The study should therefore test that incremental prediction before making a profile-related mechanism claim. If profile information improves a model without distinguishing the accounts, the supported conclusion is empirical utility in the evaluated setting, not evidence that physiological coverage caused the transfer pattern.

## Claim–test contract

| Field | Contract |
|---|---|
| Claim | Profile similarity adds explanatory information beyond dataset identity |
| Comparator | Dataset-identity account under identical controls |
| Positive pattern | Pre-specified profile information explains stable residual transfer variation |
| Null pattern | Narrow the contribution to utility, or reject the added explanatory claim |
| Mixed or reversed pattern | Identify the condition that changes the relationship; do not average it away |
| Falsifier | Profile similarity adds no reliable information after dataset and confound controls |
| Boundary | Conclusions apply only to the tested populations, splits, profile definition, and information setting |

## What remains external

The actual profile definition, confound set, statistical model, datasets, measurements, and results require author decisions and empirical work. Prose alone cannot establish them.
