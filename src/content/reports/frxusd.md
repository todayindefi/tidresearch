---
asset: "frxUSD"
slug: "frxusd"
aliases: ["frxUSD", "Frax USD", "FRXUSD"]
chains: ["eth", "fraxtal", "abstract", "aptos", "arbitrum", "avalanche", "base", "berachain", "blast", "bsc", "hyperliquid", "ink", "katana", "linea", "mode", "monad", "movement", "optimism", "plume", "polygon", "polygon_zkevm", "robinhood", "scroll", "sei", "solana", "somnia", "sonic", "stable", "tempo", "unichain", "worldchain", "xlayer", "zksync"]
category: "stablecoin"
peg_mechanism: "fiat-backed"
assessment_type: "full"
date: "2026-06-10"
last_verified: "2026-10-12"
last_revised: "2026-11-27"
evidence_version: "frxusd-targeted-2026-11-24-v1"
assessment_version: "frxusd-targeted-2026-11-24-v1"
peg_mechanism_score: 6.5
backing_score: 6.5
liquidity_score: 5.5
underlying_score: 4.5
structural_score: 3.5
axis_frame: six
issuer_score: 5.0
overall_score: 5.5
issuer: "Frax Finance / Frax Inc"
featured: false
production: true
live_dashboard_url: "https://tidresearch.com/dashboards/?asset=frxusd"
---

<div class="[overflow-wrap:anywhere] [&_table]:block [&_table]:overflow-x-auto [&_th]:min-w-[8rem] [&_td]:min-w-[8rem]" data-shared-frxusd-report data-frxusd-targeted="2026-11-24" data-frxusd-nov27-refresh="v1" data-targeted-release-version="frxusd-production-refresh-2026-11-27-v1" data-financial-sha256="e41c176bf6b3ac09d192caec1e82be6e48cd2693a1178c71fa9152fed47c6d2d" data-issuer-sha256="48e26a11574f80f4a38095d9a85a2a849baa2cccf9b119f2a6e04cbfc2c90ddc" data-contract-admin-sha256="b019bbb5a1ed61c10c46072d6e056b11054c22ad9bd96d16cd4636e5002460be" data-assessment-version="frxusd-targeted-2026-11-24-v1" data-source-update-sha256="0fcf1d71f3d867a4e0ad5c95baf926f041a5d90dd26408b7d9d016f9fa4a1adc">


# Frax USD (frxUSD) — Risk Report

**Moderate risk · 5.5/10**

Dollar stablecoin backed by tokenized Treasury funds and bank cash. frxUSD pays no native yield; holders may stake into sfrxUSD.

## Summary

frxUSD is Frax’s dollar stablecoin, issued by Frax Inc and backed primarily by tokenized Treasury funds and bank cash. It is distinct from legacy FRAX; staking into sfrxUSD adds a separate vault and strategy exposure.

The issuer’s **November 27 03:43:47 UTC** balance sheet reports **$94.843m in assets against $91.890m in global liabilities**, or **103.2130% coverage**. A later partial on-chain verifier observes **$92.738m in modeled assets**, equivalent to **100.9228%** of that separately timed issuer liability figure. This is a cross-clock comparison, not independently established global coverage.

Reserve concentration, access to custodians, immediate owner balance controls and incomplete remote liability reconstruction are the central risks. Available inventory and indicative market quotes do not establish settled redemption proceeds.
## 1 · Stability — 6.5

frxUSD targets one dollar through overcollateralized cash-equivalent reserves and 1:1 custodian mint/redeem contracts. The canonical successor price series contained 617 hourly observations from September 16 through October 11. Its latest mark was **$0.999669**, with a range of **$0.999669 to $1.000083** and a mean of $0.999906.

The price series is a Chainlink observation rather than an executable quote. Fraxtal uses the same canonical mark, so it does not independently establish a Fraxtal market price. Redemption is also asset-selective: holders may use custodian contracts with available collateral, but Frax does not guarantee a particular reserve asset or custodian will remain available. Tight oracle observations do not eliminate the access, inventory and payout-asset differences across redemption routes.

## 2 · Backing — 6.5

The reserves combine tokenized Treasury funds and bank balances. Frax’s global balance sheet, effective **November 27 03:43:47 UTC** and retrieved **03:53:21 UTC**, reports **$94.843m assets / $91.890m liabilities (103.2130%)**. These are issuer-reported figures. The separate verifier at **Ethereum block 26,504,053 / 04:08:23 UTC** observes **$92.738m** in modeled on-chain assets. Its **100.9228%** comparison uses the earlier issuer’s $91.890m denominator; it is not independent global coverage. The generation marker **04:08:02 UTC** precedes the native block timestamps, so the native timestamps identify the observations. [Issuer balance sheet](https://api.frax.finance/v2/frxusd/balance-sheet/latest) · [Ethereum verifier pin](https://etherscan.io/block/26504053).

At the issuer’s Ethereum pin **26,503,932**, independently matched supply was **84,754,957.556 gross frxUSD**, including **10,487,939.462** in the Fraxtal L1 bridge, leaving **74,267,018.094** after that exclusion. At its later pin the verifier measured **74,266,914.551** net Ethereum units and added **8,321,054.950** native Fraxtal units at **block 44,470,900 / 04:08:31 UTC**: **82,587,969.501** across those two observed rows. The issuer separately reports **9,302,038.069** across 31 remote-designated rows. This is the sum of those issuer rows, not a missing-liability estimate derived from differently timed totals. [Issuer Ethereum pin](https://etherscan.io/block/26503932) · [Fraxtal pin](https://fraxscan.com/block/44470900).

Ethereum escrow is deducted once before corresponding destination supply is added. Remote token and bridge lineage, further lockbox offsets, burn/mint and in-flight accounting remain incomplete. Several reserve marks use par conventions. The large BitGo WTGXX balance lacks independent evidence of Frax beneficial ownership or unrestricted access; **$2.006m Erebor USD** remains issuer-reported without verified bank evidence. Modeled balances are not realizable recovery. [Token terms](https://frax.com/frxusd-terms).

### November 26 comparison

The **November 26 07:08:11 UTC** verifier observed **$91.316m** in independently observed and modeled on-chain assets against that edition’s **$90.433m issuer denominator (100.9767%)**. This older cross-clock comparison is not a current independent global-coverage measure. [November 26 pin](https://etherscan.io/block/26497776).

### Historical reserve observations

Frax Facts reported the following historical composition at **2026-10-11T16:03:47Z**:

| Reserve | Value | Share |
|---|---:|---:|
| WisdomTree WTGXX | $67.49m | 62.22% |
| Superstate USTB | $23.12m | 21.32% |
| BlackRock BUIDL | $15.84m | 14.61% |
| Erebor Bank segregated cash | $2.00m | 1.85% |
| AUSD, USDC and USDB | $38 | <0.01% |
| **Total** | **$108.46m** | **100%** |

In that October snapshot, reported assets exceeded circulating liabilities by **$2.98 million**. The November 3 DeFiLlama register shows a higher **68.56% WTGXX share**, versus **62.22%** in October. These observations use different dates and sources; they are not a same-time reconciliation.

At Ethereum block **26,173,067** on October 12, 2026, backing-monitor independently matched Frax's reported quantities for both WTGXX accounts, USTB, BUIDL and USDC. An independent Superstate price valued USTB only **$63.76** above Frax's mark. The observable token balances represented **$106.454 million, or 98.15% of issuer-reported assets**. This materially strengthens the reserve evidence beyond relying on Frax's API alone.

### Frozen November 3 shared baseline

In DeFiLlama's **November 3, 2026, 09:00:07 UTC** reserve-register run, reserves were **$98.767 million** against **95.494 million frxUSD outstanding**. Coverage was **103.43% at $1 per token**; the displayed **103.45%** uses market-valued liabilities. WTGXX accounted for **68.56%** of reserves.

DeFiLlama claims verification of full reserves, including BitGo-held WTGXX and Erebor cash. This adds third-party reserve disclosure alongside the October fixed-block token reconciliation. Concentration, incomplete independent global liability coverage, asset-selective redemption and administrative powers remain material risks.

[DeFiLlama's public reserve page](https://defillama.com/verified/frxusd) claims “Full reserves” verification, including BitGo WTGXX and Erebor cash. The accepted shared snapshot, retrieved **November 3 at 10:00:15 UTC**, includes **$2.006 million Erebor cash** and has source clock **09:00:07 UTC**; positions retain separate observation times. It reports **$98,767,291.03 reserves**, **95,494,024.11 tokens outstanding** and **$95,473,373.08 market-valued liabilities**. The displayed **103.45% coverage** uses the market-valued denominator. Coverage at **$1 per token is 103.43%**, with a **$3,273,266.92 surplus**. A lower token market price can improve the market-valued ratio without increasing resources available for $1 redemption.

DeFiLlama's verification claim is distinct from backing-monitor's October fixed-block reconciliation. The public register does not expose bank statements, beneficial-ownership evidence or verification procedures sufficient to reproduce the off-chain conclusions. It does not establish a financial audit, beneficial ownership or complete multichain liability reconciliation. Erebor's FDIC-insured account description does not establish unlimited protection.

The October reconciliation independently matched token quantities but did not establish Frax's beneficial ownership of the **$52.890 million BitGo WTGXX balance** or independently verify the **$2.004 million Erebor cash balance** at that date. Most non-USTB values used par conventions, and remote OFT liabilities were incompletely enumerated. The newer third-party register improves disclosure without closing those independent-verification gaps. The shared snapshot separately retains BM's **November 3, 09:07:59 UTC** Ethereum check at **block 26,333,274**, still classified as partial: independent global coverage is withheld because remote liabilities are incomplete. BitGo beneficial ownership and eligible Erebor bank evidence remain independently unresolved. DeFiLlama's chain totals already net bridge-locked Ethereum tokens; subtracting that escrow again would understate liabilities.
## 3 · Liquidity & Exit — 5.5

Holders can sell frxUSD on secondary markets, use an available custodian route, or use a FraxNet cross-chain route returning USDC through CCTP. Eligibility, payout assets, inventory, fees and bridge dependencies differ; there is no uniform permissionless USDC promise across these paths.

The separately dated custodian probe at **Ethereum block 26,503,155 / November 27 01:07:32 UTC** found **545,664.572685 USDC** in the public USDC ERC-4626 route, with a zero-fee 1,000-unit preview. The separately gated WTGXX route showed **14.646m WTGXX** payout inventory and a **one-basis-point** preview fee. A non-allowlisted receiver was rejected in the producer’s check. WTGXX token delivery and eventual fund cash redemption are separate; that inventory is excluded from open USDC capacity. Other custodians were not enumerated. A balance or preview does not prove a funded, eligible settlement. [Custodian pin](https://etherscan.io/block/26503155) · [Redemption design](https://docs.frax.com/protocol/assets/frxusd/frxusd).

The **November 27 Ethereum frxUSD → USDC** KyberSwap batch began **03:53:35 UTC**, with a declared quote-window end of **03:53:49 UTC**. Returned per-rung timestamps span **03:54:01–03:54:21 UTC**; these clocks are separate. The **50 bps size-impact bracket was $7.711m–$8.052m**, at **49.05–56.28 bps** against the $1,000 reference. A **200 bps crossing was not reached at the largest $10m rung**. At **10k / 100k / 1m frxUSD**, outputs were **9,999.939376 / 99,994.121727 / 999,367.766306 USDC before gas**. The Frax custodian source was excluded and no rung touched a known Frax custodian. These are indicative routes: no build, fill or settled-cash result was established. Inventory and quotes are not additive executable capacity. [KyberSwap route documentation](https://docs.kyberswap.com/kyberswap-solutions/kyberswap-aggregator/developer-guides/execute-a-swap-with-the-aggregator-api).

### Historical October quote sample

The October Ethereum frxUSD→USDC quote ladder showed:

| Sell size | USDC out | All-in shortfall |
|---:|---:|---:|
| $1,000 | $999.81 | 1.9 bps |
| $10,000 | $9,998.21 | 1.8 bps |
| $50,000 | $49,989.83 | 2.0 bps |
| $100,000 | $99,978.09 | 2.2 bps |

That historical indicative sample covered sizes through $100,000 without locating the 50-bps crossing. It did not establish funded execution, seven-figure capacity, redemption timing or liquidity on remote networks. The later dated ladders extend the quoted size range without establishing aggregate executable capacity.
## 4 · Dependencies — 4.5

frxUSD depends on the reserve assets, their managers and custodians, and the contracts and bridges that move claims between networks. WTGXX was the largest reserve leg at **68.56% in the dated November 3 DeFiLlama snapshot**. USTB and BUIDL add manager diversification, while Erebor cash and smaller AUSD, USDC and USDB balances introduce their own issuer and access dependencies.

Treasury-fund tokens depend on fund operation, custody, transfer eligibility and cash-redemption arrangements. Other reserve assets cannot guarantee replacement access during a WTGXX or custodian impairment. A token balance does not establish unrestricted title or liquidity; remote representations add bridge and supply-accounting dependencies. Current independent reserve assurance and a complete remote liability reconciliation remain incomplete.
## 5 · Contract & Admin — 3.5

Ethereum frxUSD is an upgradeable token with separate owner, minter and timelock powers. At **Ethereum block 26,504,027 / November 27 04:02:59 UTC**, upgrades and new-minter admission use the shared **24-hour configured timelock (two-hour minimum)**. The **4-of-7 Safe** retains immediate balance-affecting controls. [Canonical addresses](https://docs.frax.com/protocol/assets/frxusd/addresses).

**Current token authority.** The proxy runs version 3.0.1 at 0x5c19d7c2838769ed3c5a1e506600940e62ff901f, changed from the October implementation 0x0000000048d2c8baf31742f6765383278bada4d5. Token owner 0xffffff4f3bac444b2c0ecf2a1840d018be783937 is a configured 4-of-7 Safe, with no pending owner observed. The installed code still gives the owner immediate arbitrary-balance burn, freeze/thaw, pause/unpause, and removal of minters. It can also appoint or remove freezers. Freezers can freeze, while thaw and owner burn use separate owner powers. Pause was off at the pin. Account-specific freezer membership, Safe modules/guards, signer independence and pending transactions were not exhaustively assessed. [Verified implementation](https://sourcify.dev/server/v2/contract/1/0x5c19d7c2838769ed3c5a1e506600940e62ff901f?fields=all)

**Minter admission and upgrades.** New minter admission now requires the token's configured timelock. The owner-only initial assignment path is closed while that field is set. The token's mint timelock is 0xb898ad2976b4d8f2e21521c9db16b7497825e503. It also owns ProxyAdmin 0x0b2c3df006b2bd43cbcc60075e7a0bf314474ed6. Both routes therefore use the same configured 86,400-second delay and 7,200-second minimum; the same 4-of-7 Safe administers the timelock. Existing authorized minters can still issue or burn through their token entry points without waiting for a new admission. Module cap, custody and settlement rules govern individual routes. The token source has no global mint cap. The registered timelock is itself a minter. Upgrades and new-minter admission have a delay; immediate owner controls remain separate.

**Reserve and bridge controls.** Eight active minter entries were read: six custodians, the Ethereum OFT adapter and the timelock. The documented USTB, BUIDL, USDC, USDB and WTGXX module implementations, owners and individual caps matched October. Each of their ProxyAdmins is owned by the shared timelock. The sixth custodian remains under the same operating Safe, with a distinct upgrade timelock whose observed delay and minimum are 48 hours, administered by a configured 3-of-5 Safe. Historical custodian evidence identified owner controls for module caps, fees and reserve recovery; unchanged slots are not a complete current operational role or funded reserve walk. The Ethereum OFT adapter's owner and ProxyAdmin owner were read; remote peers or validation configuration were not cleared. Per-route access and payout assets differ. Module caps do not establish eligible cash or synchronized withdrawal capacity. [Frax custodian addresses](https://github.com/FraxFinance/docs/blob/master/pages/fraxnet/addresses/fraxnet-custodians.mdx) · [Reserve and redemption design](https://docs.frax.com/protocol/assets/frxusd/frxusd)

### Audit, fixes, tests and specifications

- **Canonical token.** Zellic's October 19, 2026 ecosystem report, announced by Frax in November, lists frax-tokens revision f0f24fb59fb2ea234afc38e5bb45aeee54c76768. All six first-party files in the installed implementation's Sourcify compilation record match that commit byte for byte. The public RPC runtime hash independently matches that record's on-chain bytecode. Sourcify labels compilation correspondence `match`, not `exact_match`. This binds the checked code files, including FrxUSD2 and FrxUSD3; Zellic's report defines the scope of each file/diff. It does not demonstrate equality of all dependency files, compiler inputs, storage state or later remediation commits. [Zellic ecosystem report](https://github.com/FraxFinance/frax-solidity/blob/master/src/audits/frxUSD%20Ecosystem%20-%20Zellic%20Audit%20Report.pdf) · [Audited source revision](https://github.com/FraxFinance/frax-tokens/tree/f0f24fb59fb2ea234afc38e5bb45aeee54c76768)
- **Remediation.** Zellic July 7, 2025 reviewed FraxNet at d0e4ef06dda7aac4da3890f6e9a68d98fd4def82, including frxUSD, custodian, deposit and RWA coordinator code. Its owner-burn fix 59ba68bf has direct behavioral correspondence in the installed token's _update owner exception. This supports one deployed fix behavior, without proving commit ancestry. The February 2026 report additionally covers the freezer-array change. Current exact custodian/adapter audit and subsequent fix correspondence remain incomplete, including fee checks, reserve shuffling, bridge routing and circuit-breaker applicability. Historical and ecosystem scope do not establish that every named remediation is installed at every current route. [July report](https://github.com/FraxFinance/frax-solidity/blob/master/src/audits/Frax%20-%20Zellic%20Audit%20Report.pdf) · [February report](https://reports.zellic.io/publications/frax-usd-stablecoin/)
- **Tests.** Zellic documents forked upgrade and storage-layout checks for the audited frxUSD upgrade target and separately records execution for a subset of ecosystem tests. That is scoped auditor evidence at the review revision. Exact compiler-build reproduction and complete passing CI/fork results for the deployed proxy and all active modules remain unverified. [Zellic ecosystem report, sections 4.1–4.2](https://github.com/FraxFinance/frax-solidity/blob/master/src/audits/frxUSD%20Ecosystem%20-%20Zellic%20Audit%20Report.pdf)
- **Specs/proofs.** Frax publishes architecture, custodian and redemption documentation; Zellic gives a component threat model and test coverage annotations. No formal verification result or machine-checkable specification was tied to this exact installed token and active route set. Other Frax product proofs do not establish frxUSD coverage. [Frax design documentation](https://docs.frax.com/protocol/assets/frxusd/frxusd)
- **Bounty.** Frax's published direct program describes smart-contract code managing Frax/user value deployed by Frax deployers, with a headline cap of the lesser of 10% of potential impact or $10M. It excludes front-end/server bugs and treats slow arbitrage separately. This is category/deployer-based coverage. Exact address eligibility, coverage of third-party settlement and administrative-key events, and a funded payout commitment were not independently confirmed. [Frax bounty terms](https://docs.frax.finance/smart-contracts/bug-bounty)
## 6 · Issuer — 5.0

The frxUSD-specific terms dated November 19, 2025 identify **Frax Inc**, a Delaware corporation, as issuer and select Delaware law and courts, subject to separately agreed arbitration. Eligible holders can request **$1 of value per frxUSD**. Frax Inc chooses cash, eligible reserve assets, or both, and can apply fees, limits, queues, or suspension under the terms. Fiat access requires onboarding and identity checks. The terms express an intent for reserves to benefit holders collectively and rank ahead of general unsecured creditors in wind-down, subject to applicable law and actual custodian structures. Individual reserve title, enforceable priority, and funded settlement remain unverified. [frxUSD terms](https://frax.com/frxusd-terms)

FIP-432 delegated operating responsibilities to Frax Inc. FIP-441 approved an exclusive, perpetual, irrevocable issuance and IP license to Frax Inc. Operational oversight and the approved license have distinct scopes. The executed license and independent recovery opinion were not verified. The terms clarify holder rights and operating responsibilities. Current independent reserve assurance, signer accountability and actual recovery remain unresolved. [Frax governance](https://gov.frax.finance/)
## Who it's for

- Frax users seeking a tightly priced stablecoin backed primarily by tokenized Treasuries.
- Holders able to tolerate changing Ethereum market quotes and route-specific settlement conditions.
- Users comfortable receiving available reserve assets rather than guaranteed USDC on redemption.

## Who should avoid

- Anyone requiring a permissionless, uniform USDC redemption promise.
- Anyone unwilling to accept dominant exposure to WTGXX or other tokenized-fund dependencies.
- Holders requiring delayed administration for every balance-affecting action.
- Users relying on remote-chain liquidity or authority that has not been independently measured.

## What to watch

- **WTGXX concentration.** Its November 3 reserve share was 68.56%, versus 62.22% in the October 11 issuer snapshot.
- **Independent reserve coverage.** Beneficial-ownership evidence for the BitGo WTGXX account, eligible evidence for Erebor cash and complete remote OFT liabilities would close the main independent-reconciliation gaps. DeFiLlama claims full reserve verification; reproducible underlying off-chain evidence remains unavailable.
- **Reported coverage.** The November 27 issuer sheet shows 103.2130%; the separately clocked 100.9228% modeled comparison is not independent global coverage. Historical par and market-valued ratios have different bases.
- **Ethereum exit depth.** The November 27 50-bps quote bracket is $7.711m–$8.052m; 200 bps was not reached at $10m. Quotes and custodian inventory are not additive executable capacity.
- **New-minter admission, existing issuance, owner burn/freeze/pause and bridge events.** These have different authority paths and can matter without a proxy upgrade.
- **Remote-network authority.** New deployments should not inherit a clean assessment without a walk.
- **Reserve access.** Evidence of fund redemption eligibility, beneficial ownership, bank balances and recoverability would strengthen the reserve dependency assessment.

## Related

- [sfrxUSD](/reports/sfrxusd/) — the yield-bearing frxUSD vault

---

## Sources and review scope

- [DeFiLlama frxUSD reserve register](https://defillama.com/verified/frxusd), retained in the [immutable BM snapshot](https://todayindefi.github.io/backing-monitor/data/frxusd_evidence_snapshots/0f4730bbd9f0fd98eee873eb88741f5b98a35193a687a3b41f7a34b3171757cd.json). The figures use BM's producer-computed metrics, not a separate coverage calculation.
- Frax Facts at October 11, 2026, 16:03:47 UTC and backing-monitor's fixed-block reconciliation at Ethereum block 26,173,067 support the historical issuer table and token-quantity checks.
- Frax redemption/deployment documentation, the canonical peg series and Ethereum exit ladder through October 11, Zellic reviews and direct authority measurements support the remaining axes.

**Shared evidence clocks (UTC):** DeFiLlama source **2026-11-03T09:00:07Z**; position observations **2026-11-03T08:59:59Z–2026-11-03T09:00:21Z**; retrieval **2026-11-03T10:00:15.015411Z**. The separately attributed issuer record is **2026-11-03T08:43:35Z** and BM's independent verifier is **2026-11-03T09:07:59Z**. Different source clocks are not same-block audit discrepancies. The full rows, identities, quantities, source hashes and formulas remain in the immutable snapshot.

**Snapshot ID:** `sha256:0f4730bbd9f0fd98eee873eb88741f5b98a35193a687a3b41f7a34b3171757cd`. These dated figures stay fixed if the live producer advances or degrades. BM retains last-good with original clocks on missing/stale/rejected input, marks it degraded, and reports unavailable without a validated prior snapshot. No missing reading is represented as zero. The frozen figures do not advance with newer live observations.

Full verification remains **October 12, 2026**. The November 3 baseline covers third-party disclosure, concentration and valuation bases, not a current global reserve or settlement assurance opinion.

The November 27 targeted financial, issuer and Contract & Admin evidence does not renew the whole review. Issuer figures are dated **03:43:47 UTC**, retrieved **03:53:21 UTC**; verifier observations use Ethereum **04:08:23 UTC** and Fraxtal **04:08:31 UTC**, not the earlier **04:08:02 UTC** generation marker. Custodian inventory is dated **01:07:32 UTC**, quote batch and individual rungs retain their distinct clocks, and authority is dated **04:02:59 UTC**, retrieved **04:03:01 / 04:03:53 UTC**. The October authority walk used block **26,170,459 / October 11 16:39:23 UTC**. Historical observations keep their original dates and do not renew remote deployment grades.

The numeric baseline and original assessment/evidence version remain `frxusd-targeted-2026-11-24-v1`; targeted release version is `frxusd-production-refresh-2026-11-27-v1`. Scope is exact Ethereum frxUSD; the global sheet and native Fraxtal supply row are separately qualified comparisons, not a remote Contract & Admin assessment. sfrxUSD and legacy FRAX are distinct. [Current dashboard](https://tidresearch.com/dashboards/?asset=frxusd).

## Revision history

- **2026-11-27 — targeted Ethereum refresh.** Updated dated issuer/verifier comparisons, custodian inventory and secondary quotes, v3.0.1 controls, scoped audit/test/bounty correspondence and holder rights. Grades and October 12 full verification unchanged.

- **2026-11-24 — targeted refresh.** Added separately dated issuer-sheet, partial reserve-verification, redemption-probe and quote-ladder observations. Retained the frozen November 3 shared baseline, all axis scores and October 12 full verification.


- **2026-11-03 — Reserve disclosure.** Added the dated DeFiLlama register, separated par and market-valued coverage, and distinguished third-party verification claims from October independent measurements. Scores and full-verification date unchanged.

- **2026-10-12 — backing reconciliation added.** Recorded backing-monitor's independent match of public reserve quantities representing 98.15% of issuer-reported assets. Backing remains 6.5 because remote liabilities are incomplete, BitGo WTGXX beneficial ownership and Erebor cash remain unverified, and independent NAV coverage is limited.
- **2026-10-12 — whole-body refresh.** Replaced the revision-led report with a six-axis current-state assessment; refreshed peg, backing, supply, liquidity, network scope, audit coverage and authority evidence. Scores held.
- **2026-10-12 — reserve and audit claims corrected.** Replaced incompatible legacy reserve shares with the live 62.22% WTGXX / 21.32% USTB / 14.61% BUIDL / 1.85% cash composition, and retired the claim that no public third-party contract review existed.
- **2026-09-21 — authority path measured.** Established the 24-hour configured upgrade delay, two-hour floor and undelayed mint, freeze, pause and peer paths; scores held.

</div>
