# Bad Python Project — SonarQube Training Lab

This is an intentionally flawed Python project for learning static analysis.
It contains examples of:

- Code smells: unclear names, unused variables, long/nested logic, mutable global state.
- Bugs: unchecked `None`, unsafe input conversion, missing validation, mutable default argument.
- Dummy secrets: fake training-only credentials in `config.py`.
- Security hotspots: SQL string concatenation and MD5 password hashing.
- Duplications: repeated authentication and user lookup logic.
- Maintainability hotspots: nested conditionals and tightly coupled functions.

## Safety

All credentials are fake placeholders and must never be used. The SQL and hashing
examples are intentionally unsafe. Run this project only locally with test data.
Do not expose it to the internet or connect it to a real database or payment service.

## Run locally

Requires Python 3.10+.

```bash
python app.py
```

The program may fail for some inputs. That is intentional: the lab includes bugs.

## Scan with SonarQube

1. Start a local SonarQube server.
2. Install/use SonarScanner CLI.
3. From this project directory, run:

```bash
sonar-scanner
```

Configure the server URL and authentication token using your local scanner
configuration or environment variables; do not commit real tokens.

## Important note about detection

SonarQube findings depend on the installed edition, analyzers, quality profile,
and enabled rules. Secret detection may require an appropriate analyzer or
additional tool. A "security hotspot" is a review item, not necessarily a
confirmed vulnerability. Some intentional examples may be reported under
different rule names or not detected by every setup.
