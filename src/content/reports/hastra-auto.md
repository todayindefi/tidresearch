---
asset: Hastra AUTO
slug: hastra-auto
aliases: [Hastra AUTO, AUTO Hastra]
chains: [eth]
category: vault-share
assessment_type: light
axis_frame: six
date: '2026-11-11'
last_revised: '2026-12-25'
verification_scope: bounded
score_assessed: '2026-12-25'
score_status: provisional
production: false
yield_bearing: true
token_address: '0x997e2efbce91d170b00ea402e35a66c887ee1da9'
underlying_assets: [wYLDS]
volatility_score: 5.5
backing_score: 3.5
liquidity_score: 2.5
underlying_score: 3.5
structural_score: 3.0
issuer_score: 4.5
overall_score: 3.5
---

# Hastra AUTO — Risk Report

## Summary

**3.5/10 · Provisional.** AUTO earns interest from consumer auto lending and YLDS on unused liquidity, less a 50 bp Hastra fee. The Ethereum vault’s wYLDS balance reconciles exactly to its books. The risk sits further down the chain. Loan performance, the amount of first-loss capital available today and the time required to turn wYLDS into USDC remain unresolved.

This assessment covers [Ethereum AUTO](https://etherscan.io/token/0x997e2efbce91d170b00ea402e35a66c887ee1da9) only. Figure AUTOYLDS is a separate instrument.

## 1 · Stability — 5.5

AUTO floats against wYLDS. Its conversion rate reflects an administered valuation, so a smooth series can coexist with deteriorating loan performance. At [Ethereum block 26,705,717](https://etherscan.io/block/26705717) on December 25, 2026 at 06:53:11 UTC, one AUTO converted to 1.047499 wYLDS at six-decimal precision, up from approximately 1.032803 on November 11. No independent dollar bid was available for comparison. Changes in this rate capture neither a wYLDS market discount nor the costs of selling a large position.

## 2 · Backing — 3.5

The vault held 13,406,387.355363 wYLDS against 12,798,616.862211 AUTO at the December observation. The balance matched total assets. The excess of asset units over share units reflects the exchange rate. Counting it as a separate credit cushion would overstate protection.

[Hastra’s credit terms](https://help.hastra.io/auto/what-is-auto) describe a reserve target of 2.5% of principal, a $25 million Figure first-loss commitment to the trust and originator buyback obligations. The borrowing base values a dollar of eligible principal at 87 cents, falling to 43.5 cents at 61–90 days delinquent and zero from day 91. Those marks constrain financing. Actual recoveries depend on loan collections, collateral sales and performance of the buyback obligations.

No current trust-level reconciliation establishes outstanding principal, arrears, funded reserves or remaining junior capital. Dividing the entire commitment by Ethereum AUTO supply would assign the vault protection it has not demonstrated.

## 3 · Liquidity & Exit — 2.5

Unstaking AUTO returns wYLDS. Cash settlement requires a separate request and an authorized operator to complete payment. Ordinary direct withdrawals are disabled on the underlying Ethereum vault. Eligibility, freeze checks, available funds and transfer allowances all affect settlement. The contract provides no verified maximum completion time.

The December review found no matched AUTO-to-USDC payout or executable size ladder for this Ethereum token. PRIME market depth and Solana AUTO pairs provide little evidence for this route. A verified payment history with request sizes and elapsed times would materially improve the assessment.

## 4 · Dependencies — 3.5

Agora originates and services the loans. Figure provides the participation infrastructure, and Hastra distributes the exposure through wYLDS. Servicing data, valuation updates and payment processing can diverge even when vault accounting balances.

For collateral users, the November 11 Morpho review found that the 86% LLTV market applied a fixed 7% haircut to the 77% market’s base feed. Both relied on AUTO/wYLDS against USDC/USD without an independent wYLDS/USD leg. That design can leave a wrapper discount outside the collateral mark. The outer adjustment added no freshness check. These are dated market observations, with current settings unverified.

## 5 · Contract & Admin — 3.0

At [block 26,705,786](https://etherscan.io/block/26705786) on December 25, AUTO and wYLDS were unpaused. AUTO retained its [November implementation](https://etherscan.io/address/0x2a3bc05af61b08d277f435ec7879f11926d88301#code). The wYLDS vault [authorized a new redemption operator](https://etherscan.io/tx/0xcc0188a7c595c0fa9eb88c647911f07a0d7e22002954ec4d74852668015432af) on November 16, three days before [revoking the funding address’s permission](https://etherscan.io/tx/0x42569d20aef9329f225ebed110701d6542cc9158526c4b68db24c18921a1a3d5). The new operator still held the role on December 25 and [completed a wYLDS redemption](https://etherscan.io/tx/0x58be329213165e97f59f0f8c86cb9b3c3483d83ac62e0953be6f5ae6a76ddf65) at block 26,702,833. That receipt establishes execution at the shared vault. It does not identify the originating product or establish available capacity for future requests.

[Sherlock’s review](https://hastra.io/sherlock-hastra-audit.pdf) covered the shared vault and oracle architecture. The verifier source matched the reviewed revision. The deployed staking and underlying vault sources differed, and the reviewed revision omitted AutoStakingVault. No release-matched test established end-to-end settlement during a funding shortfall. Upgrade authority, operational permissions and emergency recovery remain only partially mapped.

## 6 · Issuer — 4.5

[Hastra’s December 10 terms, section 2C](https://hastra.io/terms), and its product guide now identify the Ethereum offering. Signum Ltd. operates Hastra from the British Virgin Islands. The structure gives exposure to pooled loan participations. Direct vehicle title, priority against the trust and an unrestricted parent guarantee have not been established for tokenholders. The value of contractual remedies depends on who can enforce them and the resources of the obligated parties.

## Revision history

- December 25, 2026 · Confirmed Ethereum product documentation, reviewed reserve terms and reconciled vault custody. Revised the cash operator assessment. All scores retained.
- November 11, 2026 · Initial Ethereum assessment and Morpho oracle review.
