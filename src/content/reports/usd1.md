---
asset: USD1
slug: usd1
chains: ["eth"]
category: stablecoin
assessment_type: full
date: '2026-11-29'
last_verified: '2026-11-29'
last_revised: '2026-12-17'
score_assessed: '2026-11-29'
score_status: assessed
assessment_status: complete
assessment_version: usd1-ethereum-2026-12-17-v1
evidence_version: usd1-ethereum-2026-12-17-v1
axis_frame: six
axis_assessment_status:
  volatility_score: assessed
  backing_score: assessed
  liquidity_score: assessed
  underlying_score: assessed
  structural_score: assessed
  issuer_score: assessed
peg_mechanism_score: 5.0
backing_score: 6.5
liquidity_score: 5.0
underlying_score: 6.0
structural_score: 3.5
issuer_score: 5.0
overall_score: 5.0
issuer: BitGo Bank & Trust, N.A.
token_address: '0x8d0d000ee44948fc98c9b98a4fa4921476f08b0d'
published: true
production: true
---

<div class="[overflow-wrap:anywhere]" data-usd1-scope="ethereum">

# USD1 — Risk Report

**5.0/10, higher means safer.** USD1 is a dollar-referenced token issued and redeemed by BitGo for eligible clients. World Liberty Financial provides the brand and related services. The assessed token is Ethereum `0x8d0d000ee44948fc98c9b98a4fa4921476f08b0d`. Other deployments require separate control and bridge review.

## Summary

USD1 traded close to par on Binance during the seven days through December 17. The November 28 dislocation remains relevant because primary redemption requires eligible access and large market exits depend on the route. The latest listed reserve examination covers October 31. Its adjusted excess was just 0.012% of the broader token count. Current reserve coverage and cash settlement remain unverified. Immediate upgrade authority also limits the score.

## 1 · Stability / Peg — 5.0

Across 168 completed hourly bars per pair from December 10 at 03:00 through December 17 at 02:59 UTC, [Binance USD1/USDT](https://data-api.binance.vision/api/v3/klines?symbol=USD1USDT&interval=1h&startTime=1796871600000&limit=168) ranged from 0.99885 to 1.00019 and closed at 1.00016. [USD1/USDC](https://data-api.binance.vision/api/v3/klines?symbol=USD1USDC&interval=1h&startTime=1796871600000&limit=168) ranged from 0.99830 to 0.99940 and closed at 0.99900. Both comparisons depend on the value of the quote token.

On November 28 Binance USD1/USDT recorded a one-minute low of 0.9400 at 07:03 UTC, with 3.915m USD1 traded and 5,404 trades in that minute. USD1/USDC reached 0.9389 at 07:04, with 505,014 USD1 and 430 trades. The pairs had 63 and 69 one-minute closes below 0.99 respectively; both recorded five consecutive closes at or above 0.99 from 07:49. Bybit and OKX also recorded lows near 0.94. This establishes a material cross-venue secondary dislocation. The observations do not establish reserve loss or actual primary arbitrage settlement. Later near-par prices demonstrate market recovery at the sampled cuts. Conditional primary access and stress price instability constrain the grade. [USD1 mechanism](https://docs.worldlibertyfinancial.com/usd1-token/what-is-usd1)

## 2 · Backing and claims — 6.5

KPMG's October examination, signed November 24, reports October 31 redemption assets of **$3,875,116,068**, comprising $2,793,848,658 government money-market funds and $1,081,267,410 deposits. Immediately redeemable tokens were **3,846,837,649**. Including **27,824,040 temporarily access-restricted Ethereum tokens** leaves an adjusted excess of **$454,379**, about 0.012% of that broader token amount. The larger $28.278m difference excludes those restricted tokens.

As of December 17, October was the latest examination listed on [BitGo’s reserve page](https://www.bitgo.com/usd1/attestations/). [Ethereum supply](https://etherscan.io/block/26647242) fell from 732.24 million on November 28 to 573.24 million USD1 on December 17 at 03:02 UTC, a 21.7% decline. Transfers between chains and net redemptions can both change local supply. This observation cannot establish global outflows or current coverage. Current reserve assets, encumbrances and bridge-adjusted liabilities remain unverified. [October examination](https://landing.bitgo.com/rs/552-OGK-141/images/USD1_Reserve_Attestation_Report_October_2026.pdf)

## 3 · Liquidity & Exit — 5.0

BitGo’s [redemption terms](https://www.bitgo.com/legal/bitgo-coin-minting-services-terms/) say BitGo typically aims to initiate transfers within two business days of a compliant request. Direct access requires an eligible account. Compliance checks, applicable fees, bank processing and restrictions can affect payment. No funded redemption for a specific holder or guaranteed payout deadline was verified.

At Ethereum block 26,647,242 on December 17, the [Curve USD1 pool](https://etherscan.io/address/0xc09e82f81cb811db0922dd48206fc2e212322caf#readContract) quoted 99,851 USDC directly for 100,000 USD1. At one million USD1 the direct quote fell to 593,792 USDC. Routing through USDT and then [Curve 3pool](https://etherscan.io/address/0xbebc44782c7db0a1a60cb6fe97d0b483032ff1c7#readContract) improved the modeled proceeds substantially.

| USD1 sold | USDC via USDT | Discount to par |
|---:|---:|---:|
| 100,000 | 99,861 | 0.14% |
| 1,000,000 | 998,406 | 0.16% |
| 2,000,000 | 1,996,116 | 0.19% |
| 5,000,000 | 4,058,510 | 18.83% |

Each row is an independent pair of same-block previews before gas, assuming USDC at par. Both paths draw from the same first pool. Their capacities cannot be added. The sharp deterioration above two million on this route warrants fresh size-specific quotes. Neither execution nor market-wide capacity was established.

## 4 · Dependencies — 6.0

Reserve recovery depends on BitGo, reserve banks, government money-market fund assets and their access/settlement infrastructure. Market exits depend on venues and counterpart stablecoins. Bridges, remote tokens and issuer supply reconciliation introduce additional per-deployment requirements. Holding Ethereum USD1 does not itself expose the holder to every Dolomite loan. A lending-market position adds its own utilization, collateral and liquidation risk. Concentrated issuer and reserve infrastructure, alongside incomplete current global reconciliation, constrain this axis. [Reserve examination](https://landing.bitgo.com/rs/552-OGK-141/images/USD1_Reserve_Attestation_Report_October_2026.pdf)

## 5 · Contract & Admin — 3.5

At [block 26,647,242](https://etherscan.io/block/26647242) the token remained unpaused. Its implementation, proxy administrator, upgrade owner and token governor addresses matched the November review. The upgrade wallet still required three signatures. The owner count, role membership and audit mapping below retain their earlier review dates.

At November 28 Ethereum block **26,515,016**, the transparent proxy used StablecoinV2. A **3-of-5 Safe** owns ProxyAdmin, whose upgrade path has no contract-enforced scheduling delay. The separate TokenGovernor default admin is a **3-of-6 Safe-style controller**. Its three-day succession delay governs replacement of that admin. Ordinary role operations and the default-admin general token call path have no governor scheduling delay. Mint, burn, bridge issuance, pause and freeze roles were enumerated. The token was unpaused. Default-admin paths can reallocate frozen balances under source restrictions. Signer independence, full Safe configuration and downstream minter controls remain unverified. [Authority pin](https://etherscan.io/block/26515016)

Installed runtimes matched saved verified source records. A public signed audit with revision, findings and fix correspondence for the active V2/governor pair was not verified. The issuer repository contains Foundry tests and CI infrastructure, but passing deployed-build tests and deployment-bound formal proofs remain unverified. No active public bounty expressly covering this exact token, implementation and governor was established. The limited assurance and immediate upgrade/asset-control powers constrain the grade. [Issuer repository](https://github.com/worldliberty/usd1-smart-contracts) · [Verified governor](https://sourcify.dev/server/v2/contract/1/0xee9b1a09aedaced9dcda74964ea447feb93861c2?fields=sources)

## 6 · Issuer — 5.0

[BitGo’s December 14 product listing](https://www.bitgo.com/legal/bitgo-additional-terms) identifies BitGo Bank & Trust, N.A. as issuer. [WLFI’s October terms](https://docs.worldlibertyfinancial.com/legal/terms-of-service) still name earlier BitGo service entities. The newer product listing is the basis for issuer identification. WLFI provides branding and related services. The [OCC decision on World Liberty Trust Company](https://occ.gov/topics/charters-and-licensing/interpretations-and-decisions/2026/cd1385.pdf) granted preliminary conditional approval. No completed issuance transfer was verified. Eligible clients have a defined redemption path. Direct title to individual reserve assets and guaranteed recovery for other holders remain unverified.

## Scoring Rationale

| Category | Score | Notes |
|---|---:|---|
| Peg Mechanism | 5.0 | Material November stress dislocation and conditional primary arbitrage. |
| Backing | 6.5 | Signed dated reserve examination; thin adjusted excess and current coverage unknown. |
| Liquidity | 5.0 | Later indicative routes available; stress depth and funded settlement unresolved. |
| Dependencies | 6.0 | Traditional liquid reserve assets with concentrated custody and settlement dependencies. |
| Contract & Admin | 3.5 | Immediate upgrade and asset controls; incomplete deployed assurance. |
| Issuer | 5.0 | Defined regulated issuer and terms with material access and control limits. |

## Sources and review scope

December 17 targeted review of market history, Ethereum supply, selected controls, issuer terms and exit previews. Full review November 29. Reserve examination dated October 31. No current global reserve reconciliation or completed redemption was verified.

</div>
