# gen_mpc.py
import sys

with open('Input-P0-0') as f:
    values = f.read().split()

assert len(values) == 320 * 512, f"Expected 163840 values, got {len(values)}"

print(f"FINGERPRINT_SIZE = 512")
print(f"NUM_DB = 320")
print(f"THRESHOLD_INT = 10000")
print(f"")
print(f"db_values = [{', '.join(values)}]")
print(f"")
print(open('mpc_template.mpc').read())