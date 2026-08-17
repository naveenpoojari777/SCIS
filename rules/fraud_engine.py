from rules.duplicate_billing import detect_duplicate_billing
from rules.duplicate_lab_tests import detect_duplicate_lab_tests
from rules.duplicate_medicines import detect_duplicate_medicines


def run_all_rules():

    results = {}

    results["duplicate_billing"] = detect_duplicate_billing()

    results["duplicate_lab_tests"] = detect_duplicate_lab_tests()

    results["duplicate_medicines"] = detect_duplicate_medicines()

    return results


def print_summary(results):

    print("\n" + "=" * 80)
    print("SMART CLAIMS INTELLIGENCE SYSTEM")
    print("FRAUD DETECTION SUMMARY")
    print("=" * 80)

    duplicate_billing = results["duplicate_billing"]
    duplicate_labs = results["duplicate_lab_tests"]
    duplicate_medicines = results["duplicate_medicines"]

    billing_leakage = sum(x["leakage"] for x in duplicate_billing)
    lab_leakage = sum(x["leakage"] for x in duplicate_labs)
    medicine_leakage = sum(x["leakage"] for x in duplicate_medicines)

    print(f"\nDuplicate Bills        : {len(duplicate_billing)}")
    print(f"Duplicate Lab Tests    : {len(duplicate_labs)}")
    print(f"Duplicate Medicines    : {len(duplicate_medicines)}")

    print("\nEstimated Leakage")

    print(f"Duplicate Billing      : ₹{billing_leakage:,.2f}")
    print(f"Duplicate Lab Tests    : ₹{lab_leakage:,.2f}")
    print(f"Duplicate Medicines    : ₹{medicine_leakage:,.2f}")

    total = billing_leakage + lab_leakage + medicine_leakage

    print("-" * 80)
    print(f"TOTAL POTENTIAL LEAKAGE : ₹{total:,.2f}")
    print("=" * 80)


if __name__ == "__main__":

    results = run_all_rules()

    print_summary(results)