---
asset: sUSDe
slug: susde
aliases:
- sUSDe
- Staked USDe
- Ethena Staked USDe
chains:
- eth
- arbitrum
- base
- optimism
- bnb
- mantle
- blast
- fraxtal
- monad
- plasma
category: vault-share
underlying_assets:
- USDe
date: '2026-06-10'
yield_bearing: true
assessment_type: full
denomination: USD
last_verified: '2026-11-17'
last_revised: '2026-12-10'
score_status: assessed
score_assessed: '2026-11-17'
issuer: USDe underlying issued by Ethena BVI Limited; separate wrapper repayment guarantor
  not established
chain_overrides:
  arbitrum:
    volatility_score: null
    backing_score: null
    liquidity_score: null
    underlying_score: null
    structural_score: null
    issuer_score: null
    redemption_score: null
    overall_score: null
  base:
    volatility_score: null
    backing_score: null
    liquidity_score: null
    underlying_score: null
    structural_score: null
    issuer_score: null
    redemption_score: null
    overall_score: null
  optimism:
    volatility_score: null
    backing_score: null
    liquidity_score: null
    underlying_score: null
    structural_score: null
    issuer_score: null
    redemption_score: null
    overall_score: null
  bnb:
    volatility_score: null
    backing_score: null
    liquidity_score: null
    underlying_score: null
    structural_score: null
    issuer_score: null
    redemption_score: null
    overall_score: null
  mantle:
    volatility_score: null
    backing_score: null
    liquidity_score: null
    underlying_score: null
    structural_score: null
    issuer_score: null
    redemption_score: null
    overall_score: null
  blast:
    volatility_score: null
    backing_score: null
    liquidity_score: null
    underlying_score: null
    structural_score: null
    issuer_score: null
    redemption_score: null
    overall_score: null
  fraxtal:
    volatility_score: null
    backing_score: null
    liquidity_score: null
    underlying_score: null
    structural_score: null
    issuer_score: null
    redemption_score: null
    overall_score: null
  monad:
    volatility_score: null
    backing_score: null
    liquidity_score: null
    underlying_score: null
    structural_score: null
    issuer_score: null
    redemption_score: null
    overall_score: null
  plasma:
    volatility_score: null
    backing_score: null
    liquidity_score: null
    underlying_score: null
    structural_score: null
    issuer_score: null
    redemption_score: null
    overall_score: null
unassessed_chains:
- arbitrum
- base
- optimism
- bnb
- mantle
- blast
- fraxtal
- monad
- plasma
volatility_score: 6.5
backing_score: 6.0
liquidity_score: 6.0
underlying_score: 5.5
structural_score: 5.5
issuer_score: 6.5
overall_score: 6.0
axis_frame: six
assessment_status: complete
axis_assessment_status:
  volatility_score: assessed
  backing_score: assessed
  liquidity_score: assessed
  underlying_score: assessed
  structural_score: assessed
  issuer_score: assessed
production: true
trust_disclaimer: false
assessment_version: susde-six-axis-2026-11-17-v1
evidence_version: BM:bm-phase2-ethena-selected-six-axis-v3-envelope;DA:staking-operating-delta-v2;TokenAnalyst:staking-token-rights-v1;Security:staking-assets-security-v1
selected_evidence_sha256: 4701ff9cfbf03e942ea9c2dcfa3acf2fffefa2adf558127e5a2fc5272e92e654
token_address: '0x9d39a5de30e57443bff2a8307a4256c8797a3497'
assessment_scope: Ethereum native token. Other deployments keep independent grades
  and evidence dates; unreviewed representations are ungraded.
live_dashboard_url: https://tidresearch.com/dashboards/?asset=susde
---

# sUSDe — Risk Report

## Summary

<p>sUSDe is a share of Ethena’s staking vault. You deposit USDe and earn a share of the income Ethena distributes. You can earn more USDe per share and still lose dollars if USDe falls in price.</p>

## 1 · Stability — 6.5

<p>A rising USDe-per-share rate can coexist with a falling dollar value. The vault inherits the dollar risk of USDe.</p>

<p>The reference is accruing USDe per share, with USDe/USD risk inherited. Rewards enter the vault in USDe; a rising accounting exchange rate is not proof of a stable dollar value or recoverable backing.</p>

## 2 · Backing — 6.0

<p>You hold a vault claim on USDe. Its dollar value depends on Ethena’s collateral, hedge counterparties and custody, even when the vault’s share calculation reconciles.</p>

<p>At <a href="https://etherscan.io/block/26672579">Ethereum block 26,672,579</a> on December 20 at 15:47:11 UTC, 649.38 million shares represented 821.17 million USDe, or about 1.26454 USDe per share.</p>

<p><a href="https://app.ethena.fi/api/collateralization/status">Ethena reported</a> $4.83707 billion of backing against $4.83271 billion of issuer-reported USDe at 14:58:34 UTC on December 20. That gives 100.09% coverage before the $62.09 million reserve fund and 101.37% including it. The fund is shared. Current assets were not independently verified. The custody evidence still relies on the older October attestation. The newer publication has not been reconciled to those holdings.</p>

## 3 · Liquidity & Exit — 6.0

<p>A vault withdrawal returns USDe. A separate issuer route or a market trade is needed to turn USDe into cash or another stablecoin.</p>

<p>The December 20 block showed zero cooldown. A future cooldown can be set as long as 90 days. When it is enabled, shares are burned into a claim against the silo and the holder must separately claim USDe after the wait. Access to issuer cash redemption has its own eligibility requirements.</p>

<p>At 13:30:32 UTC on December 20, a <a href="/dashboards/?asset=susde">market test</a> quoted 1,999,598.69 USDC for a $2 million market-sized input. The quote had no synchronized vault NAV or USDC/USD mark and was not executed.</p>

<p>Existing silo claims have a separate path. The November 27 03:27:11 UTC check at block 26,503,849 found legacy claims could still be claimed while the cooldown was zero. Silo token inventory is separate from total obligations or paid claims.</p>

## 4 · Dependencies — 5.5

<p>The value of the share depends on the underlying USDe and on the lending or trading route you use to exit.</p>

<p>The wrapper holds USDe; its backing and dependency grades are bounded by that underlying. It adds reward-distribution, share-accounting, restricted-staker and cooldown/silo operations to USDe’s custody, hedge, lending, RWA, stablecoin and legal/operating dependencies. A reserve-backed accounting claim and immediately realizable cash are different properties.</p>

<p>Family-linked counterassets such as DOLA can recycle USDe/sUSDe exposure rather than provide independent cash diversification. Pool TVL and the seller’s own token inventory do not measure the absorbing counterasset. Because the current direct-cash cache does not retain full route hops, no zero-DOLA or independently diversified routing claim is established. Historical venue weights are not renewed here.</p>

## 5 · Contract & Admin — 5.5

<p>Vault administrators can change the exit conditions and restrict selected activity. Review coverage is narrower than the complete deployed system.</p>

<p>At <strong>Ethereum block 26,503,852 / November 27 03:27:47 UTC</strong>, exact deployed runtime matched saved verified source. The shared timelock is <strong>24 hours</strong>. The <strong>5-of-10 Dev Safe</strong> has proposal, cancellation, execution and selected immediate permissions. The delay does not cover every operating path; complete role membership, Safe bypass checks and signer independence remain open. <a href="https://etherscan.io/block/26503852">Ethereum block</a>.</p>

<p><strong>Quantstamp, Pashov and Cantina Managed</strong> cover historical vault and privileged paths. The public contest source differs from deployed vault code, and exact installed remediation remains unverified. Design specifications and public tests exist; <strong>successful exact-build tests and deployment-bound proofs remain unverified</strong>. <a href="https://docs.ethena.fi/resources/audits">Ethena audit index</a>.</p>

<p><strong>Immunefi expressly lists this Ethereum address</strong>, with up to <strong>$3m for qualifying critical reports</strong>. Exclusions include certain privileged-access and liquidity issues. Address-level bounty scope and exact runtime evidence do not establish complete emergency, mint/redeem or operating-path coverage. <a href="https://immunefi.com/bug-bounty/ethena/scope/">Immunefi scope</a>.</p>

## 6 · Issuer — 6.5

<p>Redeeming through the vault entitles eligible holders to USDe under contract rules. Dollar redemption depends on Ethena’s separate issuer terms.</p>

<p>Ethereum <strong>sUSDe shares redeem into USDe under vault rules</strong>. The underlying issuer’s redemption path has its own eligibility and funding conditions. No separate wrapper payout undertaking or direct custody claim was established; receiving USDe does not itself create Mint User eligibility or guaranteed USDC proceeds. <a href="https://docs.ethena.fi/technical-design/staking-usde.md">Staking mechanics</a> · <a href="https://docs.ethena.fi/resources/usde-terms-and-conditions.md">USDe terms</a>.</p>

<p>The selected <strong>October 21 custodian statements</strong> remain historical and limited to stated accounts and positions. Current reserve title, insolvency priority, consolidated assurance and funded settlement remain unverified. <a href="https://ethena.fi/blog/custodian-attestations-of-assets-backing-usde-october-2">October disclosures</a>. The dynamic-cooldown discussion and separately pinned observations do not themselves demonstrate a completed holder cash exit. <a href="https://gov.ethenafoundation.com/t/proposal-adopt-a-dynamic-cooldown-period-for-susde-unstaking/759/5">Governance discussion</a> · <a href="https://etherscan.io/block/26503791">Separate native pin</a>.</p>

<p>The October 21 custody measurements were published November 6. The assessment and full verification date remains November 17.</p>

## Sources and review scope

<p>Ethereum sUSDe only. The full assessment dates to November 17. Issuer reporting, chain measurements, reviewed authority and market quotes have separate clocks.</p>

<p><a href="/dashboards/?asset=susde">Live dashboard</a> · <a href="https://app.ethena.fi/api/collateralization/status">Ethena issuer status</a></p>

## Revision history

<p>December 21, 2026 · Reorganized the explanation around the holder’s claim and incorporated separately dated observations.</p>

<p>2026-11-27: scoped legacy-claim clarification using the separately dated public native addendum. Grades, metadata dates and existing selected financial/control clocks unchanged.</p>

<p>2026-11-27: targeted Ethereum financial, issuer and Contract &amp; Admin alignment. Native, policy, quote, authority and documentary cuts remain separate. Grades, full/assessment dates and remote scope unchanged.</p>

<p>2026-11-23: inherited October documentary/reconciliation limits and selected wrapper accounting/cooldown observations. November17 grades and full-verification clocks unchanged. Recast six explanatory axes with detailed evidence at end; remote grades remain withheld.</p>
