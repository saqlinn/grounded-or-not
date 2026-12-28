# Grounded or not

A small Python checker for customer support replies. Give it a policy and an
AI answer. For each sentence in the answer, it prints a verdict and the policy
sentence it used as evidence. It runs offline with the Python standard library.

## Run the demo

From this folder, run one command with Python 3.6 or newer.

```sh
python3 examples.py
```

On Windows, use `py` in place of `python3`. No packages or API keys are needed.
The six examples use a fictional store policy. They cover an accurate reply,
an invented deadline, a partly supported promise, a contradiction, an off-topic
reply and a refund deadline applied to a return.

## Check your own reply

Pass the policy first and the answer second. Quote each text separately.

```sh
python3 checker.py "Refunds take 7 days. Returns take 30 days." "Returns take 7 days. Refunds take 7 days."
```

```text
Claim: Returns take 7 days.
Verdict: not supported
Evidence: Returns take 30 days.

Claim: Refunds take 7 days.
Verdict: supported
Evidence: Refunds take 7 days.
```

In Python, `check(document, answer)` in `checker.py` returns a list of
`(claim, verdict, evidence)` tuples in answer order.

## How the checker decides

1. Split both texts at a period, question mark or exclamation mark followed by
   whitespace. Treat each answer sentence as one claim.
2. Ignore case and common words. Pick the policy sentence sharing the most
   distinct keywords with the claim. Break ties by matching numbers, then
   matching negation, then document order.
3. Return **not supported** if any number in the claim is absent from that
   sentence, or if only one side contains `not`, `no` or `never`.
4. Otherwise divide the number of shared keywords by the number of distinct
   keywords in the claim. Numbers and negations stay out of this fraction.

| Share of claim keywords found | Verdict |
| --- | --- |
| 75% or more | supported |
| 40% to less than 75% | in between |
| Below 40%, or no keywords | not supported |

These cutoffs are heuristics. The evidence line shows the sentence selected
for comparison. When the answer is off topic, even the closest sentence can
be unrelated.

## Tests

```sh
python3 -m unittest -v
```

The eight tests in `test_checker.py` check both verdicts and evidence. Two
cover a bug found during testing. The first version accepted a seven-day
return window because the number appeared in the refund policy. In another
case, that number made the checker choose the refund sentence itself.
The checker now ranks the wording first and checks the number against the
selected sentence. The example above exercises both decisions.

## Limitations and what I would change

- A paraphrase can score poorly. Reversing the parties in “The store pays the
  customer” can still score 100% because the words are the same.
- One sentence can contain multiple promises. A high score can hide an
  unsupported detail, and a single evidence sentence can miss relevant facts
  elsewhere. The checker does not look for facts missing from the reply.
- Matching a number does not verify its unit. Negation checks miss contractions
  and cannot tell which part of a sentence is negated.

I would next split compound promises into separate claims. For example,
“Customers can return physical products within 30 days and receive a free
gift voucher” gets one mixed verdict. Separate checks would show exactly
which promise the agent should remove.

Built with OpenAI Codex using fictional examples.
