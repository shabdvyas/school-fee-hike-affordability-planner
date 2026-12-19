"""School fee projection and affordability check."""
from dataclasses import dataclass

@dataclass
class Child:
    name: str
    current_annual_fee: float
    years_remaining: int
    sibling_discount_percent: float = 0.0

def project(children, hike_percent, one_time_charges=None):
    one_time_charges = one_time_charges or {}
    max_years = max(c.years_remaining for c in children); rows = []
    for year in range(1, max_years + 1):
        total = one_time_charges.get(year, 0.0); detail = {}
        for child in children:
            if year <= child.years_remaining:
                fee = child.current_annual_fee * (1 + hike_percent / 100) ** (year - 1)
                fee *= (1 - child.sibling_discount_percent / 100)
                detail[child.name] = fee; total += fee
        rows.append({"year": year, "total": total, "detail": detail,
                     "monthly_saving": total / 12})
    return rows

def affordability(rows, annual_income, income_growth=8.0):
    result = []
    for row in rows:
        income = annual_income * (1 + income_growth / 100) ** (row["year"] - 1)
        result.append((row["year"], row["total"] / income * 100))
    return result

def inr(x): return f"Rs {x:,.0f}"

def advice(rows, shares):
    tips = []
    worst = max(shares, key=lambda item: item[1])
    tips.append(f"Fees peak at {worst[1]:.1f}% of income in year {worst[0]}.")
    if worst[1] > 20: tips.append("Above ~20% of income: consider a fee buffer fund or school review.")
    tips.append("Save monthly into a liquid/debt fund earmarked only for fees.")
    tips.append("Ask the school for the multi-year hike policy in writing.")
    return tips

def demo():
    children = [Child("Aarav", 145000, 8), Child("Meera", 120000, 11, 10)]
    rows = project(children, hike_percent=8, one_time_charges={1: 40000})
    shares = affordability(rows, annual_income=1_800_000)
    print("=== School Fee Hike Planner ===")
    for row, (_, share) in zip(rows, shares):
        parts = ", ".join(f"{k} {inr(v)}" for k, v in row["detail"].items())
        print(f"Year {row['year']}: total {inr(row['total'])} ({parts}); "
              f"save {inr(row['monthly_saving'])}/month; {share:.1f}% of income")
    print(f"Grand total over {len(rows)} years: {inr(sum(r['total'] for r in rows))}")
    for tip in advice(rows, shares): print("-", tip)

if __name__ == "__main__":
    demo()


# ---------------------------------------------------------------------------
# Practical checklist and reporting helpers
# ---------------------------------------------------------------------------
CHECKLIST = [
    "Ask for written multi-year hike policy",
    "Budget transport, books and activities",
    "Save monthly, not at term start",
    "Use sibling and annual-payment discounts",
    "Keep 1 term fees as buffer",
]

def print_checklist():
    """Print the practical checklist for this tool."""
    print("\nPractical checklist:")
    for index, item in enumerate(CHECKLIST, start=1):
        print(f"  {index}. {item}")

def checklist_progress(done_indexes):
    """Return completion percentage for checklist items marked done."""
    if not CHECKLIST:
        return 100.0
    done = {i for i in done_indexes if 1 <= i <= len(CHECKLIST)}
    return len(done) / len(CHECKLIST) * 100

def validate_positive(label, value):
    """Shared validation helper for future extensions of this tool."""
    if value is None or value <= 0:
        raise ValueError(f"{label} must be positive")
    return value

if __name__ == "__main__":
    print_checklist()
    print(f"Checklist progress (first 2 done): {checklist_progress([1, 2]):.0f}%")
