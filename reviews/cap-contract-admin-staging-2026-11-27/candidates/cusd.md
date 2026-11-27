---
chains:
- ethereum
assessment_type: light
date: '2026-08-24'
last_verified: '2026-08-24'
last_revised: '2026-11-27'
score_status: provisional
verification_scope: bounded
assessment_status: in_progress
published: true
production: false
featured: false
issuer: Cap
selected_evidence_sha256: 6f4ac9835bf18da332b022eafb7b1208b3f38964efe9259454c2ee2f26bc506a
evidence_version: cap-public-2026-11-26T014735Z-block26496179-v1
audience: retail
asset: cUSD
slug: cusd
aliases:
- Cap cUSD
- cUSD Cap
category: stablecoin
underlying_assets:
- USDC
- Operator loan receivables
yield_bearing: false
token_address: '0xcccc62962d17b8914c62d74ffb843d73b2a3cccc'
companion_report: stcusd
assessment_version: cusd-contract-admin-targeted-2026-11-27-v1
peg_mechanism_score: 6.0
backing_score: 5.5
liquidity_score: 4.5
issuer_score: 5.0
overall_score: 5.0
live_dashboard_url: https://tidresearch.com/dashboards/?asset=cusd
axis_exemptions:
- axis: Dependencies
  reason: No separate historical component grade released; qualitative dependency
    discussion only.
structural_score: 4.5
---

<div class="[overflow-wrap:anywhere] [&_table]:block [&_table]:max-w-full [&_table]:overflow-x-auto" data-cap-pair-report="cusd" data-native-funding-sha256="214d7c9e728c65500541cadde7620f355f85b3cb84ed409754942bc930bbaca0" data-cap-assessment="cusd-contract-admin-targeted-2026-11-27-v1" data-contract-admin-sha256="0c133ec631226569aea545889430716c518e5e4b336f1050784410e132804476">

# cUSD — Risk Report

**Provisional risk assessment · 5.0/10 · higher is safer**

Cap dollar-referenced token · Ethereum · USDC reserve book and operator-credit exposure.

[Shared Cap accounting dashboard](https://tidresearch.com/dashboards/?asset=cusd)

## Summary

cUSD is Cap’s dollar-referenced token. Its reserve book includes USDC lent to operators, so marked backing and cash available for a holder exit are different measurements. [stcUSD](/reports/stcusd/) adds a yield-share accounting layer to the same underlying credit and liquidity risks.

At **November 26 01:47:35 UTC**, the public Ethereum book reports **55.106049M cUSD supply** against **$55.094981M marked backing**, or **99.979914% marked coverage**. This small book shortfall is not an independently established realized loss or a test of holder settlement.

## 1 · Peg Mechanism — 6.0

The dollar reference depends on the reserve book and accessible conversion routes. Reserve redemption and market arbitrage can support the reference when holders can obtain and realize the backing. Neither the target nor a marked reserve ratio promises an executable $1 exit.

The selected producer’s indicative **$1.00133** came from thin price sources and was **gated for peg signaling**. The identified pool showed about **$2,323 displayed liquidity** and **zero reported 24-hour volume**. That inventory is not sized sale output. Repeated producer report marks without individual market-observation clocks do not establish a qualified peg history. It does not establish a clean current peg distribution or measured secondary depth. No funded PSM execution was established in this refresh.

## 2 · Backing — 5.5

The public snapshot marks the reserve mix as **100% USDC**, while its accounting includes operator loans rather than only unencumbered stablecoins sitting idle. It reports **$46.877256M borrowing**, **85.0844% maximum utilization**, and **1.0968 minimum material operator health**. The dated August utilization reference was **70.47%**; it is a historical comparison, not another current reserve balance.

The **99.979914% marked coverage** compares **$55.094981M book backing** with **55.106049M cUSD supply**. Oracle marks, claim accounting and recoverability are different questions. USDC concentration and dependence on operator repayment remain material. Modeled restaking collateral or a positive operator-health reading does not independently establish realized recovery, liquidator capacity or extra cash available to tokenholders.

## 3 · Liquidity — 4.5

A holder needs either an accessible primary conversion or a sufficiently liquid secondary sale. The public book’s **$8.217724M idle-or-available estimate** is an accounting indication. It is not a size-tested PSM fill, funded capacity reserved for a particular holder or proof that loans can be repaid on demand. Accounting availability and the reported fractional-reserve position overlap economically; adding or subtracting them does not reconcile custody cash or funded withdrawal capacity.

The **November 26 indicative Kyber quotes** return the following **USDC before gas** for native cUSD inputs. These routes use **Cap protocol conversion**, not an independently verified secondary sale.

| cUSD units in | Indicative USDC out | Provider clock, November 26 UTC |
|---:|---:|---|
| 1,000 | 999.994899 | 15:14:42 |
| 10,000 | 9,999.948990 | 15:14:43 |
| 100,000 | 99,999.489908 | 15:14:44 |

Provider clocks **15:14:39–44 UTC** lead the local request/receipt window **15:14:14–20 UTC** by roughly **25 seconds**. These observations do not replace the reserve book’s clock. No transaction build, minimum output, recipient settlement or funded conversion was verified. Two independently routed secondary indications are shown separately below; executed liquidity and the remaining size rung remain unverified.

### Independent secondary quotations

A later bounded KyberSwap check **excluded Cap and ERC-4626 sources and RFQ routes**. Returned direct-pool splits used **DODO-DPP and Uniswap V4**, separating these indications from the protocol-conversion ladder above.

| cUSD units in | Indicative USDC before gas | Provider UTC, November 26 | Local receipt UTC |
|---:|---:|---|---|
| 1,000 | 615.373190 | 15:21:22 | 15:20:57.680220 |
| 10,000 | 2,134.872523 | 15:22:14 | 15:21:50.045699 |
| 100,000 | Unmeasured | — | — |

The **100,000 cUSD** rung was outside the remaining request budget; it is not a failed quote or zero proceeds. These two measured sizes show materially worse quoted proceeds than the separately timed Cap conversion ladder. Provider and local receipt clocks remain distinct. Pool and hook execution, eligibility, minimum output, gas and USDC settlement remain unverified. These are indicative native-unit quotations, not a qualified peg series, funded capacity or a new grade. [Route specification](https://docs.kyberswap.com/developer-guide/aggregator-api/aggregator-api-specification/evm-swaps.md)

### Dated native funding and redemption previews

At **Ethereum block 26,503,082, November 27 00:52:59 UTC**, direct custody was **59,318.407647 USDC**. Yearn’s **maxWithdraw for the Cap contract was 8,538,126.632479 USDC**; their sum was **8,597,445.040126 USDC**. Reserve getters showed **54,891,293.463918 USDC supplied** and **46,293,848.656291 USDC borrowed**, leaving **8,597,445.040127 USDC**, one USDC base unit above the custody-plus-Yearn limit. The Yearn claim is already in the reserve book: borrower debt, cash, the claim and its withdrawal limit are overlapping funding measures, not separate reserves to add together.

MaxWithdraw is a getter bound at this pin, not proceeds from a completed unwind. The dated native reads do not replace the older reserve book or independently timed secondary quotations.

| Native cUSD in | USDC burn preview | USDC proportional redemption preview |
|---:|---:|---:|
| 10,000 | 9,999.948990 | 9,999.949085 |
| 100,000 | 99,999.489908 | 99,999.490855 |

The **10k burn fits within measured direct cash**. The **100k burn needs 40,681.082261 USDC beyond direct inventory**. Explicit fee getters returned zero for the read caller only; holder-specific fees, eligibility, Yearn realization and final USDC settlement remain unverified. These are read-only previews, not funded holder simulations or executed capacity. [Pinned Ethereum block](https://etherscan.io/block/26503082).

The current evidence establishes neither completed funded PSM settlement nor executed secondary depth or a complete sized USD ladder. Eligibility, fees, available reserves, operator repayment and final settlement can constrain the primary route. Thin price observations do not establish net proceeds at the intended size. The historical liquidity mark remains provisional with both exit legs unresolved.

## 4 · Contract & Admin — 4.5

cUSD’s upgrades and selected parameter changes use a **shared 24-hour minimum timelock**. The operations Safe was configured **3-of-5** at the control pin. Direct global and asset-level pauses and direct operations over selected reserve settings remain available, so holders do not have one day to react to every intervention.

Cap’s access-control documentation describes a one-day minimum delay for critical administrative operations and separate operational/emergency permissions. The bound upgrade roles corroborate that delayed path; the delay is not a universal wait for every privileged action. Complete role membership and signer independence remain unverified. [Access controls](https://docs.cap.app/concepts/access-controls.md).

Selected executable bytes match the examined deployment excluding metadata, but the linked **MinterLogic remains unbound**. Specific Trail of Bits remediation matches support the assessment; they do not establish complete deployment, upgrade/admin-path or external-strategy coverage. Sherlock lists core files, while exact proxy and external strategy eligibility remain unconfirmed. Published tests and specifications cover relevant paths, but successful deployed-build test runs and formal proofs remain unverified. [Audit index](https://docs.cap.app/resources/audits.md) · [Trail of Bits fix review](https://github.com/cap-labs-dev/cap-audits/blob/main/2025-05-15-TrailOfBits.pdf) · [Bounty terms](https://audits.sherlock.xyz/bug-bounties/114).

The pinned basket fee read zero, while single-asset burns use an oracle and fee schedule. These control observations are separate from the later funding getters and do not establish funded execution or universal zero holder fees.

## 5 · Issuer — 5.0

The released **November 4 documentary review** describes a disclosed **Panama interface operator**. That operator’s role does not establish a tokenholder payout guarantee. Optional borrower or underwriter agreements and shared-security arrangements leave direct holder recourse and unconditional liquidity unverified. A current signed product-wide reserve opinion was not established. [Cap documentation](https://docs.cap.app/llms-full.txt)

This issuer observation concerns documentation and roles; it is not a new financial or deployed-security review. Contractual promises, enforceability against individual counterparties and actual cash realization remain separate questions.

## Dependencies — not separately scored

The relevant chain is cUSD reserve accounting → USDC and operator borrowing → repayment or collateral realization → holder conversion. Borrower recoveries and reserve liquidity can weaken together. The selected book has **15 material operators** with at least **$10,000 debt** within a **44-operator book**. These aggregate operator rows do not establish independently realizable collateral. Reported shared-security coverage belongs to the operator-debt perimeter and is not an addend to the reserve. Realization depends on collateral marks and availability, enforceable recourse, liquidation or slashing mechanics, and time. Restaking-related collateral is a contingent recovery layer, not an independently verified additional cash reserve. No numeric grade is assigned to stcUSD, lending integrations or other wrappers by this report.

## Source clocks and assessment scope

The selected public producer snapshot is **November 26, 2026, 01:47:35 UTC**, Ethereum block **26,496,179**. Its book figures are dated observations, not a live liquidity or solvency clearance. The source is a multicomponent accounting reconstruction; each underlying read can have its own clock. Any later live feed observation must retain its own time and cannot silently replace these figures.

The last full verification is **August 24, 2026** for each report. **November 26** is the bounded financial and staging revision; **November 4** applies only to the released issuer documentation. Historical light-rubric scores remain provisional. Unassessed axes are unscored, and historical components have not been relabeled as new six-axis judgments. The bounded control and code correspondences below do not establish complete recursive signer independence, full installed-build assurance or funded holder settlement. This assessment covers only the exact Ethereum contracts, with no other-chain update.

- [Selected Cap family public producer](https://tidresearch.com/dashboards/data/cap_family.json)
- [Public producer block 26,496,179](https://etherscan.io/block/26496179)
- [Independent later preview block 26,499,639](https://etherscan.io/block/26499639)
- [Cap documentation](https://docs.cap.app/llms-full.txt)

The Contract & Admin judgment uses the separately dated control evidence. The control reads use **Ethereum block 26,500,197, November 26 15:13:47 UTC**. The original block response arrived before its native timestamp; the same block was rechecked at **15:19:15 UTC**. This timing limitation is retained, rather than treating the first response as an independently synchronized clock. The later funding pin is separate.

The native funding reads use **November 27 00:52:59 UTC / block 26,503,082**, hash `0x855346eaf21070c7b282f9089316f8cb7d72f06ce5f604cefd5fa0a793790ed9`, independently checked with 12 public pin/getter reads and a block-hash recheck. No state-changing call or holder simulation was performed. This funding observation does not refresh the August 24 full assessment; the separate Contract & Admin evidence has its own pin.

## Revision history

- **2026-11-27 — scoped Contract & Admin assessment:** Added the authored control score and dated code/audit/test/bounty rationale. Overall, issuer, financial source clocks and August 24 full date retained.

- **2026-11-27 — dated native funding:** Added same-pin custody/Yearn accounting and read-only preview bounds, with holder and settlement limits. Prior book, market ladders, grades and full date retained.

- **2026-11-26 — bounded exit and recovery evidence:** Added dated protocol-conversion indications, clock discrepancy, book/cash overlap and operator-risk boundaries. Grades, full date and selected public book unchanged.

- **2026-11-26:** First TID Research staging page using the released older public snapshot and separate later stcUSD preview. Historical scores and August 24 full-verification date retained; staging only.

</div>
