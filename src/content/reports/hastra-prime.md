---
asset: "Hastra PRIME"
slug: "hastra-prime"
aliases: ["PRIME", "Hastra PRIME", "Staked wYLDS"]
chains: ["solana", "ethereum"]
category: "vault-share"
underlying_assets: ["wYLDS", "YLDS"]
assessment_type: "light"
companion_report: "wylds"
date: "2026-07-25"
last_verified: "2026-09-11"
last_revised: '2026-12-25'
featured: false
production: true
yield_bearing: true
axis_frame: six
volatility_score: 6.0
backing_score: 4.5
structural_score: 5.0
redemption_score: 6.0
underlying_score: 5.5
liquidity_score: 6.0
issuer_score: 5.5
overall_score: 4.5
live_dashboard_url: "https://tidresearch.com/dashboards/?asset=hastra-prime"
score_status: provisional
---

# Hastra PRIME — Risk Report

## Summary

**4.5/10 · Provisional.** PRIME earns a variable return in wYLDS from two Figure credit pools. Home Equity finances loans against residential property. The second pool lends against asset-backed securities (ABS). The [December 10 terms](https://hastra.io/terms) spread losses in either pool across all PRIME holders, while **each unstake must fit entirely within one pool**. That mismatch matters most when credit losses and withdrawal demand rise together.

This review covers [Ethereum PRIME](https://etherscan.io/token/0x19ebb35279A16207Ec4ba82799CC64715065F7F6) and [Solana PRIME](https://solscan.io/token/3b8X44fLF9ooXaUm3hhSgjpmVs6rZZ3pPoGnGahc3Uu7). Market depth, administrative controls and settlement can differ by chain.

## 1 · Stability — 6.0

PRIME accrues through the amount of wYLDS represented by each share. Its dollar value also depends on wYLDS and on the price available to sell PRIME. A rising conversion rate can coexist with a widening market discount.

| December 25 observation (UTC) | wYLDS per PRIME | Evidence |
|---|---:|---|
| Ethereum, 06:53:11 | 1.078398 | [Vault conversion at block 26,705,717](https://etherscan.io/block/26705717) |
| Solana, 06:34:57 | 1.078395 | Stake-price oracle timestamp, without a matched slot |

The Ethereum vault held 164.44 million wYLDS against 152.49 million PRIME. Its balance matched reported assets. The close conversion rates help check the accounting, but neither establishes a dollar bid or loan performance.

The annualized growth in wYLDS per PRIME was 6.01% over seven days and 7.30% over 30 days in the December 25 series. The issuer displayed 5.73% at 06:00 UTC on a shorter window. [Hastra’s rate guide](https://help.hastra.io/prime/how-is-the-prime-rate-determined) describes a 0.50% fee. The newer terms make the blend of two pools relevant. Utilization, financing spreads, losses and fees all affect returns. Adding a second staking yield or deducting the fee again from observed share growth would distort the comparison.

## 2 · Backing — 4.5

The key credit question is what can be recovered on the loans and pledged securities. The broader [wYLDS reserve statement](https://hastra.io/proof-of-reserves) answers a different question. It tracks the aggregate claims supporting wYLDS, including claims used by other Hastra products.

| Shared reserve component | December 25 face value | Share |
|---|---:|---:|
| Home Equity receipts | $249.28m | 60.99% |
| Automobile receipts | $65.59m | 16.05% |
| ABS receipts | $47.97m | 11.74% |
| Small-business receipts | $26.53m | 6.49% |
| Direct YLDS | $19.34m | 4.73% |

At 06:49 UTC the combined $408.72m against 385.76m wYLDS implied **105.95% face-value coverage**. A uniform 5.90% haircut on the $389.38m of receipts would exhaust the $22.96m excess, holding direct YLDS and liabilities fixed. This sensitivity says nothing about which product absorbs the loss first. The table cannot establish PRIME’s own Home Equity and ABS weights. PRIME shares already represent wYLDS claims and should not be added to wYLDS supply.

[Figure’s Home Equity facility](https://www.figuremarkets.com/service-lending/api/v1/leverage-pools/summary?location=US&include_cbl_pools=true) reported $239.62m outstanding against $251.99m pledged collateral on December 25. Debt was 95.09% of collateral, slightly above the 95% advance rate and below the 98% margin-call and 100% liquidation levels. With debt fixed, a roughly 3% fall in collateral marks would reach the margin-call level. The facility reported 90.94% utilization and 71.71% weighted combined loan-to-value on the underlying properties. Property equity and the facility’s 4.91% cushion protect different claims.

[Figure’s September 30 filing](https://www.sec.gov/Archives/edgar/data/2064124/000162828026074112/figr-20260930.htm) shows $38.45m of $638.18m in loans held for sale at least 30 days past due or in forbearance, about 6.02% versus 5.05% in June. That broader book includes other loans. PRIME-specific arrears, realized losses and net collateral recovery remain unknown.

## 3 · Liquidity & Exit — 6.0

A secondary sale is the best evidenced near-term exit on Ethereum. The December 25 [market monitor](https://tidresearch.com/dashboards/?asset=hastra-prime) reported the following indicative PRIME sales. Inputs are sized at a market reference, so the differences measure execution relative to that reference. They exclude gas and any difference between the reference and NAV.

| Input value | Gross USDC quoted |
|---:|---:|
| $100,000 | 99,971 |
| $1 million | 999,422 |
| $2 million | 1,998,212 |
| $5 million | 4,124,738 |

Output stopped increasing near $4.125m as requests grew. That ceiling reflects pool inventory, with no proof the entire input would be sold. The reference and quote timestamps were not synchronized. Solana had venues against PYUSD and USDC, but no comparable sized sale was verified there.

For primary exits, Hastra first looks for enough Home Equity liquidity within its utilization threshold, then ABS liquidity within its threshold, then remaining Home Equity liquidity above the threshold. If none can fund the entire unstake, processing pauses even when combined balances look sufficient. A successful unstake returns wYLDS. Converting that to cash requires a separate redemption.

The December 25 issuer snapshot at 06:49:38 UTC reported 2.73m wYLDS pending redemption and 2.73m YLDS pending sale. Those figures can describe different stages of the same flow. The redemption vault held 19.31m YLDS and about 33 USDC. Neither the aggregate figures nor the balance establishes uncommitted liquidity, queue priority or a time to cash.

## 4 · Dependencies — 5.5

New lending enters Home Equity first. Hastra can rebalance into ABS after the daily snapshot or on demand, subject to utilization limits. The [December 7 ABS addendum](https://www.figuremarkets.com/figure-prime-general-terms-and-conditions-abs-pool-addendum.pdf) identifies FIGRE Trust 2026-HE13 notes as collateral. YLDS lenders rely on note valuation, marketability and the trust’s payment waterfall. Both pools can be exposed to housing credit, so adding the ABS pool does not establish independent diversification.

Figure allocates an auction shortfall among filled lenders in the affected cycle. Hastra then pools the economic impact across PRIME holders under its own terms. Loan servicing, collateral replacement, Provenance records and settlement operations can impair both routes. Morpho and Kamino add separate liquidation risk for borrowers using PRIME as collateral.

## 5 · Contract & Admin — 5.0

Ethereum holders depend on three sets of permissions. The staking vault uses an administered conversion rate. The wYLDS vault restricts cash completion to authorized operators. The underlying Provenance contracts govern receipt accounting and asset transfers. A delay at one layer does not guarantee notice at the others.

At [block 26,705,786](https://etherscan.io/block/26705786), Ethereum PRIME and wYLDS were unpaused. The wYLDS vault [authorized a new redemption operator](https://etherscan.io/tx/0xcc0188a7c595c0fa9eb88c647911f07a0d7e22002954ec4d74852668015432af) on November 16, three days before [revoking the funding address’s permission](https://etherscan.io/tx/0x42569d20aef9329f225ebed110701d6542cc9158526c4b68db24c18921a1a3d5). The new operator still held the role on December 25 and [completed a wYLDS redemption](https://etherscan.io/tx/0x58be329213165e97f59f0f8c86cb9b3c3483d83ac62e0953be6f5ae6a76ddf65) at block 26,702,833. That receipt establishes execution at the shared vault. It does not identify the originating product or establish available capacity for future requests. The one-day delay observed on the Ethereum upgrade path in August cannot be extended to daily operations.

The [Sherlock review](https://hastra.io/sherlock-hastra-audit.pdf) covered staking, redemption and pricing code. It reported four medium findings, including two accepted issues involving rewards and unbonding. The verifier source matched the reviewed version in the comparison, while the deployed staking and cash vault sources differed. Neither the audit nor the December balance checks establish that a redemption will settle under stress.

On Solana, mint and freeze authorities remain present. [Informal Systems](https://hastra.io/Hastra_vault-mint_%26_vault-stake_Solana_Programs_Summary_Audit_Report.pdf) reported fixes after its vault review. The review could not be tied to an exact live program build or current upgrade quorum. Solana’s unbonding and operator processing require separate verification.

## 6 · Issuer — 5.5

[Hastra’s terms](https://hastra.io/terms) identify Signum Ltd. in the British Virgin Islands as the operator. They recognize proportional interests in pooled assets and lender rights while limiting recourse. The holder still depends on identifiable lenders or agents to enforce downstream claims. Security priority, segregation in insolvency and the proceeds available after enforcement are unresolved.

[Figure Certificate Company](https://cdn.figure.com/docs/markets/fcc-prospectus.pdf) issues the underlying YLDS certificates. Its reporting helps assess that layer. Holding PRIME alone does not establish that the transfer agent recognizes the holder as a direct certificate owner. Figure does not guarantee the ABS loans. US eligibility restrictions also limit direct access.

## Scoring rationale

The 4.5 overall assessment gives the greatest weight to credit recovery, reliance on facility marks and settlement discretion. Ethereum quotes support meaningful secondary liquidity. That evidence does not offset pooled losses, uncertain collateral priority or the need for one pool to absorb an entire unstake. The most useful evidence for reassessment would be actual pool weights, realized losses, single-pool withdrawal headroom and completed payouts on each chain.

## Revision history

- December 25, 2026 · Incorporated the December 10 pooled credit terms and the December 7 ABS addendum. Liquidity & Exit moved from 7.0 to 6.0 to reflect the single-pool condition and operator-dependent cash settlement. Issuer moved from 6.5 to 5.5 to reflect the limits of downstream enforcement for PRIME holders. Overall remains 4.5.
- October 15, 2026 · Reduced backing and overall from 5.0 to 4.5 as the Home Equity facility cushion narrowed.
