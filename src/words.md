# Words

This book uses the words of the cockpit. The command line and its files use other
words for some of them. The glossary in the footer of the cockpit explains every
word it shows.

| Word | Meaning | In the command line and files |
| --- | --- | --- |
| **Rule** | One expectation, either a check or an AI review | rule |
| **Check** | A rule that a command decides | check |
| **AI review** | A rule that an AI model decides | review |
| **Advisory** | A review whose failure stops nothing | `blocking = false` |
| **Rule Set** | A versioned group of rules | rule set |
| **Checkpoint** | The moment at which rules run | execution point, `run_at`, `--at` |
| **CI**, as a checkpoint | The runs that count for requirements | `check` |
| **Run** | One execution of the rules, as sent to the server | report on your machine, attestation when sent |
| **Variant** | One of several parallel runs | context |
| **Could not run** | A rule reached no verdict | `ERROR` |
| **Register** | Store the fingerprint of a version on the server | `please register` |
| **Fingerprint** | A value computed from the files of a rule | digest |
| **Verified** | The rule that ran is the registered one | |
| **Policy** | The file that says what is mandatory | policy |
| **Class** | A group of repositories in a policy | class |
| **Requirement** | One mandatory Rule Set for one repository | assignment |
| **Required now**, **Coming up** | In force, or with a later date | stage |
| **Waiver** | An exception with a reason and an end | waiver |
| **Exemption** | A waiver, or a monitoring mode that excuses | |
| **Uses** | The version of a Rule Set in the latest CI run | bound version |
| **Needs** | The lowest version that is enough | `minimum_version` |
| **Adapter** | The program that connects a review to a model | adapter |
| **Trust** | Your permission to run rules from a repository | `please trust` |
| **Target** | A place where software is deployed | target |
| **Address for results** | Where the server accepts results | gateway URL |
| **Operator** | Who runs the server for your organization | |
