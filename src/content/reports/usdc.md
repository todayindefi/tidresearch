---
asset: USDC
slug: usdc
aliases:
- USDC
- USD Coin
- USDC.e
chains:
- eth
- arb
- base
- solana
- polygon
- avalanche
- optimism
- monad
- arc
category: stablecoin
peg_mechanism: fiat-backed
assessment_type: light
date: '2026-07-08'
last_verified: '2026-08-24'
featured: false
last_revised: '2026-11-25'
production: true
issuer: Circle
peg_mechanism_score: 9.0
backing_score: 9.0
liquidity_score: 9.5
underlying_score: 7.0
structural_score: 3.0
axis_frame: six
issuer_score: 8.0
overall_score: 7.5
score_assessed: '2026-11-25'
score_status: provisional
assessment_version: usdc-monad-assurance-2026-11-25-v1
evidence_version: sha256:d525e31858590790552e8dbd6241021720d203114974202674b1c821ea308d50
assessment_scope: Default reference 7.5 retained. Native Monad 7.0 provisional; Arc
  6.0 retains its separate November 18 basis. The Monad check does not renew broader
  deployment assurance.
chain_overrides:
  monad:
    liquidity_score: 7.0
    structural_score: 3.0
    overall_score: 7.0
  arc:
    peg_mechanism_score: null
    backing_score: null
    liquidity_score: null
    underlying_score: null
    structural_score: null
    issuer_score: null
    overall_score: 6.0
---

<div class="[overflow-wrap:anywhere] [&_table]:block [&_table]:overflow-x-auto [&_th]:min-w-[8rem] [&_td]:min-w-[8rem]" data-usdc-targeted="2026-11-25" data-assessment-version="usdc-monad-assurance-2026-11-25-v1" data-evidence-version="sha256:d525e31858590790552e8dbd6241021720d203114974202674b1c821ea308d50" data-source-excerpt-sha256="d525e31858590790552e8dbd6241021720d203114974202674b1c821ea308d50">

# USDC — Risk Report

**Low risk · 7.5/10 · Provisional**

Circle dollar stablecoin · default reference, native Monad and Arc scopes kept separate

## Summary

USDC is Circle’s dollar stablecoin. Its reserve model uses cash and short-duration Treasury-related assets, while issuance and redemption depend on the relevant Circle entity, account access and terms. Holding plain USDC does not itself earn yield; lending or wrapped products add separate risks.

Holders can sell through secondary markets or use an eligible direct redemption route. Those routes are not interchangeable: a market quote is not a funded sale, and a token balance does not guarantee unrestricted access to a primary account. Contract administration, banking access and issuer restrictions remain material dependencies.

The retained **default overall is 7.5**. **Native Monad USDC is 7.0 provisional**, and **Arc retains 6.0 on its separate assessment basis**. These grades do not transfer automatically to a third-party bridged token merely because it uses the USDC or USDC.e symbol.

## 1 · Stability — 9.0

USDC targets one dollar through reserve-backed issuance, eligible primary redemption and market arbitrage. Reserve quality, access to reserves and an executable market price are distinct parts of that mechanism.

The March 2023 Silicon Valley Bank disruption is a historical example: USDC traded below its dollar reference while access to a portion of bank reserves was uncertain. Recovery following the federal deposit backstop does not remove future banking-access or liquidity risk. This is historical incident context, not evidence of a current depeg or a fresh continuous peg study.

## 2 · Backing — 9.0

Circle’s public reserve model describes bank deposits, short-dated U.S. Treasuries and overnight reverse Treasury repo, including assets held through the Circle Reserve Fund. Those categories are separate from the token’s market liquidity and the availability of a particular holder’s redemption route.

Circle’s [weekly disclosure](https://www.circle.com/transparency) is dated **November 23, 2026**. Its date and reserve categories were checked; November reserve and circulation amounts remain unverified here.

The [Deloitte examination](https://6778953.fs1.hubspotusercontent-na1.net/hubfs/6778953/USDCAttestationReports/2026/2026%20USDC_Examination%20Report%20September%2026.pdf), signed **October 26**, covers **September 4 and September 30, 2026, at 23:59 UTC**. It supports management’s reserve assertion at those dates under the report’s criteria. On September 30, reserve assets were **$73,956,687,701** against **73,878,861,314 USDC in circulation** under those criteria, a **$77,826,387 excess**. That circulation measure excludes tokens allowed but not issued, access-denied tokens and pending Circle Gateway burns; it is not gross on-chain supply.

This is dated examination evidence, not continuous assurance or a November balance check. Any later examination remains unverified in this review.

The retained Backing grade is not a fresh reserve audit. Bank, custody, valuation and settlement access can affect recoverability even when reported reserve assets have short duration.

## 3 · Liquidity & Exit — 9.5

USDC is integrated across exchanges and DeFi venues, but a holder exits through a specific chain, venue, size and destination asset. Eligible Circle Mint redemption is a separate primary route with account and compliance conditions. Access also depends on the applicable jurisdiction and terms.

No standalone native-USDC sized sell ladder was selected for this refresh. Current chain-specific executable capacity and total settlement cost remain unverified; the default **9.5** is a retained broader-reference grade, not a promise of near-zero slippage at arbitrary size. **Monad Liquidity is 7.0**, kept separate from that default.

The **October 15** USDC terms apply outside the EEA; the **October 30 EEA white paper** describes a separate regime. The latter records Circle Mint issuance on **Noble disabled October 13** and an **expected January 12, 2027 contract pause**. That pause is a published plan, not an observed completed event. This documentary notice neither creates a Noble grade nor extends the Monad assessment to it.

## 4 · Dependencies — 7.0

USDC depends on Circle, its reserve banks and custodians, payment rails, the relevant chain and operational access to redemption. A reserve disclosure or examination provides different evidence from a bank transfer, a working mint account or a live market bid.

Cross-chain transfer adds route-specific contracts, permissions and delivery conditions. Native issuance is distinct from a third-party escrow-backed representation. The Monad token identity below does not establish full current CCTP authority, bridge execution or recovery assurance. Non-EVM deployments also require their own control model rather than inheriting an EVM proxy analysis.

## 5 · Contract & Admin — 3.0

USDC’s EVM design separates upgrade administration, operational ownership, mint configuration, pausing and blocklisting. A proxy upgrade can change token logic; an operational owner or a freeze role is not automatically the same authority as the upgrade administrator.

The **September 11** EVM authority observations remain historical. They do not establish current controls on every listed chain, and they do not apply the EVM proxy model to Solana or other non-EVM deployments.

### Native Monad reference

The scoped token is **native Circle USDC on Monad (143)** at [`0x754704bc059f8c67012fed69bc8a327a5aafb603`](https://monadscan.com/address/0x754704bc059f8c67012fed69bc8a327a5aafb603#code). The selected native observation is **block 125,054,481, November 24 at 16:44:38 UTC**—November 25 in Taipei.

| Role at the selected block | Observation |
|---|---|
| Upgrade admin | `0xc66bf3ef02d30e942bbab7f871d07b14d0ccc619` · empty code |
| Operational owner | `0xf62c8e636d61840ec9f8c3ab518aa65306af26e0` · separate from upgrade admin |
| Pauser and blacklister | Separate code-empty addresses |
| MasterMinter | Contract; full minter/controller restrictions unverified |

Code-empty addresses do not reveal Circle’s off-chain custody or institutional signing threshold. Effective signing quorum, custody arrangements, upgrade-delay assurance and the complete minter/controller graph remain unverified.

The accepted assessment records matches between the native proxy/implementation runtimes and Sourcify records. **FiatTokenV2_2 had an exact compilation match; the proxy compilation match required a metadata transformation.** Public Sourcify records distinguish the implementation’s exact match from the qualified proxy match. This establishes code provenance within the stated check, not full audit or fix coverage.

[Aave Labs’ June 30 deployment assessment](https://governance.aave.com/t/usd-coin-usdc-on-aave-monad-assessments/25252/2) reports comparison to a Halborn-audited V2.2 implementation. That supports partial assurance: the audit report is non-public, and audited revisions, exclusions, linked-library coverage and deployed fixes remain unverified. Circle publishes token and migration-test code; execution against the installed build and complete invariant coverage have not been established.

Circle documents pre-release audits, a disclosure channel and a **private HackerOne bounty program**. Exact eligible deployments—including Monad—impacts and payout terms remain unverified. A program reference is not proof of coverage for a particular deployment or finding.

## 6 · Issuer — 8.0

Circle provides the issuer and primary-account services behind USDC. The relevant entity and rights depend on jurisdiction and applicable terms, including the separate EEA framework. Published reporting does not remove account eligibility, compliance restrictions or issuer operational risk.

Blocklisting and related administrative powers can constrain a holder’s access and transferability. The exact legal and operational route to dollars should be evaluated separately from token ownership and market pricing. This refresh makes no blanket legal-compliance designation or unconditional holder-redemption guarantee.

## Deployment grades and score basis

| Scope | Overall | Liquidity | Contract & Admin | Basis |
|---|---:|---:|---:|---|
| Default reference | **7.5 · provisional** | 9.5 | 3.0 | Retained broader assessment; not fresh per-chain execution assurance |
| Native Monad (143) | **7.0 · provisional** | **7.0** | **3.0** | Exact native token and November 24 observation above |
| Arc | **6.0 · retained separately** | Not restated | Not restated | Separate November 18 assessment; its audit and authority scope is not renewed here |

The default axes remain **Stability 9.0, Backing 9.0, Liquidity 9.5, Dependencies 7.0, Contract & Admin 3.0, Issuer 8.0**. Monad uses the same retained Stability, Backing, Dependencies and Issuer marks, with **Liquidity 7.0 / Contract & Admin 3.0**, giving an effective six-axis mean of **7.1667** and authored overall **7.0**. No above-mean exception is asserted. Arc’s individual axes are not supplied by this release and are not silently inherited from the default.

## Review dates and evidence limits

The public report’s frontmatter baseline remains **August 24, 2026**. Its historical scope limits that date to admin material; it is not a new verification of reserves, supply, liquidity or all chains. **November 25 is the documentary and scoped Monad assessment date in Taipei.** The source excerpt’s September 11 baseline reference does not replace the public report’s existing date.

| Evidence | Original clock or scope |
|---|---|
| Circle weekly reserve disclosure | November 23, 2026; date/categories checked, amounts unverified |
| Deloitte signed reserve examination | September 4 / September 30, 2026 at 23:59 UTC; signed October 26 |
| Non-EEA terms / EEA white paper | October 15 / October 30, 2026 |
| Monad initial header retrieval in accepted assessment | November 24, 16:44:15.630846 UTC |
| Monad selected block timestamp | November 24, 16:44:38 UTC · 125,054,481; block hash rechecked |
| Historical EVM observations | September 11, 2026; separate from current Monad sample |
| Arc retained assessment | November 18; separate audit/authority scope |

No fresh native-USDC sell depth, exact deployed audit/fix closure, installed-build test result or effective signing quorum is established. Missing measurements remain unknown rather than zero, a current clean result or a borrowed conclusion from another chain.

Assessment version: `usdc-monad-assurance-2026-11-25-v1`. Released evidence version: `sha256:d525e31858590790552e8dbd6241021720d203114974202674b1c821ea308d50`.

## Sources

- [Circle reserve transparency](https://www.circle.com/transparency)
- [Deloitte September 2026 examination — Circle-linked official copy](https://6778953.fs1.hubspotusercontent-na1.net/hubfs/6778953/USDCAttestationReports/2026/2026%20USDC_Examination%20Report%20September%2026.pdf)
- [USDC terms](https://www.circle.com/legal/usdc-terms)
- [EEA USDC white paper](https://www.circle.com/legal/mica-usdc-whitepaper)
- [Circle native USDC contract list](https://developers.circle.com/stablecoins/usdc-contract-addresses)
- [Aave Labs Monad deployment assessment](https://governance.aave.com/t/usd-coin-usdc-on-aave-monad-assessments/25252/2)
- [Circle EVM security policy](https://github.com/circlefin/stablecoin-evm/security)
- [Public EVM source and test repository](https://github.com/circlefin/stablecoin-evm)
- [Monad proxy Sourcify record](https://sourcify.dev/server/v2/contract/143/0x754704bc059f8c67012fed69bc8a327a5aafb603)
- [Monad implementation Sourcify record](https://sourcify.dev/server/v2/contract/143/0xbd520ea8cbb4f81b62aff3c3ffe7affd69800b6d)

## Revision history

- **November 25, 2026:** Reserve-source revision: November 23 weekly disclosure date and September signed examination added. Scores, chain scope and August 24 baseline unchanged.

- **November 25, 2026:** Documentary refresh and scoped native Monad overall 8.0 → 7.0. Monad Contract & Admin 3.0 and Liquidity 7.0, default 7.5 and separate Arc 6.0 retained. Public August 24 baseline preserved.
- **September 11, 2026:** Historical EVM authority and default score review; those observations retain their dates.
- **August 24, 2026:** Public baseline admin recheck; broader source observations were not renewed.

</div>
