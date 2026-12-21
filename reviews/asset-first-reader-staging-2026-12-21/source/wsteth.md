---
asset: wstETH
slug: wsteth
aliases:
- wstETH
- Wrapped stETH
- Wrapped liquid staked Ether
chains:
- eth
category: wrapped-token
underlying_assets:
- stETH
- ETH
date: '2026-05-26'
yield_bearing: true
assessment_type: full
denomination: ETH
last_verified: '2026-11-17'
last_revised: '2026-12-10'
score_status: assessed
score_assessed: '2026-11-17'
issuer: Lido protocol/DAO; universal corporate repayment guarantor not established
volatility_score: 8.5
backing_score: 8.5
liquidity_score: 8.0
underlying_score: 6.0
structural_score: 7.5
issuer_score: 7.0
overall_score: 7.5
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
assessment_version: wsteth-six-axis-2026-11-17-v1
evidence_version: BM:bm-phase1-staking-selected-six-axis-v1;DA:staking-operating-delta-v2;TokenAnalyst:staking-token-rights-v1;Security:staking-assets-security-v1
selected_evidence_sha256: d84ac811f77b2c924e3879d6bcaf0c2bd97a23d9064063d42a8f0c0237fd0baf
token_address: '0x7f39c581f595b53c5cb19bd0b3f8da6c935e2ca0'
assessment_scope: Exact native Ethereum wstETH only. Remote representations and their
  independently dated assessments are outside this report.
---

# wstETH — Risk Report

## Summary

<p>wstETH lets you hold Lido’s staked ether without your token balance changing each day. Staking rewards generally increase the amount of stETH each token represents. To spend the proceeds as ether, you still need to sell or go through Lido’s withdrawal process.</p>

## 1 · Stability — 8.5

<p>The token tracks a staking claim measured in stETH. Its market value in ETH can still diverge from that claim.</p>

<p>The reference is <strong>stETH per wstETH and the ETH value of that staking claim</strong>, not USD 1. At the November 17 native pin, the rate was approximately <strong>1.249382748367544 stETH/wstETH</strong>. Underlying stETH/ETH basis, losses and redemption timing affect economic value. ETH/USD investment movement is unscored here.</p>

## 2 · Backing — 8.5

<p>The wrapper should hold the same amount of stETH that its shares represent. This checks the asset inside the wrapper. Losses or delays in Lido’s underlying staking and withdrawal process can still affect holders.</p>

<p>At <a href="https://etherscan.io/block/26672630">Ethereum block 26,672,630</a> on December 20 at 15:57:23 UTC, one wstETH represented 1.252589 stETH. The wrapper held 4,713,407.529 stETH against claims of 4,713,407.528 stETH, essentially matched.</p>

## 3 · Liquidity & Exit — 8.0

<p>Unwrapping gives you stETH. To receive ETH, you can sell or enter Lido’s withdrawal process. A market quote depends on the size, route and prevailing prices.</p>

<p>The largest <a href="/dashboards/?asset=wsteth">Ethereum market test</a> in the December 20 report quoted 6,531.49 WETH for about 5,220.27 wstETH. The $10 million input size used the earlier ETH/USD mark at 15:17:47 UTC. The <a href="https://etherscan.io/block/26672631">market reference block</a> is separate from the wrapper balance pin. The quote has no separate timestamp and was not executed. The December 20 Pyth reference was 1.251289 ETH per wstETH at 15:25:40 UTC. This is distinct from the on-chain stETH-per-wstETH conversion.</p>

<p>A Lido withdrawal creates an NFT. The oracle must finalize the request before the NFT holder can claim ETH. Queued assets stop earning holder rewards and remain exposed to losses until finalization. Neither the wrapper balance nor a quote establishes the amount or timing of a stressed payout.</p>

## 4 · Dependencies — 6.0

<p>The Monad route limit check could not identify the expected backing leg. Current bridge capacity remains unknown, and the separate Monad assessment retains its own scope.</p>

<p>The native path is wstETH→stETH shares→pooled validator/reward accounting→buffer or validator withdrawals→queue finalization/claim. Validator operators, clients, reporting committees, oracle correctness and governance can affect value and liveness. The operator’s infrastructure independence and complete concentration were not newly reconstructed in this finite pass.</p>

<p>Native wstETH has no separate restaking yield promise, but DeFi use can add leverage, receipt and liquidation dependencies outside the token itself. A price feed following the accounting conversion can differ from executable stressed bids. Remote bridges, and the ether.fi-dependent selected market route, add separate failure paths rather than independent reserves. EarnETH/EarnUSD or Firelight cover does not insure ordinary stETH/wstETH or a leveraged lending position merely using it.</p>

## 5 · Contract & Admin — 7.5

<p>The wrapper code is fixed. Downstream governance, reporting and withdrawal controls can still change how quickly you receive ETH.</p>

<p>The Ethereum wrapper is immutable, while the stETH pool, oracle and withdrawal queue depend on mutable governance and emergency controls. At <strong>Ethereum 26,434,079 / November 17 10:10:35 UTC</strong>, native wstETH was source/runtime-bound direct WstETH with the canonical fixed stETH pointer and no wrapper-local owner, upgrade or pause entrypoint in inspected source. Underlying stETH, its reporting and withdrawal queue remain mutable dependencies. Source/runtime records are not independent audited-build/remediation or complete role-history assurance.</p>

<p>The queue proxy/current logic, Lido Agent, AccountingOracle, DualGovernance and EmergencyProtectedTimelock were bound. Current queue PAUSE roles point to <strong>ResealManager and CircuitBreaker</strong>, not solely a direct committee address. The registered CircuitBreaker pauser was live; its configured finite pause was <strong>21 days</strong>, within the source-defined policy. Its complete current committee Safe quorum was not captured, so historical signer counts are not presented as new measurements. Resealing can extend pauses under specific governance/state conditions.</p>

<p>DualGovernance was in Normal state and emergency mode was inactive, with emergency protection enabled. Selected normal timers include <strong>three days minimum execution</strong>, <strong>three days after submission</strong> and <strong>one day after scheduling</strong>. They must not be added into a blanket guaranteed exit window: current Voting timing, Agent/Kernel/ACL reach, emergency committee thresholds, pending proposals and every conditional bypass were not fully walked. Holder veto/exit-dependent governance is meaningful protection, but no universal old eight-day total is credited. <a href="https://docs.lido.fi/guides/dg-guide/">Governance guide</a>.</p>

## 6 · Issuer — 7.0

<p>Lido’s withdrawal mechanism determines the holder’s claim. It leaves recovery dependent on protocol operation and validator performance.</p>

<p>Lido's interface terms still display <strong>September 23, 2026</strong>. The maintainers disclaim owning, operating or controlling the middleware; no new corporate ETH repayment guarantee is established. Interface dispute terms and protocol withdrawal claims are separate, and current insolvency priority or enforceability is not independently established. <a href="https://lido.fi/terms-of-use">Interface terms</a>.</p>

<p>The exact MetaMask Staking operator-exit thread still has five posts, with its last update <strong>October 23</strong> reporting Proposal 15 enacted and target limits zero. No later final penalties, foregone rewards, compensation or complete withdrawal/re-entry tally was found in that thread. Absence of a tally is not zero loss or a holder withdrawal SLA. <strong>Issuer 7.0 and Overall 7.5 are retained</strong>, without a new financial, control or all-incident clearance. The original terms/event and whole-review dates remain separate from this reread. <a href="https://research.lido.fi/t/security-disclosure-metamask-staking-precautionary-out-of-order-exits/11961">Operator disclosure</a>.</p>

## Sources and review scope

<p>The full Ethereum review dates to November 17. Later wrapper, quote and authority observations have separate clocks. The Monad bridge check does not reassess Ethereum or transfer its grade.</p>

<p><a href="/dashboards/?asset=wsteth">Live dashboard</a> · <a href="https://docs.lido.fi/contracts/withdrawal-queue-erc721/">Lido withdrawal documentation</a></p>

## Revision history

<p>December 21, 2026 · Reorganized the explanation around the holder’s claim and incorporated separately dated observations.</p>

<p>2026-11-26: aligned the existing Ethereum report with the November 17 six-axis assessment. Source observations retain their original dates. Remote representations are excluded from this release.</p>
