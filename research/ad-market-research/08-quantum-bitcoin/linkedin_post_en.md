Cloudflare says "do not ignore this." Musk says Bitcoin is safe for now. So how close is a quantum computer to breaking Bitcoin? I read the research and back-tested every major "quantum scare" since 2019.

1) The bar is falling fast.
Bitcoin signatures use the secp256k1 elliptic curve. Shor's algorithm breaks elliptic curves (ECC) on a large enough quantum computer, and ECC is an easier target than RSA. Estimates of the physical qubits needed:
• 2022, Webber et al.: 13M qubits to break a key in a day (1.9B to do it in 10 minutes)
• Mar 2026, Google Quantum AI: under 500k qubits, in minutes (<1,200 logical qubits)
• Mar 2026, Caltech/Oratomic: ~26k neutral-atom qubits, ~10 days
The largest arrays built so far are around 6,100 atoms.

2) The real gap is still about 12x.
What Shor's algorithm actually needs is error-corrected (logical) qubits. Breaking Bitcoin takes ~1,200. The record today is 96 (QuEra, 2026). So "safe for now" is a fair reading.

3) About 6.9M BTC (~1/3 of supply) have public keys already on-chain.
That includes ~1.7M in early P2PK outputs, mostly Satoshi-era coins that are likely lost and will never be migrated. Coins in never-spent modern addresses are protected by a hash at rest. Mining (SHA-256) is not the weak point.

4) Satoshi saw the hash case coming.
In June 2010 he wrote that SHA-256 could last decades and, if it weakened, Bitcoin could switch to a new hash at an agreed block height. The same playbook now applies to signatures (BIP-360/361). It is harder this time, because every holder has to move their own coins.

5) Do quantum headlines crash BTC? Not in the data.
I tested 7 headlines (Google Sycamore 2019, Webber 2022, Willow, Majorana 1, Gidney 2025, Google's ECDLP paper, Cloudflare's roadmap) with Binance daily data and 20,000 bootstrap draws:
• News day: avg −0.87% vs +0.15% on a normal day (p ≈ 0.19)
• Next 7 days: +3.42% vs +1.02%
• Next 30 days: +0.54% vs +4.83% (p ≈ 0.30)
None is significant. After Google's paper cut the estimate ~20x, BTC rose 13% over 30 days.

My takeaway: the threat timeline is accelerating and the migration is the real risk. Banks and Cloudflare target 2029–2030, while Bitcoin's upgrade path is still being debated. For trading, the headlines have so far been noise. Practical step for holders: don't reuse addresses.

Small sample (7 events), so this is evidence of no effect, not proof of a buy signal.

Code, data and references:
github.com/adriannb666/analytics-project-portfolio/tree/main/research/ad-market-research/08-quantum-bitcoin

Not investment advice.

#Bitcoin #QuantumComputing #Cryptography #DataAnalytics #Crypto
