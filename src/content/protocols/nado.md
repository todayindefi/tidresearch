---
protocol: Nado
slug: nado
aliases: [Nado Exchange]
chains: [ink]
assessment_type: full
framework_version: protocol-risk/2
assessment_scope: Ink spot, perpetuals and money markets. Assessment of shared exchange risks. Excludes NLP strategy underwriting.
date: '2026-11-30'
last_verified: '2026-11-30'
last_revised: '2026-12-23'
category: protocol
protocol_category: perp-dex
audience: retail
production: false
published: true
featured: false
---

# Nado — Risk Report

## Summary

**Nado’s main risks are concentrated control and the link between derivatives losses and USDT0 deposits.** An off-chain sequencer matches orders and submits batches to contracts on Ink. Spot, perpetuals and lending share settlement infrastructure. Under severe stress, a shortfall in a perpetual market can reach USDT0 depositors elsewhere on the exchange.

The December 23 review identified new implementations for transaction processing and administration. The same four-of-seven multisig retained control of both the application and its upgrade manager. The exchange has a working settlement path and a visible insurance balance. The more significant constraints are the lack of an assured upgrade window and the potential for losses to spread beyond a single market. [Nado architecture](https://docs.nado.xyz/) · [Ink deployment](https://docs.nado.xyz/more/contracts.md)

## Implementation & accounting

**The current audit gap is the distance between the reviewed code and the contracts running on Ink.** OtterSec’s December 2025 Nado Ink audit covered on-chain custody, risk and settlement at revision `b05d831`. The auditor marked one high, one medium and one low finding resolved at `45375f1`. We could not verify that the deployed builds include those fixes or that the review covered the off-chain sequencer.

| Component | November 30 implementation | December 23 implementation |
| --- | --- | --- |
| Endpoint · transaction entry | `0x219f919b…` | `0x4a8971e7…` |
| ContractOwner · administrative actions | `0x923211c6…` | `0xec41b1e8…` |
| Clearinghouse · settlement | `0x2ecc7ff8…` | `0x2ecc7ff8…` |

Seven source files from the verified implementations and their dependencies matched the [December 21 v1.8.2 release](https://github.com/nadohq/nado-contracts/commit/3351aed92). The main ContractOwner file remained identical across the sampled releases despite its new implementation address. The changes included transaction processing and shared constants. This narrows the release uncertainty while leaving the audit correspondence open. [November 30 block](https://explorer.inkonchain.com/block/62509102) · [December 23 block](https://explorer.inkonchain.com/block/64494040) · [Contract repository](https://github.com/nadohq/nado-contracts)

The [December 21 release workflow](https://github.com/nadohq/nado-contracts/actions/runs/50918266337) passed installation and lint checks. The public run provided no evidence of executed regression tests for margin accounting, withdrawals or deficit allocation.

## Governance & privileged authority

**One signing group controls application administration and upgrades.** At Ink block 64,494,040, the [same Safe](https://explorer.inkonchain.com/address/0xe95da347a513e770664c7b1229ce64d3d8ae88ca) owned both ContractOwner and ProxyManager. Four of seven signatures were required, with no enabled modules found. The three contracts above shared the same proxy administrator.

The manager requires staging and approval on the ordinary upgrade path. We found no enforced minimum delay between those steps in the December source comparison. The owner can rotate the submitter, change the withdrawal pool and queue insurance payments. On November 19, [a single Safe transaction](https://explorer.inkonchain.com/tx/0xd9222b9002478e365335aa6e3c7c601fe4a2e06b619ebb38893ea3bcd6345046) upgraded both Endpoint and Clearinghouse. We give no credit for guaranteed advance notice.

## Economic design & loss allocation

**The insurance fund is the first buffer against bad debt. Its adequacy remains unresolved.** Nado directs half of liquidation profits to the fund. Its [liquidation rules](https://docs.nado.xyz/core/liquidations.md) allocate residual perpetual losses first across positions in the affected market and then across platform USDT0 balances. This gives USDT0 depositors exposure to derivatives losses even without a perpetual position.

| Insurance observation | USDT0 | Evidence |
| --- | ---: | --- |
| November 30 | 1,390,551 | [Clearinghouse at block 62,508,809](https://explorer.inkonchain.com/block/62508809) and gateway agreed |
| December 23 | 1,409,633 | [Gateway](https://api.prod.nado.xyz/gateway/v1/query?type=insurance) retrieved at 02:19 and 02:43 UTC |

The balance rose 1.37% between observations. At 02:43 UTC the [public market snapshot](https://api.prod.nado.xyz/archive/v2/contracts?edge=false) showed $22.57 million of one-sided open interest across 84 perpetual markets. Counting both sides gives $45.14 million. At USDT0 parity the insurance balance equaled **6.25% of one-sided open interest**.

That ratio describes the scale of the fund. Actual losses depend on collateral, concentration and the prices at which liquidators can exit. The December balance lacks a matching on-chain reconciliation of accessible funds and liabilities. We give no credit for discretionary treasury support.

The embedded money market adds a second link between traders and depositors. The November 30 [interest-rate documentation](https://docs.nado.xyz/core/interest-rates.md) described utilization-based borrower interest flowing to suppliers after a 20% interest fee. The fee and utilization determine carry, while exchange-wide settlement risk remains with the deposit.

## Valuation & external dependencies

**Oracle dependence extends beyond liquidation to the price at which a delisted position can close.** The December 17 [API changelog](https://docs.nado.xyz/developer-resources/api/api-changelog.md) documents oracle-priced deleveraging on delisting. The distinction is particularly relevant to products whose underlying markets close while Nado continues trading.

Nado’s [oracle documentation](https://docs.nado.xyz/core/oracles.md) identifies Stork for most crypto markets and Pyth or venue-based alternatives for others. It describes separate approaches to pricing real-world assets outside trading hours. The liquidation guide also references Chaos Oracle. We could not reconcile those descriptions against every live market’s feed, fallback and freshness limits.

A December 23 comparison of the [gateway oracle fields](https://api.prod.nado.xyz/gateway/v1/query?type=all_products) with the archive’s index prices found 26 of 84 pairs within one basis point. The largest difference was 3.14% for GBP/USD. Its gateway price agreed closely with the archive’s contract price, while its index and mark differed. The three widest FX discrepancies involved markets showing zero reported trading volume in that snapshot. The fields lack common source timestamps, so the spread alone cannot establish stale pricing or a liquidation error.

The sequencer bundles price updates. A disruption can therefore affect price delivery and transaction processing together. USDT0 adds a shared settlement dependency across markets.

## Liquidity & execution

**A positive margin balance can overstate the amount available to withdraw.** Negative [PnL settlements](https://docs.nado.xyz/core/pnl-settlements.md) can trigger interest-bearing USDT0 borrowing when the account lacks settlement funds but retains sufficient health. A withdrawal also depends on account health, utilization and available funds in the withdrawal pool.

Nado offers [direct on-chain submission](https://docs.nado.xyz/developer-resources/api/withdrawing-on-chain.md) alongside normal sequencer processing. The documented route requires approval for a 1 USDT0 fee. The December 23 source check confirmed that other callers can execute queued requests after three days. The sequencer can execute sooner. The queue can also advance past a failed request, so queue progress alone cannot prove payment. [Endpoint processing](https://github.com/nadohq/nado-contracts/blob/3351aed92/core/contracts/Endpoint.sol#L208-L259)

The December 21 API change set a $5 minimum for every collateral deposit. Smaller direct transfers await the threshold and smaller contract deposits revert. This matters for automated margin top-ups.

On December 23, two successful sequencer batches matched account debits to USDT0 payments of [147.921629](https://explorer.inkonchain.com/tx/0xed9d3abcdae60f1b42b23b8c2ac26d121833b1124da4956b2693bfd719f8d26d) and [1,100](https://explorer.inkonchain.com/tx/0x1ef60e870df74751262bf3541c1bb7314a6e9a0bd7dbe55003fa33d06945ca61). Both used the normal route. The sample establishes ordinary settlement at those sizes only. No tested outage capacity or guaranteed fallback payment time enters our assessment.

## Operations, stewardship & recovery

**Client recovery and exchange recovery are separate operational risks.** Nado’s December 17 API notes specify disconnects for feed loss or client lag. Integrators must reconnect and restore subscriptions. Restoring a data connection alone tells a trader little about whether pending orders settled or withdrawals resumed.

The [HackenProof smart-contract bounty](https://hackenproof.com/programs/nado-smart-contracts) was active on December 23. It lists $50,000–$500,000 for critical findings. The program’s triage targets apply to security reports. They give no deadline for restoring exchange services, and coverage of specific deployments and off-chain services remains uncertain. The incident review found no corroborated exchange loss or outage since November 30 in the sources checked. Public evidence of sustained outage recovery remains limited.

Nado’s [terms](https://www.nado.xyz/legal-docs/terms-of-use) identify Spira Arc Inc. and affiliates and reserve discretion over service access. They offer no assured execution or settlement timetable.

## Sources and review scope

This review covers Nado’s Ink exchange through December 23, 2026. It separates on-chain controls, published rules and the gateway’s insurance balance. The NLP strategy, its investment performance and individual trading accounts require separate assessment.

## Revision history

- December 23, 2026 · Reviewed implementation changes, the scale of insurance relative to open interest, market price dependencies and two settled withdrawals.
- November 30, 2026 · Established the Ink contract and insurance baseline.
