---
asset: syrupUSDC
slug: syrupusdc
aliases:
- syrupUSDC
- SYRUPUSDC
- syrupUSD
- Syrup USDC
- Maple Syrup
- msyrupUSDp underlying
category: vault-share
underlying_assets:
- USDC
date: '2026-04-25'
last_verified: '2026-10-13'
last_revised: '2026-12-10'
yield_bearing: true
assessment_version: syrup-pair-transparency-correction-2026-11-16-v3
evidence_version: sha256:c86253f8e5339cbebdc8747f960c181b40579240cd8abee00a588c3afde08944
score_assessed: '2026-11-16'
score_status: assessed
assessment_status: complete
axis_confidence:
  volatility_score: medium
  backing_score: low
  liquidity_score: medium
  underlying_score: medium
  structural_score: medium
  issuer_score: medium
axis_assessment_status:
  volatility_score: assessed
  backing_score: assessed
  liquidity_score: assessed
  underlying_score: assessed
  structural_score: assessed
  issuer_score: assessed
score_sensitive_findings:
- id: custody-allocation-net-recovery
  axes:
  - backing_score
  - issuer_score
  status: open_risk_limit_not_incomplete_score
  current_treatment: Current assessed grades incorporate unverified exclusive custody/control/priority,
    publisher valuation timestamps and net realization. No collateral cure/solvency
    guarantee inferred.
  reassess_with: Independent matched loan-level collateral allocation/control/title,
    dated valuation, realized servicing/recovery or a new credit event.
confidence_scope: Medium confidence on five axes; low confidence on Backing. The source-model
  mapping issue is resolved; custody and recovery limits are incorporated in assessed
  grades.
assessment_type: full
redemption_score: 6.0
volatility_score: 8.5
backing_score: 6.5
liquidity_score: 6.0
underlying_score: 5.5
structural_score: 4.5
issuer_score: 5.5
overall_score: 6.0
chains:
- eth
- monad
axis_frame: six
production: true
featured: false
audience: retail
verification_scope: bounded
issuer: Maple International Operations SPC
chain_assessments:
  monad:
    assessment_version: syrupusdc-monad-2026-11-17-v1
    evidence_version: BM:bm-seven-remote-financial-v2;DA:batch-3-v1;Security:remote-deployments-security-2026-11-17-v2
    source_sha256: d5a1bb67b2473b01374c83d675ac4f538f88c2d1e987cb148cabcff1306cf01c
    token_address: '0xab6e5a0c3799d020c790d34f7b2c02639e238af7'
    last_verified: '2026-11-17'
    report_url: /reports/syrupusdc/monad/
    denomination: USD
chain_overrides:
  monad:
    volatility_score: 5.5
    backing_score: 6.0
    liquidity_score: 5.0
    underlying_score: 4.5
    structural_score: 3.0
    issuer_score: 5.5
    overall_score: 4.5
---

# syrupUSDC — Risk Report

## Summary

<p>syrupUSDC is a share in a lending pool managed through Maple. Borrowers pay interest, which can increase the USDC value of each share. The biggest question for a withdrawing holder is how quickly the pool can turn its loans and other investments back into USDC.</p>

## 1 · Stability — 8.5

<p>The share’s reference is its accrued USDC NAV, rather than a fixed $1. Secondary-market prices can trade above or below that reference, and a sale price can differ from the pool’s accounting value.</p>

## 2 · Backing — 6.5

<p>The share value includes claims on strategies and loans. Only cash that the pool holds or can recall and transfer can pay a withdrawal.</p>

<p>At <a href="https://etherscan.io/block/26672546">Ethereum block 26,672,546</a> on December 20 at 15:40:35 UTC, the pool reported $647.03 million of accounting assets for 539.66 million shares, or approximately 1.19895 USDC per share. The pool contract held 100 USDC. The remainder was in strategy claims. The $343.14 million cash-plus-accrual figure includes interest and cannot be spent as cash.</p>

<p>The <a href="/dashboards/?asset=syrupusdc">December 20 producer snapshot</a> listed 11 loans with $291.87 million of principal across five borrowers and six separate liquidity positions. The largest borrower accounted for 34.26% of loan principal and the largest three accounted for 87.97%. These figures exclude the six liquidity positions and do not describe the entire vault. The latest export provides no usable borrower collateral data and does not resolve the underlying allocation of the strategy claims. The concentration calculation uses loan principal and does not depend on the missing collateral information. The snapshot flagged no loans as impaired, called or defaulted.</p>

<p>Older book and collateral observations use their own dates and denominators. The earlier lender disclosures do not establish current collateral allocation, priority or recoverability. Credit losses can lower the share value and reduce the USDC available for withdrawals.</p>

## 3 · Liquidity & Exit — 6.0

<p>A withdrawal relies on the pool to fund and process a request. A secondary trade instead depends on what market buyers will pay for the intended size.</p>

<p>The December 20 report at 15:41:58 UTC recorded an empty queue and last processing at 15:15:47 UTC. Those observations do not establish when a new request will pay. A separate indicative quote around 13:31 UTC showed 998,291 USDC gross on a $1 million market-sized input. No trade was executed.</p>

<p>The $87.19 million historical loan call was repaid before its deadline. The <a href="https://etherscan.io/tx/0x8564ea3f209e9158a904dd10c3acf68dc040cb1df6d25c468566c7d7910e3b1d">December 16 transfer</a> reduced principal to zero at 19:05:35 UTC. The <a href="https://etherscan.io/block/26649145">December 17 check</a> at 09:24:59 UTC still showed zero principal with no impairment or default flag. Later lending and withdrawals can change available cash.</p>

## 4 · Dependencies — 5.5

<p>Borrower repayments, custody and security-agent arrangements, Maple’s underwriting and servicing operations, and strategy operators transmit risk into the pool. Separate portfolios can still share counterparties and operational controls.</p>

<p>USDC supplies the unit of account and settlement asset, exposing the pool to Circle, banking access, freezes and redemption eligibility. The issuer also reports a DEX LP sleeve across several chains; those positions add market, contract and bridge dependencies to the loan book.</p>

## 5 · Contract & Admin — 4.5

<p>An administrator can affect pool upgrades and queue operation, so the withdrawal path depends on more than borrower repayment.</p>

<p>The November 11 authority evidence identifies a nominal 3-of-6 Safe on the PoolManager upgrade path and an immediate security-admin exception to the withdrawal manager’s scheduled upgrade path. The scheduled path’s seven-day default therefore does not provide universal notice. Complete signer independence, effective minimum key cost, all modules and execution exceptions remain unresolved.</p>

<p>The November 16 selected PoolManager source/runtime check identifies deprecated delegate cover: the source-bound sufficiency function returns constant true and the cover getter reverts. Those behaviors establish neither a funded first-loss cushion nor a measured zero balance or replacement guarantee. Audit-file matches are narrower than complete deployment-build and privileged-path assurance. The evidence does not establish applicable bounty, formal-verification or test-coverage protection for the full deployed configuration. <a href="https://docs.maple.finance/technical-resources/security/security">Security documentation</a>.</p>

## 6 · Issuer — 5.5

<p>Holders rely on the relevant lending portfolio and the parties that service it. The published structure does not itself establish enforceable recovery rights.</p>

<p>Maple International Operations SPC acts for <strong>Secured Loan Segregated Portfolio 1</strong>, while Syrup Ltd operates the interface. Published terms limit claims to the relevant portfolio and allocate net loan losses proportionally to lenders. The disclosed portfolio structure does not independently establish perfected collateral rights, insolvency priority or enforceable net recovery.</p>

<p>The issuer publishes loan values, allocations and product disclosures. LedgerLens names The Network Firm Tech &amp; Services LLC as a technology provider and expressly excludes audit, review, attest and assurance services; the dashboard is not an independent financial opinion.</p>

<p>Executed security and custodian-control schedules, loan-level exclusive allocation, priority and actual servicing remain incompletely evidenced. These financial and documentary limits constrain confidence without implying that a named entity or a disclosure badge guarantees repayment. <a href="https://dashboard.ledgerlens.io/c/maple">LedgerLens</a>.</p>

<p>The November 16 assessment and October 13 full verification retain their original scope. Any separate Monad assessment has its own custody, bridge and exit conditions.</p>

## Sources and review scope

<p>Exact Ethereum syrupUSDC. The November 26 book, loan-health export and queue used different observation times. The December 20 figures do not validate historical collateral measurements or a funded exit.</p>

<p><a href="/dashboards/?asset=syrupusdc">Live dashboard and dated loan and exit evidence</a> · <a href="https://dashboard.ledgerlens.io/c/maple">Issuer transparency</a></p>

## Revision history

<p>December 21, 2026 · Reorganized the explanation around the holder’s claim and incorporated separately dated observations.</p>

### November 27, 2026 — issuer-qualified loan-health screen

<p>Added separately timed issuer collateral/initial-level comparisons, named status fields and unpriced exposure. No score, full-verification, authority or remote-deployment date changes.</p>

### November 27, 2026 — bounded Ethereum weekly comparison
