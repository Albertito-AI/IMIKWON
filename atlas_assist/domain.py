"""Plan one or two IMIKWON calls from byte counts without transmitting code."""

from decimal import Decimal

DESCRIPTION = (
    "Compare single-pass and reviewed IMIKWON reservations. Supply UTF-8 byte "
    "counts of full request JSON in call order, including the draft in any "
    "review request. Use your own USD rates per million tokens, with cache writes."
)
_RATE = {"type": "number", "minimum": 0.00000001, "maximum": 1000000}
SCHEMA = {
    "type": "object",
    "required": ["budget_usd", "input_ceiling", "output_price", "max_output", "request_bytes"],
    "additionalProperties": False,
    "properties": {
        "budget_usd": _RATE,
        "input_ceiling": _RATE,
        "output_price": _RATE,
        "max_output": {"type": "integer", "minimum": 512, "maximum": 32768},
        "request_bytes": {
            "type": "array", "minItems": 1, "maxItems": 2,
            "items": {"type": "integer", "minimum": 1, "maximum": 100000000},
        },
    },
}
EXAMPLE = {
    "budget_usd": 0.40, "input_ceiling": 6, "output_price": 10,
    "max_output": 8192, "request_bytes": [10000, 30000],
}


def analyse(data: dict) -> dict:
    # Compare in millionths of USD to avoid early rounding near the budget.
    budget = Decimal(str(data["budget_usd"])) * 1_000_000
    ceiling = Decimal(str(data["input_ceiling"]))
    price = Decimal(str(data["output_price"]))
    input_cost = Decimal(0)
    plans = []
    for calls, size in enumerate(data["request_bytes"], 1):
        # See imikwon/core.py Budget.reserve. Each call reserves independently.
        input_cost += (size + 4096) * ceiling
        total = input_cost + calls * data["max_output"] * price
        cap = min(32768, int((budget - input_cost) // (calls * price)))
        plans.append({
            "calls": calls,
            "cumulative_reservation_usd": format(total / 1_000_000, "f"),
            "shortfall_usd": format(max(Decimal(0), total - budget) / 1_000_000, "f"),
            "within_estimated_budget": total <= budget,
            "largest_common_output_cap": cap if cap >= 512 else None,
        })
    final = plans[-1]
    if final["within_estimated_budget"]:
        action = "Confirm rates and actual payload sizes before any request."
    elif final["largest_common_output_cap"] is None:
        action = "Narrow context. Even the minimum output cap exceeds this estimate."
    else:
        action = "Review a lower output cap or smaller context and recalculate request sizes."
    return {
        "plans": plans, "next": action,
        "scope": "Fixed byte estimates. A new draft changes review size. No request or billing guarantee.",
    }
