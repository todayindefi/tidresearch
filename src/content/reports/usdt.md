---
asset: USDT
slug: usdt
aliases:
- USDT
- Tether
- Tether USD
chains:
- eth
- tron
- bsc
- solana
- arb
- avalanche
- optimism
- polygon
category: stablecoin
peg_mechanism: fiat-backed
assessment_type: light
date: '2026-07-08'
last_verified: '2026-08-25'
last_revised: '2026-11-25'
featured: false
production: true
issuer: Tether International, S.A. de C.V.
peg_mechanism_score: 7.5
backing_score: 6.0
liquidity_score: 9.5
underlying_score: 4.0
structural_score: 3.5
axis_frame: six
issuer_score: 5.0
overall_score: 6.0
assessment_version: usdt-targeted-1bb9e9d-2026-11-25-v1
evidence_version: usdt-1bb9e9d-bdo-2026-09-30-ethereum-2026-11-25-v1
verification_scope: bounded
token_address: '0xdac17f958d2ee523a2206206994597c13d831ec7'
assessment_scope: Q3 issuer reserve snapshot and exact native Ethereum Contract &
  Admin refresh; historical other-chain clocks retained. No USDT0 or wrapper clearance.
unassessed_chains:
- tron
- bsc
- solana
- arb
- avalanche
- optimism
- polygon
---

<div data-usdt-targeted="2026-11-25" data-assessment-version="usdt-targeted-1bb9e9d-2026-11-25-v1" data-evidence-version="usdt-1bb9e9d-bdo-2026-09-30-ethereum-2026-11-25-v1" data-source-release-sha256="19436a86cf9baf95c0f2a5e8afedec6bcc1c639bb021f51bfe4b091b6bbf7b2d">

# USDT — Risk Report

**Moderate risk · 6.0/10**

Tether dollar stablecoin · Q3 reserve disclosure and native Ethereum control scope

## Summary

USDT is Tether’s dollar-targeting token, used for exchange settlement and transfers across multiple networks. Eligible verified customers can seek issuance or redemption through Tether; other holders generally depend on secondary markets. Those market exits and the issuer’s redemption process have different conditions.

The **September 30, 2026** reserve snapshot reports **$191.451B assets**, **$183.496B total liabilities** and **$7.955B excess**, with **104.34% coverage on total liabilities**. Short-term holdings dominate the disclosed book, alongside gold, bitcoin, loans and equities. Point-in-time assurance does not establish continuously available liquidity or recovery at a later date.

On native Ethereum, the **undelayed 3-of-6** owner wallet can authorize issuance, pausing, blacklisting, destruction of blacklisted balances and redirection of selected token methods through deprecation. Three confirmations provide no enforced independent intervention window. **Overall is 6.0/10; Contract & Admin is 3.5/10.**

## 1 · Stability — 7.5

USDT targets one dollar through issuer issuance/redemption and secondary-market arbitrage. Its broad use as a trading and settlement asset creates multiple potential exit venues, while peg support still depends on market access and confidence in redeemable reserves.

Primary redemption requires an eligible verified issuer account and compliance with the applicable terms. A retail market sale does not itself demonstrate direct redemption eligibility or receipt of bank dollars. [Issuer terms](https://tether.to/en/legal/)

The retained 7.5 reflects the established mechanism and historical operating record. This targeted reserve and control review does not provide a new continuous peg study, guarantee a sale at par or establish stress resilience on every network.

## 2 · Backing — 6.0

Tether’s financial figures describe the issuer’s consolidated reserve portfolio against liabilities. The BDO report is tied to **September 30, 2026 at 23:59 UTC** and was released **October 30**. It provides point-in-time reasonable assurance under its stated criteria and notes; other dates and a going-concern assessment are outside that scope.

| September 30 measure | Reported amount |
|---|---:|
| Reserve assets | **$191,451,091,374** |
| Total liabilities | **$183,496,460,904** |
| Of which token liabilities | **$183,469,787,261** |
| Excess assets over total liabilities | **$7,954,630,470** |
| Coverage using total liabilities | **104.34%** |

The denominator is total liabilities, not token liabilities alone. These are fiscal snapshot amounts, not November 25 circulating supply or a current market capitalization. [BDO financial figures and reserves report](https://assets.ctfassets.net/vyse88cgwfbl/7nQYtcoP9GxIUFSyro2dGK/8d0521470b9e99c8c0831019cabea4ee/ISAE_3000R_-_Opinion_Tether_International_Financial_Figure_30-09-2026.pdf)

| Selected portfolio disclosure | Reported value |
|---|---:|
| Short-term bucket | **$139.578B** |
| Direct U.S. Treasury bills, within the short-term bucket | **$122.840B** |
| Overnight reverse repo, within the short-term bucket | **$9.519B** |
| Term reverse repo, within the short-term bucket | **$7.178B** |
| Gold | **$19.085B** |
| Bitcoin | **$8.367B** |
| Secured loans | **$14.175B** |
| Public equities | **$4.178B** |

The short-term parent bucket and its listed components must not be added twice. The table selects material categories rather than reconstructing the entire reserve statement. Treasury exposure supports the reserve profile; repo, custody, borrower, asset-valuation and settlement conditions remain relevant. Gold, bitcoin and equities can change value, and secured loans require credit and collateral recovery rather than immediate cash conversion.

The reported excess rose from approximately **$4.11B at Q2** to **$7.955B at Q3**. The earlier **approximately $1.89B Q2 modeled residual remains unresolved**. It is not a verified outflow, loss or distribution, and no cause is established. The issuer’s reported January–September bridge uses revised accounting and does not isolate Q2; it therefore does not close that residual. [Q3 issuer publication](https://tether.io/news/tether-generates-1-5-billion-in-q3-net-operating-profit-as-reserve-buffer-doubles-to-almost-8-billion/)

Backing 6.0 recognizes the disclosed reserve excess and Treasury-heavy core while retaining uncertainty over valuation, credit exposures and continuous recoverability. A later market estimate must retain its own clock and must not replace the signed fiscal snapshot.

## 3 · Liquidity & Exit — 9.5

A holder can seek a sale on an accessible exchange or DEX, or apply for direct redemption through Tether where eligible. These routes differ in counterparty, access, fees, available size and settlement. Converting tokens to another stablecoin is not the same as receiving bank dollars.

USDT’s widespread venue use supports the retained 9.5 liquidity assessment. It does not imply that every venue or chain can absorb any size at par. Current route-specific depth, issuer capacity at size, fees, latency and a funded holder redemption were not independently measured in this targeted pass.

USDT0, bridged wrappers and lending receipts add their own issuer, bridge or execution paths. They do not inherit the native Ethereum control observations or a guaranteed exit from this report.

## 4 · Dependencies — 4.0

USDT depends on reserve custodians, banks, Treasury and repo settlement, borrower recovery and market access. Its disclosed gold, bitcoin, loan and equity positions add price, credit and valuation dependencies beyond short-term government bills.

Each token network also adds its own consensus, token implementation, bridge or issuer-control path. Shared issuer reserves do not make those technical paths equivalent. Exchange availability and the route from USDT to fiat can fail independently of the reported quarter-end reserve excess.

The 4.0 captures that dependency chain and concentration. No complete new custodian, borrower, downstream venue or cross-chain reconciliation was supplied by this refresh; the Ethereum wallet’s signing powers belong under Contract & Admin rather than being counted again as a separate issuer dependency.

## 5 · Contract & Admin — 3.5

Native Ethereum USDT uses a legacy token and owner wallet rather than a conventional proxy-admin arrangement. At **block 26,490,414**, November 25 **06:30:11 UTC**, the controller remained an **undelayed 3-of-6** wallet with six empty-code signer addresses. Empty code does not identify six independent people, establish custody arrangements or rule out shared operators.

Three confirmations can immediately authorize issuance, pausing, blacklisting, destruction of blacklisted balances and **redirection of selected token methods through deprecation**. That deprecation route gives the owner behavior-changing power despite the absence of a standard token proxy. No enforced independent intervention window was established.

### Audits and deployed fixes

A Fairyproof report is available, but its exact-address correspondence, an audited-build hash match and a standalone audit of the owner wallet remain unverified. OpenZeppelin remediation correspondence remains **partial or unverified**: the reviewed nonzero-target guard and payload-modifier removal were absent in the installed source. The existence of an audit report is therefore distinct from adoption of its reviewed fixes. [Fairyproof report](https://www.fairyproof.com/doc/111.pdf) · [OpenZeppelin review](https://www.openzeppelin.com/news/tether-token-audit-438d561a380)

### Tests, requirements and bounty

A third party reported **34 tests** against matching source, using a **different compiler** and a **mocked replacement contract**. That is bounded external test evidence, not independently executed tests against the exact installed build or proof of real replacement behavior. [Third-party test report](https://radar.securechain.ai/project/tether-usd-usdt-ethereum-dac17f95)

ERC-20 and integration requirements are only a partial specification of this system. A complete verified specification for privileged operations and recovery, exact-build execution tests and a formal proof were not established. [ERC-20 reference](https://eips.ethereum.org/EIPS/eip-20)

Tether’s official bounty reaches tokens through its registry. Eligibility of the separate owner wallet remains unverified; no universal wallet, privileged-action or recovery coverage is inferred from the program’s existence. [Official bounty](https://tether.to/en/bug-bounty/)

The 3.5 judgment credits a measured signing threshold while recognizing its immediate reach. More confirmations alone do not create a reaction window. Operators and custody independence, complete fix adoption, wallet audit scope and installed-build assurance remain unresolved. These observations describe permissions, not a finding of compromise, unauthorized issuance or current loss.

## 6 · Issuer — 5.0

The current reserve report names **Tether International, S.A. de C.V.** The issuer’s February 20, 2026 information document identifies an **El Salvador** company; the older BVI domicile must not be substituted for that current entity identity. Entity domicile and the law governing a customer contract are separate questions. [Issuer information document](https://tether.to/public/Relevant_Information_Document_-_Tether_International%2C_S.A._de_C.V..pdf)

The token terms, updated **February 26, 2026**, restrict direct services to eligible verified customers and permit suspension in specified circumstances. They select **BVI governing law** and generally require **confidential individual arbitration under CPR rules**, with a class-action waiver. Proceedings normally use video; London is the default in-person seat if the parties do not agree otherwise. Those contractual procedures do not establish universal practical recovery or an insured claim to reserve assets. [Terms and dispute provisions](https://tether.to/en/legal/)

Historical conduct remains relevant to disclosure trust. The **February 2021 New York settlement** with Bitfinex and Tether imposed **$18.5M** in penalties; the **October 2021 CFTC order** imposed a **$41M** Tether penalty concerning historical reserve representations. These are dated enforcement outcomes, not findings on the September 2026 reserve balance. [New York announcement](https://ag.ny.gov/press-release/2021/attorney-general-james-ends-virtual-currency-trading-platform-bitfinexs-illegal) · [CFTC order announcement](https://www.cftc.gov/PressRoom/PressReleases/8450-21)

Quarterly reasonable assurance improves transparency within its scope, but is not a complete current review of beneficial ownership, reserve title, holder priority, issuer-wide financial statements or legal recovery under stress. Executive and beneficial-owner accountability were not independently refreshed here. Contract audit quality and signer thresholds do not add separate issuer credit.

## Chain and product scope

The new control observation is **native Ethereum USDT** at `0xdac17f958d2ee523a2206206994597c13d831ec7` only. The retained September report context described Avalanche control convergence and a Solana 2-of-3 mint/freeze multisig. Those historical other-chain observations retain their original scope; no new per-chain read or fresh signing-custody conclusion is supplied here. Tron is not newly assessed by this selection.

Legacy network tags are discovery context, not verification that every listed token is currently issuer-declared native USDT. Consult the [issuer’s supported protocols](https://tether.to/en/supported-protocols/) for the issuer’s own declarations. **USDT0 and wrappers are excluded** from this targeted refresh and do not inherit its grade or permission analysis.

## Source dates and score interpretation

| Evidence | Clock and scope |
|---|---|
| BDO reserve and financial snapshot | **September 30, 2026, 23:59 UTC** |
| Q3 publication | **October 30, 2026**; separate from the balance date |
| Native Ethereum controller | **November 25, 2026, 06:30:11 UTC**, block **26,490,414** |
| Prior other-chain control context | Historical September assessment; original individual scopes not renewed |
| Whole-report verification baseline | **August 25, 2026**, unchanged |
| Targeted revision | **November 25, 2026**; no new all-chain audit, liquidity study or complete issuer/legal review |

The authored scores are Stability **7.5**, Backing **6.0**, Liquidity & Exit **9.5**, Dependencies **4.0**, Contract & Admin **3.5**, Issuer **5.0** and overall **6.0**. Higher means safer. The six-axis mean is **5.9167**; the authored overall is approximately **0.08 above the mean**. The rationale balances broad venue utility and the disclosed reserve profile against issuer/dependency and immediate-control risks; it is not an automatically computed average.

These numeric judgments are carried from the approved assessment. The targeted update does not re-derive a complete issuer or cross-chain assessment. The Q2 residual remains a model uncertainty; no verified outflow or cause is asserted. Subsequent market estimates and producer refresh times must remain separate from the fiscal snapshot and native control pin.

## Revision history

- **November 25, 2026:** Adopted the Q3 BDO reserve snapshot, current issuer identity and pinned Ethereum contract/admin assurance. Removed unsupported Q2-outflow and unlimited-liquidity claims. Scores and the August 25 full-verification baseline preserved; USDT0, wrappers and unrefreshed chain scopes remain separate.

</div>
