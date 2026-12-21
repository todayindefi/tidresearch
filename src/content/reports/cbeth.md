---
asset: cbETH
slug: cbeth
aliases: ["Coinbase Wrapped Staked ETH", "Coinbase Staked ETH"]
chains: ["eth", "base"]
category: wrapped-token
underlying_assets: ["ETH"]
issuer: Coinbase
assessment_type: light
axis_frame: six
date: "2026-11-25"
last_verified: "2026-05-26"
last_revised: "2026-11-25"
score_assessed: "2026-11-25"
score_status: provisional
production: true
yield_bearing: true
denomination: ETH
volatility_score: 7.5
liquidity_score: 6.5
structural_score: 5.5
redemption_score: 5.0
overall_score: 6.0
chain_overrides:
  base:
    structural_score: 5.0
    overall_score: 6.0
axis_exemptions:
  - axis: "2 Backing"
    reason: "No separate backing score was authored in the released assessment."
  - axis: "4 Dependencies"
    reason: "No separate dependency score was authored in the released assessment."
  - axis: "6 Issuer"
    reason: "No separate issuer score was authored in the released assessment."
assessment_version: cbeth-targeted-2026-11-25-v3
evidence_version: sha256:514451d0443d90414a65fb6b3672c6aceb382bce6a2af587dae421db8b693acd
assessment_scope: "Ethereum canonical cbETH and Base bridged cbETH only; both provisional. Four-score source assessment retained, without additional numeric ratings."
---

<div class="[overflow-wrap:anywhere] [&_table]:block [&_table]:overflow-x-auto [&_th]:min-w-[8rem] [&_td]:min-w-[8rem]" data-cbeth-assessment="cbeth-targeted-2026-11-25-v3" data-evidence-version="sha256:514451d0443d90414a65fb6b3672c6aceb382bce6a2af587dae421db8b693acd">

# cbETH — Risk Report

**Moderate risk · 6.0/10 · Provisional**

Coinbase wrapped staked ETH · Ethereum canonical token and Base bridged token

## Summary

cbETH represents ETH staked through Coinbase. Its conversion rate reflects staking rewards and penalties, while its market price depends on available buyers and sellers. Holding cbETH provides exposure to staked ETH without requiring the holder to run a validator.

Ethereum validators earn protocol rewards on the ETH Coinbase stakes. Net rewards accrue through the ETH-per-cbETH conversion rate. Coinbase fees and validator penalties reduce what holders receive.

Realizing the underlying through Coinbase requires an eligible account and region. Retail unwrapping returns staked ETH; unstaking is a separate step. An exchange sale provides a different exit, with costs that depend on size and venue. Coinbase also controls the token's upgrade, minting and reported conversion-rate machinery.

**Ethereum and Base each have a provisional overall score of 6.0.** Base adds canonical-bridge exposure, and its Contract & Admin score is **5.0**, compared with **5.5** on Ethereum. No other deployment or dependent vault is graded here.

## 1 · Stability — 7.5

cbETH's reference value is the ETH represented by its Coinbase-reported conversion rate. Staking rewards can increase that rate, and validator penalties can reduce the underlying value. The market price can trade above or below the conversion rate, especially when access to primary redemption is restricted or secondary liquidity deteriorates.

Historical discounts during the November 2022 FTX disruption and the period before Ethereum enabled staking withdrawals show that a staking claim can trade away from its reference value. Those historical conditions are distinct from a current depeg: the released evidence does not establish a fresh continuous peg study. A venue mark, the contractual conversion rate, a liquidation oracle and an executable bid can each describe a different value.

## 2 · Backing — Not rated

The economic backing is ETH staked through Coinbase, including its staking rewards and penalties. Coinbase supplies the conversion rate rather than deriving it transparently from validator balances in the token contract.

Dated Ethereum reads on **November 2, at block 26,326,005**, recorded about **393,751 cbETH** in token supply and **1.14315 ETH per cbETH** as the reported conversion rate. Multiplying those two figures does not independently reconcile validator backing, withdrawal balances or holder recourse. A current validator-level backing reconciliation remains unresolved; no separate backing score accompanies the released assessment.

## 3 · Liquidity & Exit — 6.5

A holder can sell cbETH to a market buyer or use an eligible Coinbase primary route. These routes have different conditions and should be evaluated separately:

- [Coinbase retail unwrapping](https://help.coinbase.com/en/coinbase/coinbase-staking/staking/wrap-unwrap-staked-eth) returns staked ETH to an eligible account. Reaching unstaked ETH requires a subsequent unstaking step.
- [Coinbase Exchange redemption](https://help.coinbase.com/en/exchange/crypto-transfers/cbeth) is separately documented as redemption to ETH. Funds can remain on hold for up to **12 days** during processing.
- A secondary sale depends on a live bid for the relevant chain, size and route. A quoted token output is separate from eventual cash proceeds.

The **November 25 cbETH-to-WETH quote samples** showed size-dependent results: Ethereum encountered impact thresholds and a validation failure at the largest sampled size; Base did not encounter those thresholds within its sampled range. These are indicative route findings, not established executable depth or a comparison of cash proceeds. Numerical quote outputs are omitted because no publicly linked producer export accompanied this release.

The quote receipts are dated **10:13:45–53 UTC**. Their nominal dollar sizing used a **November 24** reference, and the provider clock was roughly **23 seconds ahead**. That original quote batch had no state pin, verified expiry or minimum output, execution-fee reconciliation or settlement check. Selling to WETH also does not complete conversion to cash.

Separate **read-only cbETH-to-WETH simulations succeeded on Ethereum and Base**, using synthetic token balances and allowances at hash-pinned **Ethereum block 26,491,871** and **Base block 62,077,048**. Simulated WETH credits exceeded each route's decoded minimum output before gas. This verifies the sampled simulation outcome, not an actual funded transaction or completed holder exit. Larger routes were built only, without a successful simulation established for those sizes. Numerical simulation outputs are omitted because no publicly linked producer export accompanied this release.

Deadline enforcement, charged fees, actual settlement and conversion to cash remain unverified. The simulation pins are separate from the earlier quote and control pins; exact simulation wall-clock timestamps were not supplied in the released summary.

Account-specific Coinbase redemption, fees, eligibility and settlement remain unverified. The source assessment separately assigns **Redemption 5.0**, reflecting the account-gated primary route; the **6.5** liquidity mark is provisional and does not promise redemption or cash execution.

## 4 · Dependencies — Not rated

Ethereum cbETH depends on Coinbase's staking operations, reported conversion rate and token-control system. A DeFi position using cbETH can add a liquidation oracle and liquidation-market dependency beyond the token itself.

Base cbETH adds the canonical bridge between Base and Ethereum. The Base token is distinct from its Ethereum counterpart even though both represent the same underlying staking exposure. Bridge availability, authority and transfer completion can affect an exit. The canonical token pairing was confirmed at the November 25 observations. The L2 bridge upgrade-controller route now traces to Ethereum governance through an L1-to-L2 alias, as described below. Signer independence, custody and full emergency recovery remain unverified; conversion rates, venue marks and liquidation oracles also retain separate clocks. No separate dependency score was authored.

## 5 · Contract & Admin — 5.5

cbETH uses an upgradeable token with Coinbase-controlled minting, ownership, pause, blacklist and exchange-rate roles. The owner appoints the master minter, which configures minters and allowances. Upgrade authority can change the implementation, while pausing or blacklisting can affect a holder's ability to transfer.

At **Ethereum block 26,491,517, November 25 at 10:11:47 UTC**, the proxy admin was **`0xeee4ac8a22a6b310c53d59a7d59b3e0336c19577`**, replacing the earlier admin. The address had empty code and zero nonce. The upgrade path has no built-in quorum or delay; these address observations do not establish Coinbase's off-chain custody or independent signing arrangements. The earlier November 2 control read and August rotations are historical context.

At **Base block 62,055,724, November 25 at 10:12:00 UTC**, the token upgrade admin was a **3-of-6 Safe**, without an established delay. The L1 canonical bridge and portal administrator uses a **nested 2-of-2 arrangement**, with **3-of-6 and 8-of-11 Safe signers**. This is separate from the token administrator. Base retains **Contract & Admin 5.0**, compared with Ethereum's **5.5**.

The **Base L2StandardBridge ProxyAdmin** is owned through the **L1-to-L2 alias of the Ethereum Base Governance Safe**. The route requires **both nested Safes: Base Coordinator 3-of-6 and Base Security Council 8-of-11**. A [successful historical deposited transaction](https://basescan.org/tx/0xce2139adf0f68a73cb55b58b228d196dcee374347f60a9b6e771f2e54536b600) corroborates that route. It is distinct from Base cbETH's token upgrade Safe. No enforced minimum delay or independent veto was identified. Signer independence, custody, full emergency recovery and complete historical origin evidence remain unverified; one historical transaction does not establish the entire control history.

The [OpenZeppelin Ethereum audit](https://www.openzeppelin.com/news/coinbase-liquid-staking-token-audit) partially maps to deployed source. Coinbase publishes [design requirements and test files](https://github.com/coinbase/wrapped-tokens-os/tree/5697a90f4c47e8d801cedce81444a8464019fe08); published files do not establish tests against the installed build. Base has a separate [address-specific token audit](https://etherauthority.io/wp-content/uploads/2024/06/Coinbase-Wrapped-Staked-ETH-cbETH.pdf), while shared bridge audits have their own scope.

Exact deployed fix adoption, deployed-build test results and formal proof remain unverified. The [Base bridge security policy](https://github.com/base/bridge/blob/main/SECURITY.md) describes bounty programs, but exact cbETH deployment eligibility and applicable terms have not been established. The earlier incident discovery covered **November 16–22** and was incomplete outside that sweep; it is not current comprehensive incident clearance.

## 6 · Issuer — Not rated

Coinbase provides the staking service and the account-based paths for unwrapping or redemption. Access to those services depends on eligibility, jurisdiction and operational availability. Coinbase's corporate status and reputation do not make a cbETH market sale or a particular account's settlement unconditional.

The released evidence does not establish a current, independent reconciliation of validator assets or a specific holder's legal recovery. No separate issuer score was authored.

## Deployment scope and score basis

| Deployment | Assessed token | Overall | Contract & Admin |
|---|---|---:|---:|
| Ethereum | `0xBe9895146f7AF43049ca1c1AE358B0541Ea49704` | 6.0 provisional | 5.5 |
| Base | `0x2Ae3F1Ec7F1F5012CFEab0185bfc7aa3cf0DEc22` | 6.0 provisional | 5.0 |

The accepted source uses four numeric scores: Stability **7.5**, Liquidity **6.5**, Contract & Admin **5.5** on Ethereum / **5.0** on Base, and Redemption **5.0**. The Ethereum arithmetic mean is **6.125** and the Base effective mean is **6.0**; each authored overall is **6.0**. The separate Redemption mark remains visible here without creating new Backing, Dependencies or Issuer grades. The explanatory sections do not constitute a new six-score assessment.

## Sources and review dates

- [Coinbase cbETH overview](https://www.coinbase.com/cbeth)
- [Coinbase retail wrap and unwrap](https://help.coinbase.com/en/coinbase/coinbase-staking/staking/wrap-unwrap-staked-eth)
- [Coinbase Exchange cbETH redemption](https://help.coinbase.com/en/exchange/crypto-transfers/cbeth)
- [Ethereum cbETH token](https://etherscan.io/token/0xBe9895146f7AF43049ca1c1AE358B0541Ea49704)
- [Base cbETH token](https://basescan.org/token/0x2Ae3F1Ec7F1F5012CFEab0185bfc7aa3cf0DEc22)
- [Coinbase cbETH white paper](https://www.coinbase.com/cbeth/whitepaper)
- [Base contract deployments](https://github.com/base/contract-deployments)
- [Base derivation specification](https://docs.base.org/base-chain/specs/protocol/consensus/derivation)

The whole-report verification baseline remains **May 26, 2026**. **November 25** is the scoped controls, documentary and provisional-score assessment date; it does not renew independent validator backing or account-specific redemption assurance.

| Evidence | Original clock and scope |
|---|---|
| Historical reported supply / conversion rate | November 2 · Ethereum block 26,326,005; not a current backing reconciliation |
| Ethereum token controls | November 25, 10:11:47 UTC · block 26,491,517 |
| Base token / canonical bridge observations | November 25, 10:12:00 UTC · block 62,055,724 |
| cbETH-to-WETH quote receipts | November 25, 10:13:45–53 UTC; no state pin or settlement verification |
| Read-only funded simulation pins | Ethereum 26,491,871 / Base 62,077,048; hash-pinned, with synthetic balances and allowances; exact wall-clock times not supplied |
| L2 bridge controller follow-up | Governance alias route corroborated by a historical deposited transaction; not a fresh transaction or complete origin history |
| Nominal dollar sizing reference | November 24; distinct from quote-receipt time |
| Provider clock | Roughly 23 seconds ahead; not a synchronized chain measurement |
| Historical incident discovery | November 16–22; incomplete outside that sweep |

Assessment version: `cbeth-targeted-2026-11-25-v3`. Released evidence version: `sha256:514451d0443d90414a65fb6b3672c6aceb382bce6a2af587dae421db8b693acd`.

## Revision history

- **November 25, 2026:** L2 bridge controller and successful read-only funded simulations incorporated. Provisional scores, original clocks and open execution, custody and backing limits preserved.

- **November 25, 2026:** Scoped controls, assurance and qualitative quote refresh for Ethereum and Base. Provisional scores and May 26 baseline unchanged; no new ratings for the unrated axes.

- **November 25, 2026:** Initial staging publication of the November 24 assessment for Ethereum and Base. Provisional scores, May verification baseline and unresolved backing, bridge and executable-exit limits retained.

</div>
