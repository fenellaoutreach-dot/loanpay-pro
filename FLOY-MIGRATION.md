# Floy Finance — migration preview

This branch preserves the original LoanPay main branch. Run `python3 scripts/build_floy_preview.py` from the repository root. The generated static output directory is `dist-floy`. Cloudflare Pages preview settings: branch `floy-finance`, framework None, build command `python3 scripts/build_floy_preview.py`, output `dist-floy`.

The preview is deliberately noindex at both HTML and HTTP levels; do not attach the production domain or change DNS yet. No legacy support/donation page or payment QR is copied. The existing public GitHub issue tracker is preserved for non-sensitive technical feedback. The dedicated Floy contact mailbox is not configured by this change.

Release gates: resolve any old-domain manual action/content issues rather than circumventing search enforcement; verify floy.pro history and Search Console manual actions/security; confirm trademark clearance (EU record 018574989 is a potential conflict); provision and test contact address; verify official French sources, guide quality, formula regression, internal links and mobile layout; configure verified privacy/consent requirements if monetizing. Remove noindex only after those gates are met and public launch is authorized. No automatic redirects from LoanPay, tracking IDs, or AdSense approvals are assumed.
