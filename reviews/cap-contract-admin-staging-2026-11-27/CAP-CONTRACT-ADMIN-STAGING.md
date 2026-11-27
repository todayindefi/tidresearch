# Ethereum Cap Contract & Admin assessment for staging

SecurityAnalyst bound the upgrade roles to a shared 24-hour minimum timelock at Ethereum block 26,500,197, November 26 15:13:47 UTC. The operations Safe was configured 3-of-5. Signer independence and complete role membership remain unverified. The original block response clock preceded its native timestamp, and the same block was rechecked at 15:19:15 UTC. Published tests and specifications cover relevant paths. Successful deployed-build test runs and formal proofs remain unverified.

## cusd

cUSD receives 4.5/10. The 24-hour upgrade and parameter controls and specific Trail of Bits remediation matches earn credit. Direct global and asset-level pause powers and direct operations over selected reserve settings limit the score. Executable bytes match excluding metadata, but linked MinterLogic remains unbound. Sherlock lists core files, while exact proxy and external strategy eligibility remain unconfirmed. The pinned basket fee read zero and the single-asset burn uses an oracle and fee schedule. Funded execution remains separate.

## stcusd

stcUSD receives 5.5/10 for the vault share. The share implementation matches deployed runtime including metadata and its reward notification guard corresponds to Trail of Bits TOB-CAP-4. The matched implementation has ERC-4626 holder balance and delegated allowance checks. It shows no share-specific pause, cooldown, exit queue or blacklist. The 86,400 seconds is a reward vesting window. Exact share bounty eligibility and complete fix correspondence remain open. The earlier 3,820.69 cUSD balance excess remains unattributed at its own clock. A downstream USDC exit still depends on cUSD controls and funding.

Preserve provisional cUSD Overall 5.0 and stcUSD Overall 4.5, Issuer 5.0/4.0 and August 24 full dates. Show historical stcUSD Structural 4.5 only as history. Stage both existing reports and dashboards, no production. Verify score/clock parity and send checked direct handback. [Cap access controls](https://docs.cap.app/concepts/access-controls.md) · [Audit index](https://docs.cap.app/resources/audits.md) · [Trail of Bits fix review](https://github.com/cap-labs-dev/cap-audits/blob/main/2025-05-15-TrailOfBits.pdf) · [Sherlock terms](https://audits.sherlock.xyz/bug-bounties/114)
