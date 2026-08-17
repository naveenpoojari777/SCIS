from services.rule_utils import load_claims
from services.rule_utils import load_bill_items

claims = load_claims()

print("="*70)

print("TOTAL CLAIMS")

print("="*70)

print(len(claims))

print()

print(claims[0])

items = load_bill_items()

print()

print("="*70)

print("TOTAL BILL ITEMS")

print("="*70)

print(len(items))

print()

print(items[0])