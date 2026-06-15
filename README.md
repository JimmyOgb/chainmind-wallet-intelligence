# 🧠 ChainMind — AI Wallet Intelligence

> A GenLayer Intelligent Contract that reads any blockchain wallet's mind — analyzing trading patterns, risk profiles, and on-chain behavior using decentralized multi-node AI consensus.

[![GenLayer Studio](https://img.shields.io/badge/GenLayer_Studio-Open_Contract-3b82f6?style=for-the-badge&logoColor=white)](https://studio.genlayer.com/?import-contract=0x8D86DA12e47B9B1284d3ad5162B7fc06536312Bf)
[![Live App](https://img.shields.io/badge/Live_App-chainmind.lovable.app-8b5cf6?style=for-the-badge&logoColor=white)](https://chainmind.lovable.app/)
[![Network](https://img.shields.io/badge/Network-GenLayer_Studionet-06b6d4?style=for-the-badge)](https://studio.genlayer.com)
[![License](https://img.shields.io/badge/License-MIT-10b981?style=for-the-badge)](LICENSE)

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Live Deployment](#-live-deployment)
- [How It Works](#-how-it-works)
- [Contract Architecture](#-contract-architecture)
- [Methods](#-methods)
- [Frontend](#-frontend)
- [Getting Started](#-getting-started)
- [Project Structure](#-project-structure)
- [Tech Stack](#-tech-stack)

---

## 🌐 Overview

**ChainMind** is a GenLayer Intelligent Contract that turns raw on-chain behavioral data into a trustless AI-validated wallet intelligence report — stored permanently on-chain and queryable by any dApp, protocol, or user.

Submit a wallet address, blockchain network, and behavioral data. Five independent validator nodes each run the same LLM forensics analysis. Only when all nodes agree does the result get committed to state.

**What ChainMind detects:**
- Wallet type: DeFi Power User, HODLer, Whale, Active Trader, Bot, NFT Collector
- Risk score (0–100) and Trust score (0–100)
- Sophistication level: Beginner → Expert
- Trading pattern summary
- Key intelligence insight
- Red flags (wash trading, automation, suspicious timing)

**Use cases:**
- KYC-free wallet due diligence before transacting
- DAO membership screening
- DeFi protocol risk gating
- Airdrop eligibility based on wallet quality
- Smart money tracking

---

## 🚀 Live Deployment

| Resource | Link |
|---|---|
| **Live App** | [chainmind.lovable.app](https://chainmind.lovable.app/) |
| **Contract on GenLayer Studio** | [0x8D86DA12e47B9B1284d3ad5162B7fc06536312Bf](https://studio.genlayer.com/?import-contract=0x8D86DA12e47B9B1284d3ad5162B7fc06536312Bf) |
| **Network** | GenLayer Studionet |
| **Contract Address** | `0x8D86DA12e47B9B1284d3ad5162B7fc06536312Bf` |

---

## ⚙️ How It Works

```
analyze_wallet(wallet_address, chain, behavioral_data)
        │
        └── run_wallet_analysis() inner function
                │
                ├── gl.nondet.exec_prompt(prompt)
                │   5 validator nodes independently evaluate:
                │   · Wallet type classification
                │   · Risk and trust scoring (0-100)
                │   · Sophistication assessment
                │   · Trading pattern identification
                │   · Red flag detection
                │
                └── gl.eq_principle.strict_eq()
                    All 5 nodes must return identical JSON
                            │
                    ┌───────┴──────────┐
                 AGREE             DISAGREE
                    │                  │
              state committed      tx rejected
              analysis stored      resubmit needed
```

### Wallet Type Classification

| Type | Description | Typical Risk |
|---|---|---|
| DeFi Power User | Multi-protocol expert, yield optimization | Low |
| HODLer | Long-term holder, minimal outflows | Very Low |
| Whale | Large-volume infrequent transactions | Medium |
| Active Trader | High-frequency position changes | Medium-High |
| Bot / Automated | Algorithmic execution patterns | High |
| NFT Collector | Marketplace-focused, blue-chip accumulation | Medium |
| New Wallet | Limited history, insufficient data | Variable |

---

## 🏗️ Contract Architecture

```python
# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }

class ChainMindWalletIntelligence(gl.Contract):
    state: TreeMap[str, str]
```

### Storage Design

Single `TreeMap[str, str]` with prefixed keys:

| Key | Value | Description |
|---|---|---|
| `"owner"` | `"0xOwner…"` | Contract deployer |
| `"analysis:ethereum:0xabc…"` | JSON string | Wallet analysis record |
| `"compare:ethereum:0xabc…:0xdef…"` | JSON string | Comparison record |

Keys are normalized to lowercase. Comparison keys sort addresses alphabetically so `compare(A,B) == compare(B,A)`.

### Analysis Record Schema

```json
{
  "wallet_address":  "0x742d…",
  "chain":           "ethereum",
  "wallet_type":     "DeFi Power User",
  "risk_score":      28,
  "trust_score":     83,
  "sophistication":  "Expert",
  "trading_pattern": "Sophisticated multi-protocol interactions…",
  "key_insight":     "Wallet exhibits expert-level protocol navigation…",
  "red_flags":       "None detected",
  "summary":         "DeFi Power User profile detected on ethereum…"
}
```

---

## 📌 Methods

### Write Methods

#### `analyze_wallet(wallet_address, chain, behavioral_data) → str`
Runs 5-node LLM consensus on wallet behavioral data. Stores full intelligence report.

```python
wallet_address:  str   # Wallet to analyze
chain:           str   # "ethereum", "base", or "solana"
behavioral_data: str   # Raw on-chain data description
```

#### `compare_wallets(wallet_address_1, wallet_address_2, chain, data_1, data_2) → str`
Side-by-side AI comparison of two wallets. Stores comparison record.

### View Methods

#### `get_wallet_analysis(chain, wallet_address) → str`
Full JSON analysis record. Returns `{"error":"Wallet not analyzed yet."}` if not found.

#### `get_wallet_summary(chain, wallet_address) → str`
Quick summary: `"Type: DeFi Power User | Risk: 28/100 | Trust: 83/100 | Expert | …"`

#### `get_comparison(chain, wallet_address_1, wallet_address_2) → str`
Full JSON comparison record for two wallets.

#### `get_owner() → str`
Returns the contract owner address.

---

## 🖥️ Frontend

Clean modern intelligence dashboard — deep navy/charcoal with blue/purple gradient accents:

- **Three-tab layout** — Analysis, Compare, History
- **Chain selector** — Ethereum, Base, Solana toggle
- **Analyze panel** — wallet address input, behavioral data textarea, 5-node consensus animation, full intelligence card with risk/trust bars, wallet type, red flags
- **Compare panel** — dual wallet inputs, side-by-side score comparison, AI verdict
- **History tab** — all analyzed wallets with type emoji, scores, click to reload
- **Transaction log** — all calls with status indicators

### Running locally

```bash
open frontend/index.html
npx serve frontend/
python3 -m http.server 8080 --directory frontend/
```

### Deploying

```bash
netlify deploy --prod --dir frontend/
vercel --prod
```

---

## 🏁 Getting Started

### 1. Open in GenLayer Studio
```
https://studio.genlayer.com/?import-contract=0x8D86DA12e47B9B1284d3ad5162B7fc06536312Bf
```

### 2. Analyze a DeFi Power User
```
wallet_address:  0x742d35Cc6634C0532925a3b8D4C9C5e29e9B8e1
chain:           ethereum
behavioral_data: Wallet age: 3.2 years. Txs: 2,847. ETH: 45.3.
                 Protocols: Uniswap V3, Aave V3, Curve, Compound.
                 NFTs: 12. No tornado cash. ENS: vitalik-fan.eth.
```

### 3. Analyze a Bot Wallet
```
wallet_address:  0xBotWallet000000000000000000000000000001
chain:           ethereum
behavioral_data: Wallet age: 2 months. Txs: 4,521.
                 Actions every 60 seconds. Uniform gas.
                 Single DEX, single token pair. No human variance.
```

### 4. Compare Two Wallets
```
compare_wallets("0xWhale…", "0xTrader…", "ethereum", data1, data2)
```

### 5. Query Stored Analysis
```
get_wallet_summary("ethereum", "0x742d35Cc…")
→ "Type: DeFi Power User | Risk: 28/100 | Trust: 83/100 | Expert | …"
```

---

## 📁 Project Structure

```
chainmind/
├── contract/
│   └── chainmind.py           # GenLayer Intelligent Contract
├── frontend/
│   └── index.html             # AI wallet intelligence dashboard
├── docs/
│   └── architecture.md        # Storage design, consensus notes
├── .gitignore
├── LICENSE
├── package.json
└── README.md
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Blockchain** | GenLayer (L2, Studionet) |
| **Contract Language** | Python (GenLayer Intelligent Contract) |
| **AI Consensus** | `gl.eq_principle.strict_eq` — 5 validator nodes |
| **LLM Execution** | `gl.nondet.exec_prompt` (multi-model via OpenRouter) |
| **Storage** | `TreeMap[str, str]` with prefixed key namespacing |
| **Chains Supported** | Ethereum · Base · Solana |
| **Frontend** | Vanilla HTML / CSS / JS — zero dependencies |
| **Live App** | Lovable (chainmind.lovable.app) |
| **Fonts** | Inter · JetBrains Mono |

---

## 📜 License

MIT — see [LICENSE](LICENSE) for details.
