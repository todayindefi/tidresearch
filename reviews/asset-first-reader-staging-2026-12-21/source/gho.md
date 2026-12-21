---
asset: GHO
slug: gho
aliases:
- GHO
- Aave GHO
chains:
- eth
- arb
- base
- plasma
- monad
- mantle
category: stablecoin
peg_mechanism: crypto-overcollateralized
assessment_type: full
date: '2026-06-07'
last_verified: '2026-08-29'
last_revised: '2026-11-25'
featured: false
production: true
issuer: Aave DAO
audited_reserves: false
market_cap_approx: 699000000
axis_frame: six
peg_mechanism_score: 5.5
backing_score: 6.0
liquidity_score: 6.0
underlying_score: 6.0
structural_score: 4.0
issuer_score: 6.5
overall_score: 5.5
chain_assessments:
  plasma:
    assessment_version: gho-plasma-2026-11-17-v1
    evidence_version: BM:bm-seven-remote-financial-v2;DA:batch-3-v1;Security:remote-deployments-security-2026-11-17-v2
    source_sha256: f8a25dd64df1b507a33d27a35138a83d9a13a6acd38d964953c4edca48ccde37
    token_address: '0xb77e872a68c62cfc0dfb02c067ecc3da23b4bbf3'
    last_verified: '2026-11-17'
    report_url: /reports/gho/#deployment-plasma
    denomination: USD
  monad:
    assessment_version: gho-monad-2026-11-17-v1
    evidence_version: BM:bm-seven-remote-financial-v2;DA:batch-3-v1;Security:remote-deployments-security-2026-11-17-v2
    source_sha256: d0e0668ebbf4e14c39bd6760584670bacd99433df97c1dc3f52eba7d260bd854
    token_address: '0xfc421ad3c883bf9e7c4f42de845c4e4405799e73'
    last_verified: '2026-11-17'
    report_url: /reports/gho/#deployment-monad
    denomination: USD
  mantle:
    assessment_version: gho-mantle-2026-11-17-v1
    evidence_version: BM:bm-seven-remote-financial-v2;DA:batch-3-v1;Security:remote-deployments-security-2026-11-17-v2
    source_sha256: 2bf166d502a698aca536aacb7f04b1cf5ffa0c1b9845a4f77add33f4e1190f70
    token_address: '0xfc421ad3c883bf9e7c4f42de845c4e4405799e73'
    last_verified: '2026-11-17'
    report_url: /reports/gho/#deployment-mantle
    denomination: USD
chain_overrides:
  plasma:
    peg_mechanism_score: 4.5
    backing_score: 5.5
    liquidity_score: 4.5
    underlying_score: 4.5
    structural_score: 3.5
    issuer_score: 6.5
    overall_score: 4.5
  monad:
    peg_mechanism_score: 4.5
    backing_score: 5.5
    liquidity_score: 4.5
    underlying_score: 4.5
    structural_score: 3.5
    issuer_score: 6.5
    overall_score: 4.5
  mantle:
    peg_mechanism_score: 4.5
    backing_score: 5.5
    liquidity_score: 3.0
    underlying_score: 4.5
    structural_score: 4.0
    issuer_score: 6.5
    overall_score: 4.0
  arb:
    structural_score: null
  base:
    structural_score: null
assessment_version: gho-ethereum-contract-admin-2026-11-25-v2
evidence_version: gho-authority-accepted-2026-10-30;gho-assurance-specifications-2026-11-25-v1;gho-council-signers-2026-11-25-v1
token_address: '0x40d16fc0246ad3160ccc09b8d0d3a2cd28ae6c2f'
verification_scope: bounded
live_dashboard_url: https://tidresearch.com/dashboards/?asset=gho
---

# GHO — Risk Report

## Summary

<p>GHO is Aave’s dollar stablecoin. Borrowers can create it against collateral, and approved contracts can issue it through other routes. A holder who wants dollars usually needs a market buyer or a stability module with enough of the desired stablecoin.</p>

## Deployment scope

<p>The financial and authority observations below apply to Ethereum. Plasma, Monad and Mantle have separately scoped observations and grades.</p>

## 1 · Stability — 5.5

<p>GHO targets one dollar through lending repayment, facilitator issuance and stability-module mechanisms. Their effectiveness depends on module configuration, available inventory and successful holder execution.</p>

## 2 · Backing — 6.0

<p>Issuance counts how much GHO facilitators created. It does not establish what borrowers pledged, how other debt competes for those assets, or how much could be recovered.</p>

<p>The <a href="/dashboards/?asset=gho">latest public dashboard observation inspected</a> remains December 17. At <a href="https://etherscan.io/block/26649360">Ethereum block 26,649,360</a> at 10:07:59 UTC, 710 million origin GHO comprised 185 million in lending, 310 million in stability allocation, and 215 million in remote allocations. Of the stability allocation, 251.266 million was idle. These figures reconcile issuance only. The earlier November 25 inventory observation has its own clock and does not measure this December 17 snapshot.</p>

<p>The December 16 TokenLogic model attributed $408.915 million of collateral to 266.576 million issued GHO, or 153.4%, on its own perimeter. It uses a different allocation and denominator from the origin issuance snapshot. Other debt can compete for recoveries, and borrower-level collateral and independently recoverable coverage remain unverified.</p>

<p>Ethereum Core accounts for $126.51m of the model’s $142.34m excess collateral. Horizon has a thinner margin at 116.10% of its allocated GHO. Surplus attributed to one market may be unavailable to cover losses elsewhere.</p>

<p>TokenLogic classified $180.02m, or 44.02% of collateral, as BTC- or ETH-correlated. A simultaneous 30% fall in those marks would reduce modeled coverage from 153.40% to <strong>133.14%</strong>. A 50% fall would leave <strong>119.63%</strong>. These static scenarios hold all other marks, allocations and issuance constant. Individual borrowers can face liquidation well before aggregate coverage reaches par. The scenarios exclude liquidation costs and changes in competing claims.</p>

## 3 · Liquidity & Exit — 6.0

<p>A holder can sell GHO or use an eligible stability-module swap. The amount available depends on the requested output token and the specific module’s inventory and limits.</p>

<p>Holders can seek a secondary-market sale or a permitted stability-module swap. Borrower repayment, cross-chain return, module exchange and final underlying withdrawal are distinct routes. Module inventory, direction, fees, freezes and wrapper liquidity can constrain settlement; GHO does not confer a universal bank-style dollar cash-out right.</p>

<p>At separate October 30 pins, Monad used <strong>47.20m of a 50m GHO entity limit</strong> and Plasma <strong>43.02m of 50m</strong>. Those limits differ from <strong>49m wrapper-unit exposure caps</strong>. Idle reserve GHO supports a different swap direction and is not automatically dollar liquidity for sellers. Borrowers additionally depend on repayment-token availability, interest, collateral prices and liquidation permissions.</p>

## 4 · Dependencies — 6.0

<p>Lending, stablecoin wrappers and cross-chain messaging can each interrupt different routes. Idle GHO does not measure the stablecoin available to a seller.</p>

<p>Per-reserve oracle and downstream mapping remain incomplete. The Council minting authority belongs under Contract &amp; Admin; it does not create an additional independent dependency. The six measured/identified paths are not an exhaustive inventory or an additive portfolio.</p>

## 5 · Contract & Admin — 4.0

<p>A change in GHO issuance or in a stability module can alter the price and the route available to a holder. Some authorities can act immediately. The roles and limits below apply to their reviewed deployments.</p>

<p>At Ethereum block <strong>26,304,162</strong>, October 30 <strong>07:45:11 UTC</strong>, the <strong>2-of-3 Risk Council</strong> is a MINTER_ROLE holder on mainnet direct facilitator <code>0xE9ac5231fAecb633dA0Fe85Fcb2785b8363427d2</code>. Its bucket was full at <strong>310m GHO level / 310m capacity</strong>. The same Council can use the bucket steward to raise capacity and then mint to an arbitrary recipient without a DAO payload or execution timelock.</p>

<p>Distinct <strong>5-of-9 guardians</strong> can cancel unexecuted DAO payloads. They cannot pre-cancel an immediate Council transaction. Different signer addresses do not prove independent human operators or key custody.</p>

<p>At Ethereum block <strong>26,489,415</strong>, November 25 <strong>03:09:47 UTC</strong>, the Council remained <strong>2-of-3</strong> and the direct facilitator’s Council mint-role read returned <strong>true</strong>. Two owner addresses changed since the October 30 list. The current nested owners were <strong>2-of-5</strong> at <code>0x2B99790c35a401be873FA7Eb514D9220736BB1cA</code>, <strong>2-of-4</strong> at <code>0x0341F189E9a56bd146E6FC4F6295ced38B6A8e3c</code>, and <strong>2-of-5</strong> at <code>0x9DE1d45e2786b03498289959203F25b29B4D1193</code>. Their sampled underlying owner-address lists were disjoint. The ordinary signature path requires at least four approvals across two nested lists; this does not establish independent human signers, custody, or the absence of alternate authorization paths. The replacement owners are not attributed to any organization. This signer/membership observation does not establish a new delay or veto. The combined mint/capacity/DAO/guardian authority review remains dated <strong>October 30 07:45:11 UTC</strong>. Ethereum Contract &amp; Admin <strong>4.0</strong>, overall <strong>5.5</strong> unchanged. <a href="https://etherscan.io/block/26489415">Signer block</a>.</p>

<p>The source/runtime comparison uses the October 30 authority observation. The deployed Ethereum token and flash minter top-level source files match Sigma Prime’s reviewed revision <code>790e6d2</code> byte-for-byte. Imported dependencies, build settings and complete deployed fix correspondence remain open. The active lending and direct minters still lack exact audit correspondence. GSM and reserve coverage is partial. <a href="https://github.com/aave-dao/gho-origin/blob/main/audits/2023-07-06_SigmaPrime.pdf">Sigma Prime review</a></p>

<p>Aave’s published Immunefi terms list GHO and named facilitator components, with a <strong>$1 million</strong> critical program ceiling. Coverage of each installed upgrade and third-party CCIP dependency remains open. AIP 529 documents a GHO bounty payout proposal. Actual payment was not verified. The repository publishes tests and Certora documents machine-checkable rules for the original implementation. The deployed token and flash-minter source files differ from Certora’s proved revision, and whole-build test execution remains unverified. <a href="https://immunefi.com/bug-bounty/aave/scope/">Bounty scope</a> · <a href="https://www.certora.com/reports/aave-gho">Certora evidence</a></p>

<p>The ordinary DAO controller path had a one-day execution floor. The October 30 fork test raised the eligible bucket from 310 million to 620 million and minted one wei to the configured reserve. Later increases depend on the more-than-86,400-second interval and configured rules. This was a test, rather than an executed issuance. The Ethereum token has fixed code; the facilitators, modules and controllers retain different authority. Selected source and audit matches do not establish full deployed or cross-chain coverage.</p>

## 6 · Issuer — 6.5

<p>GHO is governed by Aave DAO, with public proposals/voting and delegated operational stewards. Its governance organization, public decision record and disclosed operating framework provide operating accountability. It does not establish a legal guarantor, independently audited issuer finances or universal holder par-redemption rights.</p>

## Sources and review scope

<p>Ethereum issuance, backing, liquidity and authority evidence use different source clocks. The November 25 nested inventory remains a distinct historical observation from December 17 issuance.</p>

<p><a href="/dashboards/?asset=gho">Live dashboard and dated financial evidence</a></p>

## Revision history

<p>December 21, 2026 · Reorganized the explanation around the holder’s claim and incorporated separately dated observations.</p>

<p>2026-11-27: editorial presentation and public-link cleanup only. Scores, financial observations, assessment versions and verification clocks unchanged.</p>

<ul>
<li>
<p><strong>2026-11-25 — Council signer delta:</strong> Two Council owner addresses changed at block 26,489,415; current nested thresholds and mint-role read added without attributing replacements, renewing the October 30 combined authority clock or changing 4.0/5.5.</p>
</li>
<li>
<p><strong>2026-11-25:</strong> Adopted the completed Ethereum Contract &amp; Admin 4.0 assessment, scoped audit/specification/test/bounty evidence, and separately clocked module inventory and quotes. Overall 5.5 retained; separate remote reviews remain on staging; authority remains October 30.</p>
</li>
<li>
<p><strong>2026-11-17:</strong> Separate Plasma, Monad and Mantle staging assessments retain their own versions and source dates. They are not promoted by this Ethereum release.</p>
</li>
<li>
<p><strong>2026-10-30 — Targeted authority and architecture correction.</strong> Incorporated the accepted authority evidence and selected common financial source from the source assessment at commit <code>7c76bf6</code>. Distinguished the immediate 2-of-3 Council mint path from delayed DAO execution and guardian cancellation; fixed Ethereum token implementation from administrable/upgradeable surrounding components; and current RemoteGSMs from legacy seized modules. Issuance reconciliation and wrapper inventory are not independently realizable backing. All numeric scores and the August 29 full-verification date remain unchanged; Contract &amp; Admin 6.0 is historical and pending reassessment.</p>
</li>
<li>
<p><strong>2026-09-08 — Historical supply/facilitator observation.</strong> Archived with the earlier report; its module/authority rationale is superseded by the dated evidence above.</p>
</li>
</ul>
