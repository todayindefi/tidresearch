---
vault: Nado Liquidity Provider
symbol: NLP
slug: nado-nlp
protocol: Nado
category: perp-lp
product_type: perp-lp
identity_kind: exchange-ledger
pool_id: ink:nlp
canonical_asset_id: ink:nlp
chain: ink
chain_id: 57073
vault_address: null
strategy_address: null
denomination: USDT0
assessment_status: reviewed
score_status: assessed
risk_summary: Concentrated USDT0 trading and liquidation exposure, a four-day lock and health-gated exits under shared exchange controls.
date: '2026-11-14'
last_verified: '2026-12-23'
last_revised: '2026-12-23'
verification_scope: Ink product 11, pooled strategy design, deployed controls and sampled native NAV. No certification of exposure ceilings, live eligibility or funded wallet capacity.
profile_project: nado
profile_component: nlp-nado
product_id: 11
quote_product_id: 0
snapshot_block: null
snapshot_at: '2026-12-23T02:46:01.911342+00:00'
total_assets: 7564502.364213834
idle_assets: null
largest_allocation_pct: 75.00030169595703
gross_open_perp_notional: 25789.084467649985
overall_score: 4.0
assessment_version: nado-nlp-vault-2026-12-23-v4
evidence_version: sha256:d662ba2a53cbadc33818cc7dc22ef326c8132664caa37c3ebdf2e712f789d11c
risk_areas:
  strategy_loss_allocation: 4.5
  controls_operation: 4.0
  withdrawal_settlement: 4.0
  external_dependencies: 5.5
published: true
production: false
---

# Nado NLP — Risk Report

## Summary

**4.0/10 assessed.** Nado’s liquidity pool earns trading spreads, funding and liquidation returns on Ink. Its main vulnerability is the timing of exits. The strategy can take on inventory as other traders are liquidated, precisely when the pool may need to reduce leverage before processing withdrawals.

NLP is a USDT0-denominated position on Nado’s ledger, product 11. The three strategy accounts share gains and losses. Pool 1 represents roughly three quarters of equity and carried all the open perpetual positions at the December 23 observation. [Strategy mandate](https://docs.nado.xyz/core/nlp.md)

## NAV & stability

**Recent returns were steady, but the longer record includes a much deeper drawdown.** Over the 30 days ending December 23 at 02:46 UTC, component NAV rose 1.96% in USDT0. The largest observed peak-to-trough decline was 0.047% across 716 readings. The longest gap was nearly 11 hours. These observations can miss intraday losses.

A separate series of 352 published daily closes from November 17, 2025 through November 3, 2026 showed a 4.22% drawdown near inception. Differences in sampling and valuation make a direct comparison imprecise. Neither series includes an individual investor’s burn and transfer costs.

At 02:46 UTC on December 23, 7,564,502 USDT0 of net equity divided by 6,673,569 shares gave **1.133502 USDT0 per NLP**. This is the pool’s accounting value before exit costs. USDT0’s market price also affects the dollar return. [Pool data](https://api.prod.nado.xyz/gateway/v1/query?type=nlp_pool_info)

## Backing & strategy

The pool makes markets and can take priority in selected perpetual liquidations. The discount on acquired inventory can contribute to returns, but adverse price moves and funding costs can erase that margin. The exchange’s liquidation rules describe throttles that can pass further liquidations to external participants. They do not specify a maximum portfolio loss. [Liquidation rules](https://docs.nado.xyz/core/liquidations.md)

| Strategy account | Equity share, December 23 at 02:46 UTC | Open perpetual notional |
| --- | ---: | ---: |
| Pool 0 | 20.00% | 0 USDT0 |
| Pool 1 | 75.00% | 25,789 USDT0 |
| Pool 2 | 5.00% | 0 USDT0 |

Across 124 samples from December 18–23, gross open perpetual notional ranged from 0.15% to 0.80% of equity. The latest reading was **0.34%**, down from 0.58% an hour earlier. The number of positions stayed at 15.

| Open perpetual exposure, December 23 UTC | 01:46 | 02:46 |
| --- | ---: | ---: |
| Gross notional, USDT0 | 43,815 | 25,789 |
| Net long notional, USDT0 | 35,435 | 9,923 |

At 02:46 the pool held 17,856 USDT0 of longs against 7,933 USDT0 of shorts. The smaller net position reflects partial offset across markets. Different assets can move independently, so the net figure understates the inventory exposed to individual market moves. These readings exclude spot borrowing, unfilled orders and positions opened and closed between samples.

Resting orders can change exposure quickly. A November 14 sample showed 33,911 USDT0 of open positions alongside 321 unfilled orders totaling 12.95 million USDT0 at their limit prices. Orders on opposite sides need not fill together. That historical figure measures quoted inventory, not actual leverage.

Pool 0 is exempt from forced liquidation. Other strategy accounts can be liquidated. All three contribute to the same share value, so the exemption gives LPs no capital guarantee.

## Liquidity & exit

**The four-day lock is only the first constraint.** Ordinary holders accrue locked shares against the protocol’s oracle clock. After unlock, the burn still depends on maintenance health and available balances. Deleveraging can delay it further.

The [published burn charge](https://docs.nado.xyz/core/nlp.md) is 1 USDT0 plus the greater of 1 USDT0 or 0.10% of the amount. The proceeds credit the trading account. Moving USDT0 to a wallet then requires a separate [exchange withdrawal](https://docs.nado.xyz/developer-resources/api/withdrawing-on-chain.md).

**Burns have been observed.** Twenty [archived burns](https://docs.nado.xyz/developer-resources/api/archive-indexer/events.md) on December 22 between 20:26 and 20:38 UTC reduced balances by 380,167.58 NLP and improved quote balances by 430,302.22 USDT0 in aggregate. All 20 started with negative quote balances. In those circumstances a credit can pay down debt before it creates any withdrawable cash. The short sample cannot establish routine processing speed.

Two December 23 transactions matched exchange debits to wallet transfers of [147.921629 USDT0](https://explorer.inkonchain.com/tx/0xed9d3abcdae60f1b42b23b8c2ac26d121833b1124da4956b2693bfd719f8d26d) and [1,100 USDT0](https://explorer.inkonchain.com/tx/0x1ef60e870df74751262bf3541c1bb7314a6e9a0bd7dbe55003fa33d06945ca61). Neither established an originating NLP burn. We give the pool no credit for an assured exit size or deadline.

## Dependencies

NLP relies on Nado’s sequencer, price feeds, margin engines and withdrawal pool. The same infrastructure marks the portfolio and determines when holders can exit. That overlap matters during a disruption. Ink availability and USDT0 issuer and bridge exposure remain additional constraints.

Trading losses directly reduce share value. Nado’s exchange insurance covers specified exchange deficits. It offers no automatic reimbursement of NLP trading losses. We also found no basis to count NLP equity as a dedicated first-loss reserve for the whole exchange.

## Contract & Admin

**One four-of-seven Safe controls key terms of the strategy.** At [Ink block 64,494,040](https://explorer.inkonchain.com/block/64494040), the configured relative weights were 1, 3.75 and 0.25. These imply the 20%, 75% and 5% targets observed in the pool. The owner can queue changes to weights and signers, add pools, redistribute balances and initiate profit sharing.

The installed settlement logic limits profit sharing to a registered recipient for a non-primary pool and requires adequate health afterward. We found no verified economic fee ceiling. Forced redistribution must balance across pools, but the initial health check excludes Pool 0.

The deployed SpotEngine and Clearinghouse source checks support the lock and burn conditions. Their main files matched the [December 21 release](https://github.com/nadohq/nado-contracts/tree/3351aed926c58d295a7e1022fe9e30d23c879d4c/core/contracts). A constants file differed, although product identity and lock duration agreed. The review found no full release-specific audit or published test demonstrating the complete mint, burn and wallet payout sequence.

## Issuer & operations

Nado operates the trading infrastructure and strategy access. Its [terms](https://www.nado.xyz/legal-docs/terms-of-use) name Spira Arc Inc. and affiliates. The review found no unconditional right to recover principal from the operator. The [contract bounty](https://hackenproof.com/programs/nado-smart-contracts) supports vulnerability reporting, with no assurance of trading continuity or compensation.

## Score rationale

| Area | Score | Main driver |
| --- | ---: | --- |
| Strategy and loss allocation | 4.5 | Concentrated active inventory and shared trading losses |
| Controls and operation | 4.0 | Discretion over signers, allocations and profit sharing |
| Withdrawal and settlement | 4.0 | Lock, health restrictions and a separate wallet exit |
| External dependencies | 5.5 | Shared pricing, settlement and USDT0 risks |

The area average is 4.5. We retain a half-point adjustment because a surge in liquidation inventory can coincide with restricted withdrawals. That produces **4.0/10**, with higher scores indicating lower risk. The score gives no additional credit for an unverified leverage ceiling, independent rescue fund or assured payout time. Evidence of those protections, a change in control or repeated payout failures would warrant reassessment.

## Revision history

- December 23, 2026 · Reconciled native NAV and deployed controls, and separated gross from net perpetual exposure. Separated exchange payments from NLP redemptions.
- November 15, 2026 · Added dated order and portfolio evidence.
