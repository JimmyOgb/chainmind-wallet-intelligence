# Architecture — ChainMind

## Storage: Single TreeMap Pattern

All state in a single TreeMap[str, str] with prefixed lowercase keys:

  "owner"                          → contract deployer
  "analysis:ethereum:0xabc…"       → JSON analysis record
  "compare:ethereum:0xabc…:0xdef…" → JSON comparison record

Addresses are normalized to lowercase. Comparison keys sort both
addresses alphabetically so compare(A,B) produces the same key as
compare(B,A) — preventing duplicate storage.

## Two Write Methods

### analyze_wallet
  1. Capture locals (addr, chain, data) before nondet closure
  2. def run_wallet_analysis() -> typing.Any:
       gl.nondet.exec_prompt(prompt) → returns parsed dict
  3. gl.eq_principle.strict_eq(run_wallet_analysis)
     All 5 nodes must return identical JSON structure
  4. State committed with full analysis record

### compare_wallets
  Same pattern but prompt includes two wallet data sets.
  Comparison key uses sorted addresses to ensure idempotency.

## Type Constraints

  Class annotations : TreeMap[str, str] only (single instance)
  Write returns     : typing.Any
  View returns      : str

## Key Design Decisions

1. Lowercase normalization — all addresses stored lowercase to prevent
   duplicate entries from mixed-case inputs.

2. Sorted comparison keys — compare(A,B) and compare(B,A) produce the
   same state key, so results are always retrievable regardless of
   input order.

3. No web fetch needed — unlike other contracts in this ecosystem,
   ChainMind operates purely on behavioral data submitted by the caller.
   The caller is responsible for providing accurate on-chain data.
   The LLM validates and interprets the data pattern, not the data source.

4. Inner function returns parsed dict — strict_eq compares structured
   objects, not raw strings, making consensus more reliable.
