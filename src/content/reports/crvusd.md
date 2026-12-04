---
asset: "crvUSD"
slug: "crvusd"
aliases: ["crvUSD", "CRVUSD"]
chains: ["eth", "arb", "op", "fraxtal", "bsc", "avax", "fantom"]
category: "stablecoin"
peg_mechanism: "algorithmic"
assessment_type: "full"
date: "2026-03-28"
last_verified: "2026-10-16"
last_revised: "2026-12-04"
evidence_version: "crvusd-ethereum-targeted-2026-11-27-v1"
assessment_version: "crvusd-ethereum-targeted-2026-11-27-v1"
peg_mechanism_score: 6.0
backing_score: 5.0
liquidity_score: 8.0
issuer_score: 6.0
overall_score: 5.0
underlying_score: 4.5
structural_score: 5.5
axis_frame: six
issuer: "Curve Finance"
production: true
---

<div class="[overflow-wrap:anywhere] [&_table]:block [&_table]:overflow-x-auto [&_th]:min-w-[8rem] [&_td]:min-w-[8rem]" data-convex-governance-note="2026-11-27-v1" data-governance-source-sha256="900acc250bfc9e083c3cdc2937ef84e2de6b7cea09edcd877bba4372e0810b6a" data-crvusd-report-layout data-crvusd-targeted="2026-11-27" data-assessment-version="crvusd-ethereum-targeted-2026-11-27-v1" data-source-update-sha256="44618b21d1fef5d30afd637626880fdc497ce1bc0c1e1742e138a7de1998c0b1" data-financial-source-sha256="7e6448e3d63bd30973200ef3f94f2f6ecb5a87e5336dc78e7ee72b76b5d0e343">

# crvUSD — Risk Report

**Moderate risk · 5.0/10**

Dollar-targeting stablecoin · LLAMMA lending and authorized issuance · Curve DAO

[Live dashboard](https://tidresearch.com/dashboards/?asset=crvusd)

## Summary

crvUSD is Curve's dollar-targeting stablecoin. Borrowers mint it against crypto collateral through LLAMMA, an automated market maker that gradually converts collateral into crvUSD as prices fall. YieldBasis credit facilities, PegKeepers and a DAO-authorized lending operator provide additional issuance routes. These routes have different collateral, accounting and control risks.

The main exposures are concentration in YieldBasis, collateral prices and liquidation performance, and the authorities that can change lending and pricing behavior. Curve's Ethereum emergency wallet requires five of nine signatures. Its permissions include restricted lending-policy and callback replacement and conditional oracle repair without a proxy-level delay. An immutable token does not remove these controls over the surrounding system.

## 1 · Stability — 6.0

crvUSD targets one dollar through borrowing incentives, debt repayment and PegKeeper activity in stablecoin pools. LLAMMA gradually trades a borrower's collateral into crvUSD across price bands during a decline. A recovery can reverse those trades; sufficiently impaired positions can still require hard liquidation. This reduces reliance on a single liquidation threshold but exposes borrowers to trading losses, fees and market conditions while their positions are in the liquidation range.

PegKeepers mint crvUSD into pools when it trades above target and withdraw and burn their existing positions when it trades below target. Their ability to reduce supply therefore depends on outstanding PegKeeper debt. **Zero debt means no existing PegKeeper-issued position to withdraw and burn**, rather than the failure of every peg-support mechanism. The **November 26 16:37:39 UTC** producer reports **zero PegKeeper debt**, with API default/fallback coverage limits. This does not independently establish executable keeper capacity. Pool trading, debt repayment and other arbitrage routes remain separate mechanisms.

The December 3 **23:37:17 UTC** served dashboard showed an indicative **$0.99583**. The December 4 **00:36:30 UTC** publisher input carried **$0.99509**, about **49 bp below par**, without a separate quote timestamp for that field. The newer input reports zero PegKeeper debt, consistent with Curve’s December 3 update. Executable PegKeeper capacity and persistence of the discount remain unverified. [Curve December 3 metrics](https://news.curve.finance/curve-best-yields-week-49-2026/)

Historical market observations show a comparatively tight peg: thirty daily last-observation marks from September 16 to October 16 ranged from **$0.998543 to $1.000412**, averaging **$0.999495**. Daily samples do not establish intraday extremes. YieldBasis rebalancing can create correlated demand for, or selling of, crvUSD as BTC and ETH prices move. Earlier near-zero-to-12% rate swings are historical stress evidence, not a measured current rate regime.

The peg is an economic target, not a contractual right for every holder to exchange crvUSD for one dollar. PegKeeper capacity, oracle behavior, borrower repayment and secondary liquidity all matter during stress.

## 2 · Backing — 5.0

Backing depends on the issuance route. LLAMMA loans hold crypto collateral; YieldBasis borrowing is supported by its leveraged pool positions; the Resupply sreUSD lending operator supplies freshly minted crvUSD to a lending vault. PegKeeper issuance has no borrower collateral: the other stablecoins in its trading pools are paired market liquidity, not segregated reserves owed to holders.

Ordinary LlamaLend deposits and scrvUSD savings generally recirculate existing crvUSD. Adding their balances or all downstream borrowing to origin issuance would count the same tokens more than once. ERC-20 supply also includes pre-minted idle allocations. A useful exposure measure must identify deployed debt, minted-but-idle tokens and re-lending separately; neither a token balance nor an authorized ceiling alone measures borrowing.

At **December 4 00:36:30 UTC**, the publisher input reports **$167.57m marked backing** against **156.64m deployed crvUSD (106.98%)** or **196.61m operator-minted crvUSD (85.23%)**. About **39.97m crvUSD** of operator inventory separates the two denominators. The November 26 comparison was **111.82% deployed / 89.70% minted**. The separately served December 3 **23:37:17 UTC** payload showed **107.03% deployed / 85.27% minted**. [Public accounting export](https://tidresearch.com/dashboards/data/crvusd_backing.json)

The two ratios answer different liability-perimeter questions. Neither establishes cash, executable liquidation value or independently recoverable backing. Values marked above deployed debt can still be exposed to collateral prices, borrower repayment, pool execution and the terms of operator inventory.

### Historical issuance observations

**Resupply's allocation is executed issuance.** On October 29, vote 1509 minted and deposited an additional **30 million crvUSD**, taking the operator's mint limit and minted amount to **60 million**. At the November 2 10:36 UTC accounting snapshot, the producer attributed approximately **$25.351 million** to deployed borrowing and **$34.649 million** to excluded idle operator supply. The 60 million allocation is not 60 million of borrower debt. This is Resupply's **sreUSD**, distinct from Re Protocol reUSD. [Execution receipt](https://etherscan.io/tx/0x567e9b7264c0a6f8397648482778dd7dce742aecd96745da576f799871abca53), [allocation specification](https://gov.curve.finance/t/raise-lending-limit-of-crvusd-to-the-sreusd-lending-market-to-60m/11187).

The denominator changes the apparent collateral coverage. At that same source snapshot, the deployed-basis collateral ratio was **114.78%**, while the sensitivity counting all operator minting was **96.36%**. The latter adds idle issued tokens as liabilities without equivalent deployed collateral. It identifies an accounting exposure; it is not by itself evidence of realized bad debt or holder insolvency. Neither ratio establishes executable liquidation proceeds or independent realizability of every asset.

The standing assessment also monitors PegKeeper debt as a share of consistently defined supply. Its historical reassessment trigger is a share above 25% for more than five consecutive daily readings. That trigger addresses one component of backing risk; it does not certify the safety of YieldBasis, lending collateral or oracle valuations.

## 3 · Liquidity & Exit — 8.0

Holders normally exit by selling crvUSD on secondary markets. Curve stablecoin pools provide direct routes into dollar stablecoins; YieldBasis cryptopools provide routes through BTC or ETH that require another trade to reach dollars. Repaying a crvUSD debt is a separate use of the token and does not give an ordinary holder a reserve-redemption right.

The **December 3 22:30:05 UTC** secondary quote ladder brackets **200 bp of slippage between $5m and $10m**. The interval describes indicative secondary depth. Funded primary cash redemption remains unverified. [Published liquidity evidence](https://tidresearch.com/dashboards/data/crvusd_backing.json)

The historical **November 26 16:30:13 UTC eight-rung USDC quote ladder** includes these nominal sizing points:

| Nominal input value | Indicative USDC output before gas |
|---:|---:|
| $1 million | 999,920 |
| $10 million | 9,801,033 |

The producer brackets the **200-basis-point impact level between $1M and $10M**. This is a coarse interval, not a precise maximum exit size. Nominal sizing uses a market reference to determine native crvUSD input; $1M nominal is not a claim that exactly one million crvUSD was sold. The impact convention compares average execution rates with the smallest quoted rung and excludes that rung’s standing spread and gas. It is not the same as all-in cash cost. Quotes leave transaction execution, minimum-output protection and funded settlement unverified.

<details><summary>Historical pool and routed-quote observations</summary>

### Historical pool and quote observations

A September 10 pool-balance review found approximately **$27.16 million** on the stablecoin side of the measured PegKeeper pools and **$144.79 million crvUSD** resident in the measured YieldBasis cryptopools. Those quantities describe different assets and routes, not interchangeable cash depth. YieldBasis debt, resident token balances and pool notionals must not be substituted for each other.

The historical USDC exit ladder supporting the rating was quoted September 12:

| Trade size | Quoted total cost before gas |
|---:|---:|
| $100,000 | 2.7 basis points |
| $1 million | 3.3 basis points |
| $10 million | 16.0 basis points |
| $25 million | approximately 1,078 basis points |

These are dated routed quotes, not current offers or executed fills. Proceeds include routing spread and fees; the router's price-impact field alone is a different measure. A November 2 review still placed its routed 2% total-impact crossing in a coarse **$10 million–$25 million** bracket. The last passing rung does not locate an exact maximum exit size.

</details>

Depth can change quickly, especially when BTC/ETH volatility affects YieldBasis and borrowers at the same time. Gas, route availability, stablecoin counterparty risk and fresh minimum-output protection remain relevant. The dashboard supplies changing quote ladders; the historical rating does not guarantee their continued availability.

## 4 · Dependencies — 4.5

crvUSD depends on collateral assets, their oracles and LLAMMA’s trading and liquidation behavior. YieldBasis adds a large shared exposure to BTC/ETH market conditions and leveraged rebalancing. At the selected **November 26 16:37:39 UTC** cut, YieldBasis accounted for **103.543M crvUSD**, or **65.10% of deployed supply**. That is a deployed-supply concentration measure, not a facility ceiling over raw ERC-20 supply. Collateral recovery and correlated market moves remain material even when a marked book ratio exceeds100%.

At the December 4 **00:36:30 UTC** publisher cut, YieldBasis accounted for **104.98m crvUSD**, or **67.02% of deployed supply**, up from **65.10%** on November 26. The lower marked cushion and rising concentration increase sensitivity to collateral prices and correlated rebalancing. Curve reported that YieldBasis BTC pools joined its propAMM design and the YieldBasis DAO moved **2.5m YB** to a rewards multisig. Changes to credit ceilings, realized losses or emergency authority were not verified. Curve’s compiler proof does not establish proof coverage for the installed crvUSD deployments. [Curve November recap](https://news.curve.finance/curve-monthly-recap-november-2026/)

Historically, recorded YieldBasis debt was approximately **$98.833 million**, or **54.54% of the $181.224 million deployed-basis measure**, at the November 2 10:36 UTC snapshot. This concentration uses deployed debt over deployed supply, not a facility ceiling over raw ERC-20 supply.

The YieldBasis **WETH/crvUSD pool has an attached external pricing policy**. Its deployed reserved-profit fraction is **43%**. The official forum specification says 42.2%; the executed payload and pinned getters support 43%. The policy governs swap pricing, fees and leveraged-token deposit checks. It does not grant direct crvUSD minting authority or establish rollout to every YieldBasis market. [Policy execution](https://etherscan.io/tx/0x81f0fd5865f685a277de75b05f097538a49ab9b695c882b9425983f221a64fc3), [forum specification](https://gov.curve.finance/t/curve-part-of-turning-weth-crvusd-yieldbasis-pool-into-a-permissionless-propamm/11194).

YieldBasis DAO configures this policy and its verifier settings. Its voting mode permits early execution, so a seven-day voting duration is not a guaranteed seven-day update delay. Curve's emergency authority can **kill and revive the policy**. Killing it returns behavior to the pool's native fee/target logic and refuses reports; it is not a frozen-price guarantee. Policy replacement or removal through Curve's AMM owner proxy requires the ordinary DAO route.

Signed Pyth reports add verifier, signer and delivery dependencies. The verifier is upgradeable and its owner can change trusted signers. The ultimate governance threshold and delay behind that owner's contract remain unresolved. The policy treats crvUSD as one dollar rather than independently converting crvUSD/USD, so an authenticated ETH price does not eliminate crvUSD peg risk.

Cross-chain holdings add the relevant native-bridge or LayerZero transport and chain-governance exposure. Earlier bridge reviews retain their original dates. The November child-gauge migration establishes gauge administration, not a refreshed token-bridge audit or complete cross-chain delivery history. Holding crvUSD alongside scrvUSD or leveraged claims backed by it preserves substantial common exposure.

## 5 · Contract & Admin — 5.5

The Ethereum crvUSD token is immutable, while factories, lending policies, oracles, proxies and PegKeepers retain separate governed authority. The bounded current control pin is Ethereum block **26,500,614**, **November 26 16:37:11 UTC** (November 27 Taipei), covering the core factory, lending ownership proxy and PegKeeper regulator. Token immutability does not remove these surrounding powers. [Control pin](https://etherscan.io/block/26500614)

The DAO retains ordinary factory authority, including **raising debt ceilings and unrestricted proxy execution**. The **5-of-9 eDAO** can intervene **without a proxy execution delay**, including reducing factory ceilings, replacing selected lending policies or callbacks, conditionally repairing oracles and pausing or resuming PegKeeper provision and withdrawal. The regulator’s kill state was **zero** at the pin. A **seven-day voting duration is not a general execution timelock**.

Authorization is split: the emergency proxy cannot raise factory ceilings, and the DAO can revoke its emergency address. These restrictions constrain the emergency path but do not eliminate the ability to change exits and risk settings quickly. They support the retained **5.5 Ethereum judgment after reassessment**, with immediate interventions and incomplete dependency coverage limiting assurance. Conditional oracle repair tests availability, not economic correctness; an available replacement can still introduce valuation risk.

### Code assurance and remediation

ChainSecurity’s core and PegKeeper V2 reports cover relevant contract families. The verified installed token/factory and regulator source differ from sampled reviewed or fix revisions, and remediation correspondence across **nine sampled markets** and their dependencies remains partial. A report’s relevance is not an installed-build match. These family scopes do not establish complete current upgrade/admin-role coverage or installed remediation across the dependency stack. [Audit catalogue](https://knowledge.curve.finance/user/security/audits) · [PegKeeper V2 audit](https://reports.chainsecurity.com/Curve/ChainSecurity_Curve_PegKeeperV2_Audit.pdf)

MixBytes’s **June 2023** audit names the current Ethereum token and ControllerFactory addresses and the original Controller/LLAMMA pair. That pair’s recorded debt ceiling was **zero** at the current pin. The auditor reported **two critical findings fixed**; independent installed-build and fix correspondence remains open. StateMind’s **February 2024** engagement covers isolated lending. Later-market, PegKeeper and dependency assurance remains partial. These scopes cannot establish whole-system protection.

Published specifications and invariant-test definitions provide useful code evidence. No installed-build test run or formal proof was established in this refresh. The published bounty offers **up to $250,000 for qualifying reports**, with exact address and dependency eligibility unverified. These facts provide no assurance uplift. [Bounty terms](https://resources.curve.finance/developer/security)

### Separately dated module and remote scope

The **November 2 12:20:23 UTC**, block **26,327,058**, module review identified LendingOwnerProxy `0xeda020b067872717901916a3b8c724c21f6080d1`, AmmOwnerProxy `0xeda0108d5bb8cde2ba4a59e22f3ed5d211c77187` and the Ownership Agent `0x40907540d8a6c65c637785e8f8b742ae6b0b9968`. These are forwarding/access-control contracts, not token implementation proxies. The public migration specification agrees with the restricted emergency-route design; the November 26 pin checks the sampled current entrypoints. [Migration specification](https://gov.curve.finance/t/emergency-dao-proxy-upgrade/11193) The separate LLv1/LLv2, AMM and YieldBasis-specific observations above retain their original dates and scope. The new pin does not refresh every oracle, migration, market or dependency.

The earlier child-gauge review on Arbitrum, Optimism, Sonic and Taiko recorded common 5-of-9 emergency memberships; it did not establish signer independence or equal lending permissions. Optimism’s destination receipt was verified, while parts of the other destination chronology remain unresolved. The separate Resupply mint-factory ownership and YieldBasis verifier-owner governance also remain distinct from the current core pin. No remote-chain or scrvUSD control update is implied.

Reassess on materially broader fast authority, a live bypass, or exact deployed remediation and test coverage. Current sampled assurance remains partial, and dependency-level gaps remain open.

### Concentration in Curve ownership votes

Convex cast 411.04 million veCRV, or 52.97% of eligible voting power, on Curve ownership proposal #1510. Stake DAO cast 118.19 million veCRV, or 15.23%. Convex's vote weight alone was sufficient to meet the 30% quorum and 51% support thresholds at that snapshot. Curve ownership votes can raise crvUSD issuance ceilings and change administrative permissions. [Curve proposal #1510](https://www.curve.finance/dao/ethereum/proposals/1510-ownership/) · [Curve voting rules](https://knowledge.curve.finance/developer/curve-dao/governance/overview)

On November 27, the live Convex Ethereum executor allowed anyone to submit a finalized vote. The Convex 3-of-5 Safe can replace vote operators and can submit as a guardian after voting closes and before platform finalization. A second operator on the executor's configuration owner was observed, with its full reach unverified. The exact execution path of #1510 and current veCRV and vlCVX concentration remain unverified. Immediate crvUSD emergency powers belong to Curve's separate 5-of-9 Emergency DAO. [Convex voting design](https://github.com/convex-eth/voting) · [November 27 Ethereum block](https://etherscan.io/block/26504260) · [Curve Emergency DAO](https://knowledge.curve.finance/user/dao/emergency-dao)

## 6 · Issuer — 6.0

Curve is a long-running DeFi protocol governed through veCRV voting. Michael Egorov is a publicly identified founder and also a central figure in YieldBasis. This shared involvement concentrates influence over the protocol and its largest supply dependency; it does not establish wrongdoing or independent decision-making between them.

Public governance documents identify **Swiss Stake AG**, Switzerland, as a developer and DAO grant recipient. Its H1 progress report describes received Phase 2 funding for operations **through December 31, 2026**. That supports development continuity; it does not make the developer a corporate par-repayment obligor or a segregated reserve custodian. The funding statement is a dated report, not a new November financing event. [Developer grant](https://gov.curve.finance/t/funding-proposal-for-swiss-stake-ag-grant-proposal-2026/10953) · [H1 progress report](https://gov.curve.finance/t/h1-2026-progress-report-curve-ecosystem-grant/11161)

The **November 27 documentary review** leaves corporate repayment obligations, tokenholder priority, enforceable holder recourse, segregated custody and an independent reserve examination unverified. Issuer **6.0 remains provisional on this scope**, pending a broader reassessment. The separately published issuer export dated **September 10** is historical context rather than a current documentary selection. Grant terms and developer funding do not establish a token-specific guarantee or general holder insolvency rights.

## What to watch

- PegKeeper debt and paired stablecoin liquidity, using consistent supply definitions and multi-day observations.
- YieldBasis deployed debt, collateral values, policy/verifier changes and performance during correlated BTC/ETH stress.
- Resupply operator minting, actual borrower debt, idle balances and the liquidity required to unwind them.
- Lending-policy, callback and oracle changes, emergency revocation, and evidence completing cross-chain destination execution.
- Fresh USDC exit quotes at the intended size, including fees, gas and executable route conditions.

## Sources, methodology and review scope

The retained whole-report verification is **October 16, 2026**. **November 27** is a targeted Ethereum reassessment and publication revision, not renewed verification of all chains, dependencies, holder exits or assurance. The exact native Ethereum token is `0xf939e0a03fb07f59a73314e73794be0e57ac1b4e`. Other listed deployments retain their historical scope; this refresh adds no listing or remote grade.

Original source clocks remain separate:

- Selected accounting: **November 26 16:37:39 UTC**, public BM production release **835ed8f**.
- Peg history point: **November 26 15:18:25 UTC**; the quote ladder’s market-sizing reference is a different observation.
- Routed quote ladder: **November 26 16:30:13 UTC**, eight rungs, indicative before gas.
- Core Ethereum controls: **November 26 16:37:11 UTC**, block **26,500,614**. Module, LLv1/LLv2 and YieldBasis-specific evidence retains **November 2** clocks.
- Issuer documentation: **November 27** review of published developer/grant material; the public **September 10** issuer export remains historical.

The earlier **November 26 06:36:19 UTC** cut reported **$177.955M backing**, **$158.952M deployed supply / 111.96%**, and **$198.165M operator-minted basis / 89.80%**, with **$103.559M YieldBasis /65.15%**. The then-served **01:36:20 UTC** export instead showed **112.01% /89.85%** and a **$0.99772** indication. These are older separate cuts, not fields to splice into the selected later snapshot.

All numeric grades are unchanged. Contract & Admin **5.5** is retained after the bounded exact-Ethereum reassessment; Issuer **6.0** remains provisional on its documentary scope. Overall **5.0** is an authored judgment rather than an arithmetic mean. Book coverage, quote outputs, auditor-reported fixes and developer continuity each provide different evidence and do not establish independently recoverable backing, funded settlement or complete installed-system assurance.

The [public dashboard](https://tidresearch.com/dashboards/?asset=crvusd) may advance separately. Source timestamps are not replaced by a page-generation date. Deployed and operator-minted denominators remain distinct; re-lending and bridges do not create independent origin backing. PegKeeper debt and paired assets must be treated symmetrically. Current verifier-owner governance and parts of cross-chain execution history remain open.

Assessment/evidence version: `crvusd-ethereum-targeted-2026-11-27-v1`.

## Revision history

- **2026-12-04:** Updated the marked backing, peg and depth observations and YieldBasis concentration. November 27 control and issuer evidence retain their original dates.

- **2026-11-27 — governance concentration.** Added the proposal #1510 snapshot and separately dated Convex executor/Safe controls. No new current concentration, execution-path or emergency-power conclusion; grades and prior clocks unchanged.

- **2026-11-27:** Adopted separately dated public November26 financial/peg/quote cuts, core Ethereum control reassessment and bounded developer-document review. Grades and October16whole-verification date unchanged; no new listing or remote refresh.

- **2026-11-24:** Added separately dated deployed/operator-minted accounting views, YieldBasis concentration, spot mark and coarse indicative exit brackets. All scores unchanged. Aligned the full-verification field to the cleared October 16 baseline; November 2 authority scope remains unchanged.


- **2026-11-02:** Incorporated the restricted eDAO migration, attached WETH policy and deployed 43% fraction, executed Resupply mint/deposit and outstanding governance/execution limits. Reorganized the report into the current reader-first format. Scores and full-verification date unchanged.
- **2026-09-12:** Liquidity assessment adopted the dated routed USDC exit ladder; Liquidity 8.0 is retained.
- **2026-09-08–10:** Backing and Overall returned to 5.0 following the multi-day PegKeeper-share review; authority and supply observations were reviewed with the recorded coverage limits.
- **2026-08-23:** Backing and Overall temporarily reduced to 4.5 during the PegKeeper issuance excursion. The historical sequence remains part of the assessment record.

</div>
