import subprocess
import sys
from pathlib import Path

scripts = [
    "01_new_invoice.py",
    "02_new_quotation.py",
    "03_add_customer.py",
    "04_add_product.py",
    "05_record_purchase.py",
]

base = Path(__file__).parent

print("=" * 60)
print("CODDY PRO - SELENIUM AUTOMATION")
print("RUNNING ALL 5 MODULES")
print("=" * 60)

results = []

for i, script in enumerate(scripts, 1):
    path = base / script
    print(f"\n{'='*60}\nMODULE {i}/5: {script}\n{'='*60}")

    if not path.exists():
        print("[ERROR] File not found")
        results.append((script, "MISSING"))
        continue

    result = subprocess.run([sys.executable, str(path)])
    status = "PASS" if result.returncode == 0 else f"FAIL (exit {result.returncode})"
    results.append((script, status))

print("\n" + "=" * 60)
print("EXECUTION SUMMARY")
print("=" * 60)
for script, status in results:
    print(f"{script}: {status}")
