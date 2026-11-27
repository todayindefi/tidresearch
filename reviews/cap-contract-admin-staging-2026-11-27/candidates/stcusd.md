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
asset: stcUSD
slug: stcusd
aliases:
- Cap stcUSD
- staked Cap cUSD
category: vault-share
underlying_assets:
- cUSD
yield_bearing: true
token_address: '0x88887bE419578051FF9F4eb6C858A951921D8888'
companion_report: cusd
assessment_version: stcusd-contract-admin-targeted-2026-11-27-v1
volatility_score: 5.5
liquidity_score: 4.0
structural_score: 5.5
redemption_score: 5.0
overall_score: 4.5
axis_exemptions:
- axis: Backing
  reason: No independent historical backing grade released; cUSD reserve context is
    not a new stcUSD backing score.
- axis: Dependencies
  reason: Underlying cUSD risk is described without inheriting its numeric grades.
issuer_score: 4.0
---

<div class="[overflow-wrap:anywhere] [&_table]:block [&_table]:max-w-full [&_table]:overflow-x-auto" data-cap-pair-report="stcusd" data-native-funding-sha256="214d7c9e728c65500541cadde7620f355f85b3cb84ed409754942bc930bbaca0" data-cap-assessment="stcusd-contract-admin-targeted-2026-11-27-v1" data-contract-admin-sha256="0c133ec631226569aea545889430716c518e5e4b336f1050784410e132804476">

# stcUSD — Risk Report

**Provisional risk assessment · 4.5/10 · higher is safer**

Cap cUSD-denominated yield receipt · exact Ethereum share, separate from cUSD.

[Underlying cUSD report](/reports/cusd/) · [Shared Cap accounting dashboard](https://tidresearch.com/dashboards/?asset=cusd)

## Summary

stcUSD is a share claim denominated in [cUSD](/reports/cusd/). Its accounting conversion can accrue while cUSD’s credit risk, reserve liquidity and accessible cash exits remain separate questions. One share is not a promise of one dollar, and a preview is not a successful holder withdrawal.

The public **November 26 01:47:35 UTC** book records **53.881985M cUSD in assets** and **49.321211M shares**, or **1.092470853 cUSD per share**. A separate later Ethereum preview quoted cUSD proceeds; it did not test the subsequent cash conversion.

## 1 · Volatility — 5.5

stcUSD’s reference is its cUSD-denominated share conversion rather than a fixed $1 market price. The selected book’s **1.092470853 cUSD per share** is an accounting ratio, not independently verified dollar proceeds, a measured secondary price or a promise that future NAV only increases.

Credit impairment, an underlying cUSD discount and constrained withdrawals can affect the holder’s realized value even while the conversion ratio accrues. No new market-return history or independently measured share-price distribution was established.

## 2 · Liquidity — 4.0

A holder can seek a secondary sale or follow share redemption into cUSD and then a separate cash exit. There is no independently sized current USD execution ladder for either complete route. cUSD’s **$8.217724M idle-or-available accounting estimate** cannot be assigned as stcUSD withdrawal capacity.

Holder eligibility, accessible reserves, fees, timing and operator repayment can constrain realization. A favorable accounting quote does not establish market depth, funded native settlement or a subsequent cUSD-to-USDC PSM fill.

The dated **Kyber protocol-conversion indications** show native stcUSD inputs converted through ERC-4626 into cUSD and then Cap conversion. Values are **USDC before gas**, rather than independently verified secondary proceeds.

| stcUSD shares in | Indicative USDC out | Provider clock, November 26 UTC |
|---:|---:|---|
| 1,000 | 1,092.546375 | 15:14:39 |
| 10,000 | 10,925.463341 | 15:14:40 |
| 100,000 | 109,254.637520 | 15:14:41 |

The provider clocks **15:14:39–44 UTC** lead the local request/receipt window **15:14:14–20 UTC** by roughly **25 seconds**. They are separate from the native block and Cap book clocks. No transaction build, minimum output, recipient settlement or funded end-to-end cash exit was verified. A direct independent stcUSD secondary ladder remains unverified. The separate cUSD secondary quotations in the [cUSD report](/reports/cusd/) are not direct stcUSD sale proceeds and cannot be substituted for a measured share exit.

### Dated native funding and exact second leg

At **Ethereum block 26,503,082, November 27 00:52:59 UTC**, direct custody was **59,318.407647 USDC**. Yearn’s **maxWithdraw for the Cap contract was 8,538,126.632479 USDC**; their sum was **8,597,445.040126 USDC**. Reserve getters showed **54,891,293.463918 USDC supplied** and **46,293,848.656291 USDC borrowed**, leaving **8,597,445.040127 USDC**, one USDC base unit above the custody-plus-Yearn limit. The Yearn claim is already in the reserve book: borrower debt, cash, the claim and its withdrawal limit are overlapping funding measures, not separate reserves to add together.

MaxWithdraw is a getter bound at this pin, not proceeds from a completed unwind. The dated native reads do not replace the older reserve book or independently timed secondary quotations.

At the same pin, **100,000 stcUSD shares** previewed **109,261.030553957030061063 cUSD**. Passing that exact output to the cUSD burn getter returned **109,260.473222 USDC**, with zero explicit fee for the read caller. This requires **49,942.065575 USDC beyond direct cash**.

These are two independent read-only previews, not an executed composed redemption. Holder eligibility and limits, actual share redemption, Yearn withdrawal, holder-specific fees and final USDC settlement remain unverified. The same cash and strategy funding back the cUSD and stcUSD illustrations; their capacities cannot be added across routes. The standalone stcUSD authority gaps remain unresolved. [Pinned Ethereum block](https://etherscan.io/block/26503082).

## 3 · Contract & Admin — 5.5

stcUSD’s examined share implementation matches deployed runtime **including metadata**. Its ERC-4626 paths check the holder’s share balance and delegated allowance. The matched implementation shows **no share-specific pause, cooldown, exit queue or blacklist**; that does not remove the underlying cUSD controls or its cash-funding dependencies.

Share upgrades are bound to the **shared 24-hour minimum timelock**, with an operations Safe configured **3-of-5** at the control pin. Complete role membership and signer independence remain unverified. Separately, the implementation’s **86,400-second reward vesting window is not a withdrawal cooldown**. The same duration describes different mechanisms.

Cap’s access-control documentation describes a one-day minimum delay for critical administrative operations and separate operational/emergency permissions. The bound upgrade roles corroborate that delayed path; the delay is not a universal wait for every privileged action. Complete role membership and signer independence remain unverified. [Access controls](https://docs.cap.app/concepts/access-controls.md).

The reward-notification guard corresponds to **Trail of Bits TOB-CAP-4**. This specific fix and runtime match do not establish complete fix correspondence, every upgrade/admin path or exact share bounty eligibility. Published tests and specifications cover relevant paths; successful deployed-build test runs and formal proofs remain unverified. [Audit index](https://docs.cap.app/resources/audits.md) · [Trail of Bits fix review](https://github.com/cap-labs-dev/cap-audits/blob/main/2025-05-15-TrailOfBits.pdf) · [Bounty terms](https://audits.sherlock.xyz/bug-bounties/114).

The earlier **3,820.685311 cUSD** custody excess remains unattributed at its own clock. Share-level code assurance does not verify that difference, holder-specific capacity, a funded share redemption or downstream USDC settlement.

## 4 · Redemption — 5.0

At the independent later Ethereum block **26,499,639**, the read identified cUSD as the accounting asset and reported **53.785M cUSD in assets** and **49.229M shares**. At that pin, **previewRedeem quoted 109,254.043 cUSD for 100,000 stcUSD shares**. These later balances must not be mixed with the producer book’s earlier share denominator.

The preview pays **cUSD, not USDC**. It does not establish holder eligibility, a funded native transaction, final settlement or the subsequent PSM/secondary cash leg. The share preview therefore cannot establish an unconditional dollar redemption, and current end-to-end capacity remains unknown.

In the **published StakedCap/ERC-4626 model**, `maxRedeem` is the holder’s share balance and `maxWithdraw` converts that balance into cUSD with rounding down. A caller acting for another holder needs share approval. The later runtime match supports these balance and delegated-allowance checks. Numeric limits for a particular holder remain unmeasured, and no holder address was queried. The model does not establish funded delivery or the later USDC cash leg. [Share mechanics](https://docs.cap.app/overview/protocol-overview/stcusd-mechanics.md)

## Backing and dependencies — not separately scored

The exit chain is stcUSD share accounting → cUSD → reserve availability and borrower repayment → PSM or secondary cash conversion. The selected cUSD book marks its reserves as USDC and includes substantial operator borrowing. stcUSD inherits that exposure; it does not create a separate independently recoverable reserve. Neither cUSD’s marked coverage nor its numeric component grades are automatically assigned to stcUSD. At the separate native pin, physical cUSD custody exceeded reported share assets by **3,820.685311 cUSD**, with no verified attribution. That difference is not an additional reserve or a change to the system liability denominator. Accounting availability in the underlying Cap book also overlaps economically with the fractional-reserve position; neither establishes direct cash.

## 5 · Issuer — 4.0

stcUSD has identifiable interface accountability, published access terms and a defined on-chain share claim into cUSD. Those features support issuer accountability without making the receipt a direct dollar claim or assuring a subsequent USDC exit. [Share mechanics](https://docs.cap.app/overview/protocol-overview/stcusd-mechanics.md) · [Platform terms](https://docs.cap.app/resources/terms-and-conditions/platform-terms-of-use.md)

Cap’s bilateral credit and guarantee arrangements support the upstream system, but direct holder rights remain unresolved. No verified share-level payout obligor, reserve beneficiary status or insolvency priority was established. These limits constrain stcUSD holder protection separately from the cUSD claim. The **November 26, 2026 Issuer assessment is 4.0/10**, pricing accountability and enforceability. Funded cash access and admin powers remain separate questions; neither is established by this issuer judgment.

Reassess on executed holder, guarantee or reserve documents identifying the enforceable counterparty, beneficiary and ranking, or a material access or conduct change. The earlier November 4 cUSD documentary observation retains its own date and is not a separate stcUSD payout guarantee.

## Source clocks and assessment scope

The selected public producer snapshot is **November 26, 2026, 01:47:35 UTC**, Ethereum block **26,496,179**. Its book figures are dated observations, not a live liquidity or solvency clearance. The source is a multicomponent accounting reconstruction; each underlying read can have its own clock. Any later live feed observation must retain its own time and cannot silently replace these figures.

The last full verification is **August 24, 2026** for each report. **November 26** is the bounded financial and staging revision; The **November 26 stcUSD Issuer 4.0 assessment** is a separate bounded judgment; **November 4** remains the earlier cUSD documentary clock. The historical light-rubric components and overall remain provisional. Unassessed axes are unscored, and historical components have not been relabeled as new six-axis judgments. The bounded control and code correspondences below do not establish complete recursive signer independence, full installed-build assurance or funded holder settlement. This assessment covers only the exact Ethereum contracts, with no other-chain update.

- [Selected Cap family public producer](https://tidresearch.com/dashboards/data/cap_family.json)
- [Public producer block 26,496,179](https://etherscan.io/block/26496179)
- [Independent later preview block 26,499,639](https://etherscan.io/block/26499639)
- [Cap documentation](https://docs.cap.app/llms-full.txt)

The Contract & Admin judgment uses the separately dated control evidence. The control reads use **Ethereum block 26,500,197, November 26 15:13:47 UTC**. The original block response arrived before its native timestamp; the same block was rechecked at **15:19:15 UTC**. This timing limitation is retained, rather than treating the first response as an independently synchronized clock. The later funding pin is separate.

The native funding reads use **November 27 00:52:59 UTC / block 26,503,082**, hash `0x855346eaf21070c7b282f9089316f8cb7d72f06ce5f604cefd5fa0a793790ed9`, independently checked with 12 public pin/getter reads and a block-hash recheck. No state-changing call or holder simulation was performed. This funding observation does not refresh the August 24 full assessment; the separate Contract & Admin evidence has its own pin.

## Revision history

- **2026-11-27 — scoped Contract & Admin assessment:** Added the authored control score and dated code/audit/test/bounty rationale. Overall, issuer, financial source clocks and August 24 full date retained.

### Historical Structural component

The earlier light-rubric **Structural 4.5** is historical only. It described the receipt’s cUSD accounting and holder-access dependencies; it is not the current Contract & Admin score, which is 5.5.

- **2026-11-27 — dated native funding:** Added same-pin custody/Yearn accounting and read-only preview bounds, with holder and settlement limits. Prior book, market ladders, grades and full date retained.

- **2026-11-26 — bounded exit/model evidence:** Added indicative protocol-conversion quotes and published holder-limit semantics, preserving open deployed caps, funding, controls and independent secondary depth.

- **2026-11-26 — issuer assessment:** Added exact Ethereum stcUSD Issuer 4.0, distinct from cUSD and current cash/admin assurance. Overall4.5 and August24full date unchanged.

- **2026-11-26:** First TID Research staging page using the released older public snapshot and separate later stcUSD preview. Historical scores and August 24 full-verification date retained; staging only.

</div>
