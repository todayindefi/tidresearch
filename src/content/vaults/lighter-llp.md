---
vault: Lighter Core LLP
symbol: LLP
slug: lighter-llp
protocol: Lighter
category: perp-lp
identity_kind: exchange-ledger
chain: lighter
chain_id: lighter:mainnet
pool_id: '281474976710654'
canonical_asset_id: lighter:281474976710654
vault_address: null
strategy_address: null
denomination: USDC
assessment_status: reviewed_scoped
score_status: assessed_scoped
risk_summary: USDC-denominated trading and liquidation-backstop capital in Lighter Core, with shared venue dependencies and conditional withdrawals.
date: '2026-11-23'
score_assessed: '2026-11-23'
snapshot_block: null
snapshot_at: null
total_assets: null
idle_assets: null
largest_allocation_pct: null
documentary_observed_at: null
venue_observed_at: null
ethereum_observed_at: null
overall_score: 4.0
assessment_version: lighter-core-llp-scoped-2026-11-23-v1
evidence_version: lighter-core-llp-three-owner-selected-2026-11-23-v1
source_content_sha256: 27c5d775299d903bfa013fb96557b1be17ac01ec40d1bd9e609c00533a90b5c3
source_payload_sha256: 43cd12e09275345024cc45cb8d30cf22b54d3d424e65f8f377aff1b0a82ee224
published: true
production: false
---

# Lighter Core LLP — Risk Report

**High risk · 4.0/10**

Perp LP · USDC-denominated trading and liquidation-backstop capital on Lighter Core

## Summary

LLP supplies trading and liquidation-backstop capital to Lighter Core. Depositors participate in gains and losses from those activities; ordinary trading and backstop operations can reduce their share value. LLP is not an insured USDC savings account.

This report covers **Lighter Core pool 281474976710654**, canonical asset **`lighter:281474976710654`**. It is a native exchange-ledger pool, rather than an independently identified Ethereum ERC-4626 vault. LIT staking, wLLP and other wrapped products, other public pools and Robinhood deployments are outside this assessment. The **4.0/10 overall vault score** is authored for this pool alone; it does not inherit the Lighter protocol grade or rate USDC.

## Where capital is deployed

LLP combines venue spot and perpetual books. Venue accounting, strategy assets and immediately available exit cash describe different quantities: an accounting balance does not establish money available for withdrawal. The assessment uses dated producer observations, without establishing independently recoverable NAV or complete encumbrance and claim accounting.

## Trading and backstop risk

Market inventory, open orders, funding, liquidation absorption and correlated instruments drive LLP gains and losses. Documented strategy buckets are risk-accounting mechanisms within the protocol, rather than legally segregated funds. Complete funded bucket allocation, configured loss limits and production enforcement remain unverified. A position snapshot cannot establish a leverage ceiling or future maximum loss.

## Loss allocation and dependencies

LLP can absorb losses from distressed positions. Automatic deleveraging allocates losses; it does not insure depositor NAV. Proof-based execution can support correct processing without guaranteeing profitable trades, independent asset recovery or unconditional payout. Oracle and marking inputs, operators, sequencers and settlement systems remain material dependencies.

## Withdrawals

A withdrawal has three distinct steps: pool-share payout, venue-USDC settlement and delivery of external USDC. Trading-available balance does not establish free withdrawal cash. Cooldown, LIT access or staking rules, caps, fees, permissions and final claim conditions depend on the exact product and version; this assessment does not establish a universal set of terms. No eligible holder’s complete withdrawal through to external USDC, or practical escape execution, was verified.

## Controls and execution

Selected configuration and settlement-source checks provide a bounded view of how LLP operates. They do not establish full production ledger or circuit assurance, current operator coverage, or equivalence between audited sources and deployed builds. Privileged changes and conditional emergency or priority exits remain dependencies. No universal delay, tested strategy-loss isolation or independent human control guarantee is established. Source review and public getters are different evidence from adversarial execution tests.

## Returns and what to watch

Marked per-share history measures changes in accounting value, rather than investor cash return or guaranteed APY. Exact fee, profit and reward windows, and complete attribution of realized net returns, remain unresolved. LIT staking yield is a separate product.

The overall judgment reflects trading and backstop loss exposure, common venue and control dependencies, and conditional exits. Material changes in inventory, losses, marking, operators, circuits, controls or withdrawal settlement could change that judgment. Incomplete assurance does not establish a current exploit or insolvency.

## Sources and assessment scope

Public mechanism references:

- [Lighter public pools](https://docs.lighter.xyz/trading/public-pools)
- [Liquidations and LLP insurance fund](https://docs.lighter.xyz/trading/liquidations-and-llp-insurance-fund)
- [Priority transactions](https://docs.lighter.xyz/developers/reference/priority-transactions)

**Assessment date: November 23, 2026.** This is a completed scoped assessment, with incomplete independent financial and security assurance. Documentary, venue-account and Ethereum evidence have separate original clocks. Those timestamps were not supplied for this public report and remain **unavailable**; the assessment date does not make them fresh. Current NAV, free exit cash, strategy concentration and a native pool block are also unavailable, rather than zero. No contract or strategy address is selected for the native pool.

Assessment version: `lighter-core-llp-scoped-2026-11-23-v1`.<br />
Evidence version: `lighter-core-llp-three-owner-selected-2026-11-23-v1`.

## Revision history

- November 23, 2026 — Completed scoped LLP assessment, 4.0/10. Prior partial assessment is historical.
