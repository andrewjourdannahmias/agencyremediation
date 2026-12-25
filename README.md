# Agency Remediation

Agency Remediation is the portfolio hub for specialist agents used across the Andrew Jourdan repositories. The site lists the properties it serves, describes the specialist roles, and provides a form that drafts an email to the agency steward.

**Live site:** [agencyremediation.com](https://agencyremediation.com/)

## Preview locally

From the repository root, run `python3 -m http.server 8000` and open [localhost:8000](http://localhost:8000/). The site is static and has no build step. The request form opens your mail app with a draft.

## Deployment

GitHub Pages deploys the root of `main`, and `CNAME` associates that deployment with the custom domain. Visitors to https://agencyremediation.com/ are served through Cloudflare from a separate copy of this repository, so update that copy after merging. `index.html` is the homepage. Cloudflare manages public DNS and sets the `X-Content-Type-Options: nosniff` response header for the apex and `www` hostnames.

The fonts (Chakra Petch, Inter and JetBrains Mono) are self-hosted in `fonts/`, so visitors' browsers send no requests to Google. They are licensed under the SIL Open Font License 1.1; license texts are in `fonts/licenses/`.

See [CONTRIBUTING.md](CONTRIBUTING.md) for review steps and [SECURITY.md](SECURITY.md) for private vulnerability reporting.

## Protecting unpublished work

See the [rights notice](LICENSE) for reuse and attribution terms. Keep unpublished plans, pricing, partner negotiations and other confidential details out of website files, commit history, issues and pull requests. Use access-controlled storage and agree on confidentiality terms before sharing sensitive details. A copyright notice does not make public information confidential.
