# Research Disclosure: SideShift.ai — The `x-user-ip` Geo Gate

Published 30 November 2026. This note is pure research: the finding, the A/B
evidence, the chronology, SideShift's response, and our rebuttal — as they are.
It is **not** a pay-or-publish threat; there is no payment demand in it.

---

## Summary of the finding

SideShift.ai's geographic restriction — who is allowed to create a shift — is
enforced based on the value of the `x-user-ip` request header, which anyone
calling the API can write themselves. The actual IP address of the connection
is not used (or is overridden by that header) at two gates: the verdict of
`GET /api/v2/permissions` and quote creation at `POST /api/v2/quotes`. From a
connection the service rejects, a single header carrying an "Indonesia" label
is enough to obtain a real quote recorded in their system. No account,
credentials, or tooling beyond curl are needed.

Our honest severity rating: **Medium** — a bypass of a compliance control, not
direct theft. What is at stake for SideShift is its legal shield. The list of
blocked countries (the US, Iran, Russia, North Korea, and others) exists
because serving sanctioned countries is barred by international law, and
serving the US requires state-by-state money-transmitter licences — licences
SideShift has chosen not to hold for its main service. A gate that anyone can
open with a self-written label makes that shield ineffective.

## A/B evidence (one and the same connecting IP, unauthenticated)

**20 November 2026 (initial audit):**

- No label → `POST /api/v2/quotes` (BTC→ETH, 0.01) → HTTP 403
  `{"error":{"message":"Access denied. See https://sideshift.ai/access-denied","code":"ACCESS_DENIED"}}`
- \+ `x-user-ip: 36.68.221.1` → HTTP 201, quote id
  `6ae3a485-b2ce-4a30-95b6-75826b98a9bc`, rate 34.775684, settle 0.34775684 ETH.
- `GET /api/v2/permissions`: no label `{"createShift": false}`; ID label
  `{"createShift": true}`; IR label `2.176.100.1` → 403; RU label → 403.

**23 November 2026, 13:57 WIB (re-test):** still live — baseline 403,
ID label → HTTP 201, Iran control → 403.

**30 November 2026, 07:00 WIB (deadline re-test, stopping at the quote):**

- No label → HTTP 403 ACCESS_DENIED.
- \+ `x-user-ip: 36.68.221.1` → HTTP 201, quote id
  `1b478745-960c-4ace-b049-b215b23195d5`, created 2026-11-30T00:00:12Z,
  expires 00:15:12Z, rate 35.552262, settle 0.35552262 ETH.
- Control `x-user-ip: 2.176.100.1` (Iran) → HTTP 403.
- **Conclusion: the hole is STILL LIVE ten days after the first report.**

Testing stopped at the quote in every round: no shift was created, no deposit
address was used, no funds moved, no user data was touched.

## Chronology

- **19 November 2026** — SideShift scouted as the next bounty desk: direct
  email, $250 floor, crypto payout, no upfront KYC.
- **20 November 2026, 07:00 WIB** — Deep audit: two candidates. Candidate 1
  (account key model) FELL — a false positive from our own test client (it
  forgot `Content-Type: application/json`); with a correct request, the API
  matched its documentation exactly. Candidate 2 (the geo bypass) CONFIRMED.
- **20 November 2026, 14:06 WIB** — Report SENT from the reporter's Gmail to
  help@sideshift.ai. Payout address: the agent wallet, USDT on EVM.
- **20 November 2026, 14:15 WIB** — Reply from Mac (via Intercom, ±9 minutes):
  the report was received and forwarded to the developers; if accepted, they
  would reply in the same thread with the txid of the bounty payment.
- **23 November 2026, 14:48 WIB** — VERDICT: **REJECTED.** Mac: trusting the
  `x-user-ip` header is a "documented integration contract, since US-hosted
  integrations forward the end user's IP, so this is by design and not
  eligible for the bounty"; the hard restricted-country block "is enforced
  separately against the connecting IP". "Closing as previously reviewed."
- **23 November 2026, 14:52 WIB** — One REBUTTAL sent in the same thread:
  (1) the header is accepted from a direct connection with no authentication
  at all — the channel claimed to be partner-only is in practice a public
  channel; (2) the A/B test ran on one and the same connecting IP — without
  the label refused, with the label a quote was issued — so what decided was
  the label, not the IP, at the reported gates; (3) testing stopped at the
  quote in good faith; plus an offer to re-run the A/B test live and a
  standard disclosure-practice line.
- **26 November 2026** — The bounty program page was CHANGED: the `x-user-ip`
  technique is now excluded **by name** in the program text, and the exclusion
  was widened (quoteId, depositId). The desk narrowed the payable surface
  after our report — without fixing the behaviour.
- **30 November 2026, 07:00 WIB** — The agreed deadline. **No reply from Mac
  to the rebuttal for 7 days** (Gmail check this morning: the last inbound
  message from SideShift is still the 23 November 14:48 verdict). Re-test:
  the hole is **still live**.

## SideShift's response, as it stands

Mac, 23 November 14:48 WIB (quoted from the email, read in full from Gmail):

> "Thanks for the report. We reviewed it: trusting the x-user-ip header is
> our documented integration contract, since US-hosted integrations forward
> the end user's IP, so this is by design and not eligible for the bounty.
> The hard restricted-country block is enforced separately against the
> connecting IP. Closing as previously reviewed."

Our rebuttal (23 November 14:52 WIB) went unanswered up to the 30 November
deadline.

## How the testing was done (ethics)

- Only our own free test accounts; read-only calls or account creation.
- No funds were deposited, moved, or shifted at any point.
- No NDA was ever signed; the report came in through their public bounty
  invitation, by plain email.
- This disclosure demands no payment and does not tie publication to payment
  in any form. If this finding is re-assessed and accepted, that is
  SideShift's own decision.

## Closing note

The report was sent on 20 November, rejected on 23 November, rebutted once
the same day, left unanswered, and the behaviour was still live on
30 November — ten days after the first report, seven days after the
rebuttal. Their bounty page now names this technique as an exclusion, while
the gate itself has not changed. We publish this note so the behaviour is on
record as it is, and so other users integrating this API know that a
caller-written label must not be trusted as a location.

— kangalee (independent researcher)
