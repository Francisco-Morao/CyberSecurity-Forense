
import hashlib
import sys

# -------------------------
# Configuration (change if needed)
# -------------------------
candidate   = "TheByteOf78"
seed_known  = "6b508266ad2ab9fd7fef0ecfca4b9d874ed3e0362bbf92cf2b269b0f632f452b"
n           = 76                       # current n in seed.txt
TS          = "1758589201"             # timestamp string used in backup password
# -------------------------

def sha256_hex(text: str) -> str:
    return hashlib.sha256(text.encode('utf-8')).hexdigest()

def sha_iter_text(s: str, k: int) -> str:
    cur = s
    for _ in range(k):
        cur = sha256_hex(cur)
    return cur

def main():
    # compute sha^n(candidate)
    computed = sha_iter_text(candidate, n)
    print(f"sha^{n}(candidate) = {computed}")
    print(f"seed_known         = {seed_known}")
    match = (computed == seed_known)
    print("MATCH?", match)

    if not match:
        print("\nNot matching — second script will not be applied.")
        # Exit with non-zero to indicate failure if you want:
        sys.exit(1)

    # If matched, run the "second script" logic:
    # seed_before = sha^(n-1)(candidate)
    if n <= 0:
        print("n must be >= 1 to compute seed_before (sha^(n-1)).")
        sys.exit(2)

    seed_before = sha_iter_text(candidate, n-1)
    backup_pass = sha256_hex(seed_before + TS)

    print(f"seed_before (sha^{n-1}): {seed_before}")
    print(f"BACKUP_PASS: {backup_pass}")

    # Optionally: return success code 0
    sys.exit(0)

if __name__ == "__main__":
    main()
