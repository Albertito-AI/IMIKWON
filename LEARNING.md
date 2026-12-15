# Can an unsuccessful request still count against a budget?

An IMIKWON job ends without a code proposal. One possible explanation is that
the budget check stopped it before the first request. Another is that a reply
arrived in an unusable form. Learn to distinguish these cases without a key,
a paid request or any private code.

## Read the evidence

Open the [offline tests](tests/test_core.py) and find these three cases.

- `test_budget_stops_before_network` gives the client a tiny budget. The
  test checks that the HTTP opener was never called.
- `test_malformed_reply_preserves_reservation_and_usage_without_retry`
  supplies several malformed responses. For each case there is one simulated
  request, a controlled error and a retained reservation. The mock reports
  120 prompt tokens and 90 completion tokens. Those figures survive the error.
- `test_cli_records_cost_without_saving_malformed_proposal` follows a missing
  message through the command line. The cost record survives, the source
  stays intact and no proposal is saved.

Compare the [correction record](docs/VERIFICATION.md) with the
[client implementation](imikwon/core.py). An earlier version could raise an
unexpected exception on a malformed message. The regression tests check what
happens to spending records and source files as well as the error itself.

## Work through a two-call budget

Use invented rates of USD 6 per million input tokens and USD 15 per million
output tokens. For this exercise each request contains 5,904 UTF-8 bytes of
serialised JSON and allows 2,000 output tokens. The [reservation rule](docs/COSTS.md)
adds 4,096 to the byte count for its input allowance.

```text
Input allowance = 5,904 + 4,096 = 10,000
Reservation = (10,000 × 6 + 2,000 × 15) / 1,000,000 = USD 0.09
```

With USD 0.15 available, the first request fits. If it succeeds, the proposed
review would bring the total to USD 0.18. The local check refuses that second
request. In a real review, the second request also contains the earlier response
and can have a different size.

## Try it offline

From a trusted checkout with Python 3.10 or later and Git, run the following.

```sh
python -m unittest discover -s tests -v
python -m imikwon demo
```

1. If the first response in the worked example contains a null message, what
   amount remains reserved? What evidence would establish the actual charge?
2. The demo shows a failing addition test followed by a pass. Who supplied the
   repair? Would that pass support a claim about model accuracy?
3. A proposal is ready, but someone has changed a test file included as context.
   The proposed edit affects only the calculator. Should application proceed?

## Answer key

1. USD 0.09 remains reserved. A malformed reply stops the workflow. Provider
   billing records would be needed to determine any charge. The local estimate
   is neither a token count nor an invoice.
2. The demo uses a predetermined fixture patch. It exercises the local workflow
   and supplies no evidence of live model quality or savings.
3. No. The test file helped define the task. IMIKWON rechecks every selected
   file before applying edits. Review the changed context before proceeding.

Keep local job records private. The project's [contribution guidance](CONTRIBUTING.md)
explains what can safely be shared for review.
