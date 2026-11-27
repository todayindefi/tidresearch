# Ethereum Cap funding · staging clearance

BM independently repeated 12 public block and getter reads at Ethereum block 26,503,082 (November 27 00:52:59 UTC), hash 0x855346eaf21070c7b282f9089316f8cb7d72f06ce5f604cefd5fa0a793790ed9, and rechecked the hash. No state-changing calls or holder simulation.

Direct USDC custody was **59,318.407647 USDC**. The fractional reserve's Yearn maxWithdraw for the Cap contract was **8,538,126.632479 USDC**. Their sum was **8,597,445.040126 USDC**. The reserve accounting getters showed **54,891,293.463918 USDC** supplied and **46,293,848.656291 USDC** borrowed, a difference of **8,597,445.040127 USDC** (one USDC base unit above custody plus Yearn limit). The Yearn position is already in the book. Borrower debt, direct cash, the Yearn claim and the Yearn limit describe different parts of the same funding perimeter. MaxWithdraw is a getter bound at the pin and does not demonstrate proceeds from a completed unwind.

| Native cUSD input | USDC burn preview | USDC proportional redemption preview |
|---:|---:|---:|
| 10,000 | 9,999.948990 | 9,999.949085 |
| 100,000 | 99,999.489908 | 99,999.490855 |

The 10k burn fits within measured direct cash. The 100k burn requires **40,681.082261 USDC** beyond direct inventory. All explicit fee returns were zero for the read caller at this pin. This leaves holder-specific fees and settlement unverified. Keep existing independent secondary-sale quotes under their original clocks.

Separately, 100,000 stcUSD shares previewed **109,261.030553957030061063 cUSD** at the same pin. Passing that exact preview output to the cUSD burn getter returned **109,260.473222 USDC**, with zero explicit fee for the read caller and **49,942.065575 USDC** beyond direct cash. These are two independent read-only previews. Holder eligibility, actual share redemption, Yearn withdrawal and final USDC settlement were not established. The same direct cash and strategy funding back both illustrations and cannot be added across routes.

Staging dashboards and existing reports only. Preserve prior grades, separate market and native clocks, and the standalone stcUSD authority and holder-limit gaps. [Ethereum block](https://etherscan.io/block/26503082)
