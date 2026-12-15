# Security policy

This policy covers the current Agency Remediation site at `agencyremediation.com` and the code that serves it from this repository.

## Report a vulnerability

Email [steward@agencyremediation.com](mailto:steward@agencyremediation.com?subject=Agency%20Remediation%20security%20report) with the affected URL or file, steps to reproduce, and the potential impact. Redact credentials and personal data from any evidence.

Please report suspected vulnerabilities privately and give the maintainer time to investigate before publishing details. Use GitHub issues for ordinary bugs and content corrections.

## Workflow safeguards

Repository workflows use reviewed action releases pinned to full commit SHAs,
read-only repository permissions for checks, and explicit job timeouts. Checkout
does not persist credentials. Dependabot proposes weekly action updates; review
them before merging. Deployment permissions are granted only where needed. CodeQL security analysis
has a separate job with permission to upload security results; it scans Actions,
JavaScript, and Python where present on pull requests, main, and a weekly schedule.

The Static site and input safety job runs `python3 scripts/check_site.py` on pull requests and pushes to main.

GitHub-hosted workflow logs remain subject to retention and deletion permissions.
These workflow safeguards do not create an immutable external log archive or an
automatic anomaly-based token revocation service. Keep credentials narrowly scoped
and revoke exposed credentials promptly. VS Code extension enforcement belongs in
application or managed-device policy, not repository extension recommendations.
