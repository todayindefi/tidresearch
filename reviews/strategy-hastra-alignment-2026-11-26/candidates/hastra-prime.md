---
asset: Hastra PRIME
slug: hastra-prime
aliases:
- PRIME
- Hastra PRIME
- Staked wYLDS
chains:
- solana
- ethereum
category: vault-share
underlying_assets:
- wYLDS
- YLDS
assessment_type: light
companion_report: wylds
date: '2026-07-25'
last_verified: '2026-09-11'
last_revised: '2026-11-26'
featured: false
production: true
yield_bearing: true
axis_frame: six
volatility_score: 6.0
backing_score: 4.5
structural_score: 5.0
redemption_score: 6.0
underlying_score: 5.5
liquidity_score: 7.0
issuer_score: 6.5
overall_score: 4.5
live_dashboard_url: https://tidresearch.com/dashboards/?asset=hastra-prime
issuer: 'Hastra (operator: Signum Ltd.)'
---

<div class="[overflow-wrap:anywhere] [&_table]:block [&_table]:overflow-x-auto" data-hastra-figure-review="hastra-prime" data-source-update="hastra-prime-2026-11-26">

# Hastra PRIME — Risk Report

**Moderate-elevated risk · 4.5/10 · provisional**

Yield-bearing wYLDS staking share · Figure-operated private-credit facilities · Ethereum and Solana.

[Live backing, yield and liquidity dashboard](https://tidresearch.com/dashboards/?asset=hastra-prime)

## Summary

PRIME represents staked [wYLDS](/reports/wylds/) participation. Current Hastra documents describe HELOC lending exposure through Figure. The pooled backing definition includes certificates, deployed lender interests, receivables and recoveries; the position depends on credit performance, legal rights and operational settlement as well as the FCC certificate layer.

The **November 26, 2026, 00:49:43.680081 UTC** selected reconstruction reports **538.534M wYLDS supply** against **542.647M YLDS and receipt claims**, or **100.7639%**. **393.846M PRIME supply** is reported separately. This is wYLDS book-claim reconstruction, not PRIME coverage, FCC certificate assurance or available withdrawal cash. The pooled receipt mix includes **77.83% home-equity and 21.28% Automobile-labeled claims**; it does not establish PRIME’s allocation or independent loan quality.

## 1 · Stability — 6.0

PRIME accrues through its exchange rate rather than targeting a fixed $1 market price. The November 26 selected payload reports **393.846M PRIME** separately from wYLDS reconstruction. No new PRIME NAV or return is inferred from that supply. At the historical October 15 snapshot, Ethereum supply was **431.731M PRIME** and Solana supply **118.690M**. The reference NAV was **1.0646117 wYLDS**; Ethereum assets divided by shares independently reproduced **1.0646038** in the producer's reads. These are different valuation observations with a small reconciliation difference, not a guarantee of redeemability. [Dated measurements](/evidence/hastra-prime/refresh-2026-10-15.json)

The issuer rate of **5.659%** was collected at **03:00 UTC**. Trailing NAV accrual annualized to **6.129% over seven days** and **6.171% over 30 days**. The windows differ, and the NAV is issuer-administered. Hastra describes a utilization-driven pool rate less a 50-basis-point platform fee. The wYLDS help page uses conflicting monthly-claim and exchange-rate wording. No new accounting model is selected here; independently reconciled yield/settlement treatment is required, and income should not be double-counted across the two tokens. [Rate explanation](https://help.hastra.io/537c06bd5c2e82d398e0014be2ff02b2), [yield treatment](https://help.hastra.io/wylds/claim-your-yields)

NAV accrual is a reported valuation symptom rather than an independent credit-impairment test. Loan losses, valuation changes or weaker utilization can reduce returns; no minimum yield or permanent upward NAV path is established. Stability 6.0 is retained from the earlier assessment, not a freshly reconstructed market-history result.

## 2 · Backing — 4.5

The selected public export at **November 26 00:49:43.680081 UTC** reports **538.534M wYLDS supply**, **542.647M YLDS plus receipt claims**, and a producer-calculated **100.7639% wYLDS reconstruction ratio**. The receipt mix includes **77.83% home-equity** and **21.28% Automobile-labeled claims**. These labels and indexed book quantities do not independently establish borrower performance, recovery values or cash available to holders. PRIME supply of **393.846M** is a separate measurement and is not the denominator of this ratio. FCC certificate reserve assurance is another distinct perimeter. [Selected public backing export](https://tidresearch.com/dashboards/data/hastra_prime_backing.json)

The **latest-attempt clock, November 26 01:49:05.954812 UTC**, is separate from the selected payload clock. That later attempt is flagged stale, with PRIME market/NAV and data-quality failed legs; the accepted 00:49 payload remains the selected last-good observation. It does not make the selected balances an observation at that later time. Missing values remain unavailable, and a stale or last-good selection is not a fresh successful observation. [Latest attempt](https://tidresearch.com/dashboards/data/hastra_prime_backing_last_attempt.json)

### Historical October 15 reconstruction

The **October 15, 2026, 03:52:38 UTC** reserve reconstructed behind **680.683M wYLDS** is **$681.950M**, giving **100.18615% reported coverage** and a surplus of **$1.267M, or 18.61 basis points of wYLDS supply**. This ratio covers the wYLDS reserve layer. PRIME's staking-vault coverage, facility collateral and FCC's certificate reserve are separate obligations and denominators. The table retains the producer's historical pooled receipt labels, including Automobile and other receipts; November legal wording does not reassign those measurements to a new product mandate or establish current allocations. Exact mandate/attribution reconciliation remains outstanding.

| Component | Reconstructed claim / face value | Share of total backing |
|---|---:|---:|
| Home Equity pool receipt HEYLDS | $585.987M | 85.928% |
| Automobile pool receipt AUTOYLDS | $90.626M | 13.289% |
| SMB receipt | $337 | Less than 0.001% |
| Crypto-backed loan receipt | $0 | 0% |
| Direct YLDS, redeem vault plus sweep | $5.338M | 0.783% |

Receipt claims and direct YLDS reconcile to reported backing in the **03:52 UTC** snapshot. Zero crypto-backed receipt value is a measured zero in that snapshot. Broader underlying collateral weights are not inferred from it. Receipts use indexed underlying-equivalent accounting; a receipt-token count cannot universally be valued at a fixed 1:1 conversion. [Reserve observations](/evidence/hastra-prime/refresh-2026-10-15.json)

### Home Equity facility cushion

The independently retrieved Figure API at **04:54 UTC** reports **$403,802,790.94 debt against $424,377,735.26 pledged collateral**. The resulting cushion is **4.848% of reported collateral**, or **95.152% debt-to-collateral**. The earlier monitoring snapshot measured **4.834%**, reflecting a different retrieval time.

At the direct API reading, debt exceeds **95% of reported collateral by approximately $643,942**. This falls short of the cushion implied by the 95% advance reference, but remains below the separate **98% margin-call** and **100% liquidation** ratios. The smaller margin on the dominant backing exposure supports **Backing 4.5**. [Figure API response](/evidence/hastra-prime/figure-pools-2026-10-15.json)

The Home Equity pool includes HELOC, non-qualified HELOC, residential transition and DSCR collateral classes. Their relative dollar weights were not established because marker decimals remain unresolved. Its originator-reported statistics include **67.94% utilization**, weighted-average credit score **749.5** and CLTV **59.81%**. These describe Home Equity, not Automobile or the aggregate reserve. Property-level equity and the facility's advance cushion protect different obligations; they cannot be added together.

### Automobile exposure

Later sequential Provenance reads found Hastra's Automobile claim at approximately **91.496M underlying-equivalent YLDS**, or **45.59% of that pool's receipt claims**. This is ownership of the Automobile pool, not its share of the full wYLDS reserve. The pool held **32.298M shared idle YLDS**; that is not cash reserved solely for Hastra.

The Automobile review concerns non-prime consumer receivables and does not establish current loan-level performance or recoverability. Its approximately **13.00% gross-value cushion** incorporates a **91.57% collateral discount factor** before the **95% margin reference**. It is not 13% spare headroom above the lending rule. Later receipt and pool reads use different clocks from the reserve table. [Retained component measurements](/evidence/hastra-prime/refresh-2026-10-15.json)

Receipt accounting does not independently verify loan collections or realizable collateral value. The Home Equity advance-reference excess is an observed measurement, not proof of contractual default, failed margin enforcement or realized loss; interest accrual, timing and enforcement conventions need reconciliation. Restoration of the prior backing assessment requires sustained, reconciled compliance and an explanation of the excess. The thin reserve surplus, common Figure operator and unresolved collateral quality remain material.

## 3 · Liquidity & Exit — 7.0

The November 26 reserve reconstruction supplies no fresh executable exit ladder or settlement proof. The following market and queue measurements retain their October dates. Holders can sell PRIME on secondary markets or unstake into wYLDS and request conversion into USDC. The primary route requires operational fulfillment and YLDS realization; receipt ownership and a positive reserve ratio alone do not establish settlement capacity for a specific ticket.

The October 15 feed retains an **Ethereum PRIME→USDC inventory ceiling of $7.400M**, timestamped **03:24:25 UTC**, up **21.07% over seven days**. This is a ceiling on observed counter-token output, not $7.4M of low-slippage execution. It must not be added to Solana inventory as one executable exit.

The producer payload includes these quote estimates, which were not independently rerun in the October 15 assessment:

| Dollar notional offered | Estimated USDC received | All-in loss against notional |
|---|---:|---:|
| $100,000 | $99,978.02 | 2.20 basis points |
| $1,000,000 | $999,640.40 | 3.60 basis points |
| $5,000,000 | $4,995,097.51 | 9.80 basis points |
| $6,700,000 | $6,691,664.21 | 12.44 basis points |
| $9,500,000 | $7,399,796.95 | 22.11% |
| $14,000,000 | $7,399,796.95 | 47.14% |

Proceeds are the feed's dollar-notional estimates, excluding gas. Saturating output does not locate a size-responsive 2% crossing. The feed's inventory-to-market-cap percentage uses an old $457M denominator and is unsuitable as a current percentage. The same ceiling is approximately **1.263% of the October 15 indicative PRIME NAV value**, a separately stated denominator. [Quote and ceiling snapshot](/evidence/hastra-prime/refresh-2026-10-15.json)

### Primary redemption

The direct redeem vault holds approximately **$4.697M**, comprising **4.696M YLDS and $1,392 USDC**. Hastra's **03:48 UTC** PoR observation reports **827,398 wYLDS pending redemption** and **710,121 YLDS pending sale**. These are issuer-reported fields, not a chain-verified outstanding queue.

Persistent Solana request records have no fulfilled flag, request timestamp or status. Summing them cannot establish currently outstanding requests, so an independent queue-coverage multiple is **unavailable**. Low USDC inventory is also not settlement throughput: YLDS sales and subsequent fulfillment matter.

Liquidity & Exit 7.0 is carried from the September 12 secondary-market assessment. The legacy primary-redemption assessment was 6.0; the combined score has not been re-derived against the corrected queue evidence. Current estimates do not establish a new executable end-to-end ladder or a stress fill. Campaign-supported Ethereum inventory, Solana transfer-fee/read failures and operator-mediated settlement limit confidence. No current combined cross-chain depth or guaranteed redemption deadline is established.

## 4 · Dependencies — 5.5

PRIME passes through **Hastra → wYLDS receipt reserves → Figure-operated lending facilities**, with FCC-issued YLDS providing the settlement certificate layer. The Home Equity and Automobile pools broaden collateral classes but retain significant common operator, infrastructure and settlement dependence.

FCC's **June 30, 2026 unaudited interim filing** reported **$561.627M qualified assets against a $557.494M certificate reserve**, approximately **100.74% coverage**. Those certificate figures do not verify the current lending-pool claims, PRIME's staking ratio or the latest reserve mix. FCC's audited annual accounts and interim accounts have different assurance levels. [wYLDS assessment](/reports/wylds/)

Figure's broader loans-held-for-sale delinquency was **5.055% at June 30**, a historical issuer proxy rather than current Home Equity pool delinquency. No newer SEC filing was verified in this refresh. The October 6 ABS-15G securitization-proxy date is filing activity, not proof that these particular pledged loans turned over. [Figure assessment](/reports/figure/)

Lending integrations can value PRIME from an accrued exchange rate rather than an immediately executable sale price. A market discount can therefore coexist with a higher collateral mark; a genuine NAV loss can force liquidations into the same limited secondary inventory. Current integration limits and aggregate posted collateral were not remeasured.

Hastra relies on Figure infrastructure and a disclosed related-party/software relationship, including an inherited 50-basis-point royalty description. Contract continuity, reserve segregation and legal recovery remain unverified at the current pool level. Dependencies 5.5 is retained; adding an Automobile position does not establish an independent counterparty or eliminate the common settlement path.

## 5 · Contract & Admin — 5.0

The token stack spans Ethereum and Solana, while much of the reserve accounting and lending-pool control sits on Provenance. These are distinct authority surfaces.

Historical Ethereum analysis identified a **one-day TimelockController**. It constrains its EVM path, not every backing movement or Provenance contract migration. Earlier custody analysis found a shared account allowing one authorized party to act, alongside separate certificate forced-transfer permissions. An EOA-format or BaseAccount address establishes no on-chain signing quorum; it does not establish one human-held private key.

The later Automobile review records pool and receipt migrations at **block 34,047,022**. Code replacement is an exercised power on those components. Its current legal succession and deployed-code equivalence remain unresolved. These facts cannot be generalized into either a clean current audit for all pools or a claim that their migration authority has never been used.

Hastra publishes code-audit listings. Those listings and the September 23 terms' multisignature/continuity assertions do not establish current deployed-code correspondence, remediation, signer independence or continuity. Documentary statements cannot replace the older authority measurements, and current contradictions require a separate security review.

Provenance custody, marker seizure authority and contract replacement are separate powers; the Ethereum delay cannot be treated as protection for all three. YLDS transfers are permissioned to approved accounts, which constrains destinations but does not guarantee recovery after a control failure. No fresh recursive authority walk, current audit parity or bug-bounty scope was established. Contract & Admin 5.0 is retained with these verification limits.

## 6 · Issuer — 6.5

The [Hastra terms](https://hastra.io/terms), displaying **September 23, 2026** and reviewed **November 4**, identify **Signum Ltd. in the British Virgin Islands** and disclosed parent **Provenance Cayman Foundation**. Section 2E describes user-initiated minting rather than issuance in Signum's name, while imposing express obligations on Signum. Figure group, FCC, Signum and the Foundation are distinct roles, not interchangeable issuers or guarantors. Product authorization and corporate control remain independently unverified.

Section 2E recognizes **continuing proportionate proprietary interests in pooled backing**, transferring with the token, and describes exclusion from Signum's creditor estate. It imposes specified recordkeeping and restoration duties for breach, unauthorized dealing or misconduct. These are meaningful documentary holder rights, not a general credit-loss guarantee. Actual segregation, validity, holder standing and insolvency enforcement remain unresolved.

The terms combine broad no-recourse language and a **USD100 liability limit** with Section 2E carveouts. Their interaction and mandatory-law limits require interpretation; neither an unlimited guarantee nor absence of rights can be inferred. Exact lender/account records, applicable pool schedules, trust/agency recognition and collateral perfection/priority remain essential. BVI law/court provisions do not independently establish that those rights can be enforced against every downstream asset.

The retained **Issuer 6.5 is provisional pending Hastra holder-rights and assurance reassessment**. FCC registration and financial audits support the FCC disclosure layer; they do not validate Hastra liabilities or credit recoveries. Equal Hastra marks reflect shared operator and legal-rights gaps rather than mandatory inheritance or a proven FCC guarantee.

[Figure's general terms dated November 2](https://www.figuremarkets.com/disclosures/Democratized_Prime_General_Terms_and_Conditions/) distinguish **Auction and Smart Contract regimes**. Auction lender/agent rights cannot automatically be assigned to Hastra. The [Smart Contract Addendum](https://www.figuremarkets.com/disclosures/Democratized_Prime_Smart_Contract_Pool_Addendum/) excludes **HELOC+, Auto and separately documented pools**. Applicable schedules, executed lender/borrower records and agent/trust acknowledgments determine the contractual chain. The documents disclaim guarantees of collateral validity, perfection, priority and sufficiency.

The [FCC prospectus](https://cdn.figure.com/docs/markets/fcc-prospectus.pdf), **April 24 with an August 6 supplement** in the reviewed copy, describes **unsecured FCC debt** and no security interest in any specific asset. Certificates depend on **transfer-agent records**; possession of Hastra wallet tokens does not establish direct FCC record-holder status. Incorporated KPMG FCC financial-statement audits do not cover Hastra wrapper liabilities, pooled lender rights or HELOC performance. Latest filing completeness remains unestablished.

## What to watch

- Home Equity debt versus collateral, including advance-reference compliance and the distinct margin-call/liquidation thresholds.
- Receipt composition and independently reconciled borrower performance for each pool; Home Equity statistics do not describe Automobile.
- PRIME NAV and its valuation basis separately from wYLDS coverage and FCC's certificate reserve.
- Actual redemption processing and pending-request reconciliation, rather than sums of persistent request records.
- Executable quotes at the intended size, incentive durability and independently verified Solana exits.
- Deployed pool migrations, current audit coverage, custody controls and contractual recovery rights.


## Sources, scores and review scope

- [Hastra September 23 terms](https://hastra.io/terms)
- [wYLDS help and accounting descriptions](https://help.hastra.io/wylds/what-is-wylds)
- [PRIME product help](https://help.hastra.io/prime/what-is-prime-(staked-wylds))
- [Figure November 2 general terms](https://www.figuremarkets.com/disclosures/Democratized_Prime_General_Terms_and_Conditions/)
- [Figure November 2 Smart Contract Addendum](https://www.figuremarkets.com/disclosures/Democratized_Prime_Smart_Contract_Pool_Addendum/)
- [FCC prospectus and August 6 supplement](https://cdn.figure.com/docs/markets/fcc-prospectus.pdf)

**November 26, 2026** is a bounded public reconstruction revision using BM release **61d0b21191**; the issuer documentary review remains **November 4, 2026**. The original local assessment date **2026-07-25** and whole-report last_verified **2026-09-11** remain unchanged. Financial, credit, security and exit observations retain their cited filing/measurement dates. No new allocation weights, loan-loss estimate, live authority or executable exit result is inferred. Latest filing completeness is not established.

Hastra's missing mapped governance coverage/no identified official token-voting venue is a coverage gap, not proof of no governance or an incident-free history. Code-audit listings and contractual continuity assertions are documentary evidence, not current deployed-control assurance. The wYLDS help's monthly-claim versus exchange-rate wording remains for producer reconciliation; no new accounting model was selected.

The retained October 15 clocks are separate: reserve **03:52:38 UTC**, pending figures **03:48 UTC**, issuer rate **03:00 UTC**, Ethereum inventory ceiling **03:24:25 UTC**, direct Figure API **04:54 UTC**; later Automobile reads retain their own timestamps. They are not one pinned multichain balance sheet. Liquidity7.0 remains a carried secondary-assessment mark; a full combined primary/secondary re-derivation is still pending.

Issuer **6.5** and Overall **4.5** are provisional pending Hastra holder-rights/assurance and the relevant financial review. Overall4.5 is below the six-axis mean of **5.75**.

## Revision history

- **2026-11-26:** Added dated wYLDS reconstruction, separate PRIME supply and selected/latest-attempt clocks. Grades, original verification date and liquidity/control limits retained.

- **2026-11-04:** Documentary roles, proprietary rights, backing perimeter, assurance and pool-regime scope clarified; numeric grades and older whole-verification clocks retained.
- **2026-10-15:** Scoped PRIME/wYLDS pooled backing and facility observations, where cited.
- **2026-09:** Dated token/control or financial-counterparty review retained within its original scope.

</div>
