# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }

from genlayer import *

import json
import typing


class ChainMindWalletIntelligence(gl.Contract):
    # Single TreeMap — keys are prefixed strings:
    #   "owner"                       -> contract owner address
    #   "analysis:{chain}:{addr}"     -> JSON wallet analysis record
    #   "compare:{chain}:{a1}:{a2}"   -> JSON comparison record
    state: TreeMap[str, str]

    def __init__(self):
        self.state = TreeMap()
        self.state["owner"] = str(gl.message.sender_address)

    # ── helpers ────────────────────────────────────────────────────────

    def _analysis_key(self, chain: str, address: str) -> str:
        return "analysis:" + chain.lower() + ":" + address.lower()

    def _compare_key(self, chain: str, addr1: str, addr2: str) -> str:
        # Sort addresses so compare(A,B) == compare(B,A)
        a, b = sorted([addr1.lower(), addr2.lower()])
        return "compare:" + chain.lower() + ":" + a + ":" + b

    def _analysis_exists(self, chain: str, address: str) -> bool:
        return self._analysis_key(chain, address) in self.state

    # ── write methods ──────────────────────────────────────────────────

    @gl.public.write
    def analyze_wallet(
        self,
        wallet_address: str,
        chain: str,
        behavioral_data: str,
    ) -> typing.Any:
        """
        Analyzes a wallet's on-chain behavior using multi-node AI consensus.
        Produces a risk profile, trading pattern summary, and intelligence report.

        Args:
            wallet_address:  The wallet address to analyze.
            chain:           Blockchain network — "ethereum", "base", or "solana".
            behavioral_data: Raw on-chain data string (tx count, volume, protocols,
                             holding patterns, first/last activity, etc.)

        Returns:
            Success message with risk score and profile summary.
        """
        addr  = wallet_address.lower()
        ch    = chain.lower()
        data  = behavioral_data

        def run_wallet_analysis() -> typing.Any:
            prompt = f"""
You are ChainMind, an expert AI blockchain forensics analyst.
Analyze the following on-chain behavioral data for wallet address {addr} on {ch}.

On-Chain Data:
{data}

Produce a comprehensive wallet intelligence report evaluating:
1. Trading pattern type (HODLer, Trader, DeFi Power User, NFT Collector, Bot, Whale, etc.)
2. Risk profile based on activity patterns
3. Protocol diversity and sophistication level
4. Behavioral anomalies or notable patterns
5. Overall trust score

Respond with the following JSON format:
{{
    "wallet_type": str,         // e.g. "DeFi Power User", "HODLer", "Bot", "Whale"
    "risk_score": int,          // 0-100, higher = higher risk
    "trust_score": int,         // 0-100, higher = more trustworthy
    "sophistication": str,      // "Beginner", "Intermediate", "Advanced", "Expert"
    "trading_pattern": str,     // one sentence describing trading behavior
    "key_insight": str,         // most important finding about this wallet
    "red_flags": str,           // comma-separated red flags, or "None detected"
    "summary": str              // 2-3 sentence intelligence summary
}}
It is mandatory that you respond only using the JSON format above,
nothing else. Don't include any other words or characters,
your output must be only JSON without any formatting prefix or suffix.
This result should be perfectly parsable by a JSON parser without errors.
"""
            result = (
                gl.nondet.exec_prompt(prompt)
                .replace("```json", "")
                .replace("```", "")
            )
            print(result)
            return json.loads(result)

        analysis = gl.eq_principle.strict_eq(run_wallet_analysis)

        record = json.dumps({
            "wallet_address":  addr,
            "chain":           ch,
            "wallet_type":     analysis.get("wallet_type", "Unknown"),
            "risk_score":      int(analysis.get("risk_score", 50)),
            "trust_score":     int(analysis.get("trust_score", 50)),
            "sophistication":  analysis.get("sophistication", "Unknown"),
            "trading_pattern": analysis.get("trading_pattern", ""),
            "key_insight":     analysis.get("key_insight", ""),
            "red_flags":       analysis.get("red_flags", "None detected"),
            "summary":         analysis.get("summary", ""),
        })

        self.state[self._analysis_key(ch, addr)] = record

        return (
            "Wallet "
            + addr[:10] + "…"
            + " analyzed on "
            + ch
            + ". Type: " + analysis.get("wallet_type", "Unknown")
            + ". Risk: " + str(analysis.get("risk_score", 50)) + "/100"
            + ". Trust: " + str(analysis.get("trust_score", 50)) + "/100."
        )

    @gl.public.write
    def compare_wallets(
        self,
        wallet_address_1: str,
        wallet_address_2: str,
        chain: str,
        data_1: str,
        data_2: str,
    ) -> typing.Any:
        """
        Compares two wallets side-by-side using AI consensus analysis.

        Args:
            wallet_address_1: First wallet address.
            wallet_address_2: Second wallet address.
            chain:            Blockchain network.
            data_1:           On-chain data for wallet 1.
            data_2:           On-chain data for wallet 2.

        Returns:
            Success message with comparison verdict.
        """
        addr1 = wallet_address_1.lower()
        addr2 = wallet_address_2.lower()
        ch    = chain.lower()
        d1    = data_1
        d2    = data_2

        def run_comparison() -> typing.Any:
            prompt = f"""
You are ChainMind, an expert AI blockchain forensics analyst.
Compare these two wallets on {ch} and produce a side-by-side intelligence report.

Wallet A ({addr1}):
{d1}

Wallet B ({addr2}):
{d2}

Respond with the following JSON format:
{{
    "wallet_a_type": str,       // wallet type for address A
    "wallet_b_type": str,       // wallet type for address B
    "wallet_a_risk": int,       // risk score 0-100 for A
    "wallet_b_risk": int,       // risk score 0-100 for B
    "wallet_a_trust": int,      // trust score 0-100 for A
    "wallet_b_trust": int,      // trust score 0-100 for B
    "more_sophisticated": str,  // "A" or "B" or "Equal"
    "more_active": str,         // "A" or "B" or "Equal"
    "key_difference": str,      // one sentence describing the biggest difference
    "verdict": str              // 2-3 sentence comparison verdict
}}
It is mandatory that you respond only using the JSON format above,
nothing else. Don't include any other words or characters,
your output must be only JSON without any formatting prefix or suffix.
This result should be perfectly parsable by a JSON parser without errors.
"""
            result = (
                gl.nondet.exec_prompt(prompt)
                .replace("```json", "")
                .replace("```", "")
            )
            print(result)
            return json.loads(result)

        comparison = gl.eq_principle.strict_eq(run_comparison)

        record = json.dumps({
            "wallet_a":          addr1,
            "wallet_b":          addr2,
            "chain":             ch,
            "wallet_a_type":     comparison.get("wallet_a_type", "Unknown"),
            "wallet_b_type":     comparison.get("wallet_b_type", "Unknown"),
            "wallet_a_risk":     int(comparison.get("wallet_a_risk", 50)),
            "wallet_b_risk":     int(comparison.get("wallet_b_risk", 50)),
            "wallet_a_trust":    int(comparison.get("wallet_a_trust", 50)),
            "wallet_b_trust":    int(comparison.get("wallet_b_trust", 50)),
            "more_sophisticated":comparison.get("more_sophisticated", "Equal"),
            "more_active":       comparison.get("more_active", "Equal"),
            "key_difference":    comparison.get("key_difference", ""),
            "verdict":           comparison.get("verdict", ""),
        })

        self.state[self._compare_key(ch, addr1, addr2)] = record

        return (
            "Comparison complete on "
            + ch
            + ". Wallet A type: " + comparison.get("wallet_a_type", "Unknown")
            + ". Wallet B type: " + comparison.get("wallet_b_type", "Unknown")
            + ". Key difference: " + comparison.get("key_difference", "")
        )

    # ── view methods ───────────────────────────────────────────────────

    @gl.public.view
    def get_wallet_analysis(self, chain: str, wallet_address: str) -> str:
        """Returns the full JSON analysis record for a wallet."""
        k = self._analysis_key(chain, wallet_address)
        if k not in self.state:
            return '{"error": "Wallet not analyzed yet."}'
        return self.state[k]

    @gl.public.view
    def get_wallet_summary(self, chain: str, wallet_address: str) -> str:
        """Returns a quick summary string for a wallet."""
        k = self._analysis_key(chain, wallet_address)
        if k not in self.state:
            return "Wallet not analyzed yet."
        d = json.loads(self.state[k])
        return (
            "Type: "  + d["wallet_type"]
            + " | Risk: "  + str(d["risk_score"])  + "/100"
            + " | Trust: " + str(d["trust_score"]) + "/100"
            + " | " + d["sophistication"]
            + " | " + d["summary"]
        )

    @gl.public.view
    def get_comparison(self, chain: str, wallet_address_1: str, wallet_address_2: str) -> str:
        """Returns the full JSON comparison record for two wallets."""
        k = self._compare_key(chain, wallet_address_1, wallet_address_2)
        if k not in self.state:
            return '{"error": "Comparison not found."}'
        return self.state[k]

    @gl.public.view
    def get_owner(self) -> str:
        """Returns the contract owner address."""
        return self.state["owner"]
