<!-- Generated from README.template.md by scripts/build.py. Edit the template, not this file. -->

## Ayham

I work on application security and open source tooling. Most of my time goes into vulnerability detection: reproducing published CVEs in lab environments, writing checks for them, and fixing false positives in existing scanners. I also contribute to the developer tools and data sets that those projects depend on.

**Focus areas:** vulnerability research and detection engineering, security advisory data, developer tooling and schemas.

### Open source

147 pull requests merged into 20 projects I don't maintain, with 47 currently in review.

| Project | Merged |
| --- | ---: |
| [SchemaStore/schemastore](https://github.com/SchemaStore/schemastore) | [27](https://github.com/search?q=author%3AAyham970%20type%3Apr%20is%3Amerged%20repo%3ASchemaStore/schemastore&type=pullrequests) |
| [projectdiscovery/nuclei-templates](https://github.com/projectdiscovery/nuclei-templates) | [20](https://github.com/search?q=author%3AAyham970%20type%3Apr%20is%3Amerged%20repo%3Aprojectdiscovery/nuclei-templates&type=pullrequests) |
| [enthec/webappanalyzer](https://github.com/enthec/webappanalyzer) | [17](https://github.com/search?q=author%3AAyham970%20type%3Apr%20is%3Amerged%20repo%3Aenthec/webappanalyzer&type=pullrequests) |
| [devicons/devicon](https://github.com/devicons/devicon) | [11](https://github.com/search?q=author%3AAyham970%20type%3Apr%20is%3Amerged%20repo%3Adevicons/devicon&type=pullrequests) |
| [rubysec/ruby-advisory-db](https://github.com/rubysec/ruby-advisory-db) | [10](https://github.com/search?q=author%3AAyham970%20type%3Apr%20is%3Amerged%20repo%3Arubysec/ruby-advisory-db&type=pullrequests) |
| [endoflife-date/endoflife.date](https://github.com/endoflife-date/endoflife.date) | [8](https://github.com/search?q=author%3AAyham970%20type%3Apr%20is%3Amerged%20repo%3Aendoflife-date/endoflife.date&type=pullrequests) |
| [microsoft/winget-pkgs](https://github.com/microsoft/winget-pkgs) | [8](https://github.com/search?q=author%3AAyham970%20type%3Apr%20is%3Amerged%20repo%3Amicrosoft/winget-pkgs&type=pullrequests) |
| [python/typeshed](https://github.com/python/typeshed) | [7](https://github.com/search?q=author%3AAyham970%20type%3Apr%20is%3Amerged%20repo%3Apython/typeshed&type=pullrequests) |
| 12 other projects | 39 |

### Selected work

**Security**

- [nuclei-templates #17642](https://github.com/projectdiscovery/nuclei-templates/pull/17642): detection for LiteLLM server-side template injection leading to RCE (CVE-2026-37004)
- [nuclei-templates #17646](https://github.com/projectdiscovery/nuclei-templates/pull/17646): detection for H2 Database console pre-auth RCE (CVE-2022-23221)
- [nuclei-templates #18324](https://github.com/projectdiscovery/nuclei-templates/pull/18324): time-based SQL injection check for CMS Made Simple (CVE-2019-9053)
- [nuclei-templates #18396](https://github.com/projectdiscovery/nuclei-templates/pull/18396): fixed a false positive in the CouchDB CVE-2017-12635 template
- [nuclei #8010](https://github.com/projectdiscovery/nuclei/pull/8010): WebSocket subprotocol support in the nuclei engine
- [OWASP WSTG #1824](https://github.com/OWASP/wstg/pull/1824): corrected the subdomain takeover testing commands

**Developer tooling**

- [SchemaStore #6859](https://github.com/SchemaStore/schemastore/pull/6859): TypeScript 7 compiler options in the tsconfig schema
- [SchemaStore #6858](https://github.com/SchemaStore/schemastore/pull/6858): Poetry 2 keys in the pyproject schema

### Recently merged

| Date | Project | Pull request |
| --- | --- | --- |
| 2026-12-30 | FriendsOfPHP/security-advisories | [Add laravel/telescope CVE-2026-159167 (stored XSS in mail preview)](https://github.com/FriendsOfPHP/security-advisories/pull/941) |
| 2026-12-30 | FriendsOfPHP/security-advisories | [Add rosell-dk/webp-convert CVE-2026-155831 (TLS certificate verification disabled)](https://github.com/FriendsOfPHP/security-advisories/pull/942) |
| 2026-12-30 | SchemaStore/schemastore | [fix(yamllint): accept -1 to disable braces, brackets and comments spacing checks](https://github.com/SchemaStore/schemastore/pull/7146) |
| 2026-12-30 | SchemaStore/schemastore | [fix(prometheus.rules): accept the metadata block of recording rules (Prometheus 3.17)](https://github.com/SchemaStore/schemastore/pull/7147) |
| 2026-12-30 | SchemaStore/schemastore | [fix(pubspec): accept a dependency map with only a version](https://github.com/SchemaStore/schemastore/pull/7148) |
| 2026-12-28 | rubysec/ruby-advisory-db | [Add pdf-reader GHSA-8pfq-4m37-x9h7 and GHSA-gw54-prvv-3882 (fixed in 2.18.0)](https://github.com/rubysec/ruby-advisory-db/pull/1420) |

[All pull requests](https://github.com/search?q=author%3AAyham970+type%3Apr+-user%3AAyham970&type=pullrequests&s=created&o=desc)

### Tools

Python, Go, Bash, PowerShell, JavaScript and TypeScript. Linux, Docker, Kubernetes and GitHub Actions. Nuclei and Sigma.

<sub>Numbers update automatically. Last update: 2026-12-31 11:46 UTC.</sub>
