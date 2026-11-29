---
asset: OETH
slug: oeth
chains: ["eth"]
category: wrapped-token
assessment_type: full
date: '2026-11-30'
last_verified: '2026-11-30'
score_assessed: '2026-11-30'
score_status: assessed
assessment_status: complete
assessment_version: oeth-six-axis-2026-11-30-v1
evidence_version: oeth-six-axis-2026-11-30-v1
axis_frame: six
axis_assessment_status:
  volatility_score: assessed
  backing_score: assessed
  liquidity_score: assessed
  underlying_score: assessed
  structural_score: assessed
  issuer_score: assessed
volatility_score: 6.5
backing_score: 5.5
liquidity_score: 5.5
underlying_score: 6.0
structural_score: 4.5
issuer_score: 6.0
overall_score: 5.5
issuer: Origin Protocol
token_address: '0x856c4efb76c1d1ae02e20ceb03a2a6a08b0b8dc3'
published: true
production: false
---

<div class="[overflow-wrap:anywhere]">

# OETH — Risk Report

## Summary

OETH is an ETH-denominated rebasing token. This assessment covers native Ethereum OETH at `0x856c4efb76c1d1ae02e20ceb03a2a6a08b0b8dc3`. The wOETH wrapper and Base superOETHb have separate risk scopes.

Current reported vault accounting reconciles, and the observed small withdrawal queue was funded. The accounting includes a substantial mint-enabled AMO whose external backing and self-issued liability treatment were not independently reconciled. Immediate strategist powers, four unresolved Safe modules and conditional exits limit confidence. The checked evidence does not establish an unconditional ARM exit at par.

## 1 · Stability — 6.5

The reference is one ETH. Rebasing yield changes balances; it does not create guaranteed market convertibility. The native request/claim mechanism supports redemption subject to pause state, elapsed minimum time and reserved liquidity. November 29 secondary quotes were within about 4.4 bps of one WETH per OETH at the tested sizes. Continuous stress and recovery coverage remain incomplete. [OETH mechanism](https://docs.originprotocol.com/yield-bearing-tokens/origin-ether-oeth)

## 2 · Backing — 5.5

At block **26,521,251**, November 29 13:36:23 UTC, reported supply was **34,099.641677 OETH** and vault value **34,117.199649 ETH**, a reported **100.05149%** ratio. Curve AMO accounting contributed **20,222.340365 ETH**, compounding staking **13,874.104699 ETH**, and direct WETH **22.831863 ETH**. Deducting **2.077278 ETH** pending withdrawals reconciles exactly to reported total value.

The AMO is mint-whitelisted. Its token-wallet OETH balance of zero does not establish LP look-through or self-issued liability de-duplication. Therefore the reported ratio receives accounting credit but does not establish independent external collateral coverage. Validator inventory, withdrawal credentials and slashing exposure require further qualified detail. August's completed compounding migration supersedes July's SSV strategy description. [Financial pin](https://etherscan.io/block/26521251) · [Migration](https://www.oeth.com/blog/oeth-compounding-validator-migration)

## 3 · Liquidity & Exit — 5.5

Pending withdrawals and funded-unclaimed amounts both read **2.077278 ETH**, with no unfunded queue at the pin. Claim requires the requester, sufficient reserved liquidity, an unclaimed request and the **600-second minimum delay**. Capital pause can block request and claim. A ten-minute minimum is not a promised payout time. Current fee semantics and an executed full-size exit remain unverified.

No standalone current OETH/WETH ARM binding was established. The identified Lido ARM is a separate product. November 29 indicative quotes returned **6.118556 / 61.185280 / 611.822872 WETH** for **6.120944 / 61.209445 / 612.094448 OETH**. These were approximately $10k/$100k/$1m nominal inputs under a separately timed WETH mark. Complete gas, fills and native ETH settlement remain unverified. [Vault](https://etherscan.io/address/0x39254033945AA2E4809Cc2977E7087BEE48bd7Ab) · [ARM registry](https://docs.originprotocol.com/registry/contracts/arm-registry)

## 4 · Dependencies — 6.0

OETH depends on Ethereum staking, validator operations and reporting, Curve market mechanics, vault accounting and keeper infrastructure. The AMO represents about 59% of reported strategy value, concentrating market and accounting dependence. Native staking introduces operator, slashing and delayed exit risk. The review does not establish a complete current validator census or all external pool and strategy controls. [Origin deployments](https://docs.originprotocol.com/registry/contracts/oeth-registry)

## 5 · Contract & Admin — 4.5

At November 29 block **26,521,253**, token and vault governor returned a **48-hour minimum delay**. This covers the checked governor path. The **2-of-8 strategist Safe has four enabled modules**. Module permissions, guards and terminal operators remain unresolved; the ordinary signature threshold alone does not describe all reachable authority.

Verified source gives the strategist immediate deposits and withdrawals among strategies, approved default-strategy selection, buffer/rebase settings and capital/rebase pause and unpause. These powers can affect exposure and exits before a delayed upgrade. Complete timelock role membership and effective bypass reach remain open. [Authority pin](https://etherscan.io/block/26521253) · [Safe modules](https://docs.originprotocol.com/registry/contracts/safe-modules-registry)

OpenZeppelin's withdrawal review and Nethermind's compounding review provide relevant scoped assurance. Current queue behavior corresponds to selected reviewed protections. Full installed-build and per-fix correspondence for the vault, AMO and staking implementations remains incomplete. Published tests and historical fuzzing exist, with no passing exact-build CI established. Validator-data proofs do not establish end-to-end solvency or queue settlement. Immunefi offers impact-based critical coverage for Origin-owned assets; exact listed and noncritical eligibility across the live components remains unverified. [Queue audit](https://www.openzeppelin.com/news/oeth-withdrawal-queue-audit) · [Staking audit](https://www.nethermind.io/audits/origin-protocol-compounding-staking) · [Tests](https://github.com/OriginProtocol/origin-dollar) · [Bounty](https://immunefi.com/bug-bounty/originprotocol/information/)

## 6 · Issuer — 6.0

Origin governance documentation identifies a Cayman Labs steward. Public documentation, deployment registries, technical reviews and the completed validator migration support operating continuity. OETH's holder claim follows the contracts and available assets. A corporate ETH repayment guarantee, individual reserve title and independent insolvency recovery priority were not established. Concentrated strategist control and incomplete operator/custody accountability constrain the grade. [Origin governance](https://docs.originprotocol.com/)

## Scoring Rationale

| Category | Score | Notes |
|---|---:|---|
| Peg Mechanism | 6.5 | ETH reference and funded conditional queue; incomplete stress coverage. |
| Backing | 5.5 | Reported accounting reconciles; independent AMO-net coverage unresolved. |
| Liquidity | 5.5 | Small queue funded and indicative quotes; full exit and ARM capacity unverified. |
| Dependencies | 6.0 | Ethereum staking with concentrated Curve and operator dependencies. |
| Contract & Admin | 4.5 | Delayed core governance alongside immediate strategist and unresolved module powers. |
| Issuer | 6.0 | Documented operation and governance with limited holder recourse assurance. |

## Sources and review scope

The assessment is dated **November 30, 2026**. The November 29 financial and authority observations use separate Ethereum blocks. The indicative market quotes and WETH sizing mark have separate clocks.

</div>
