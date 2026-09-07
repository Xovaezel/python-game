import subprocess
import hashlib
import sys  # F401: unused import -> ruff

# B105: hardcoded password string
PASSWORD = "supersecret123"

# B324: use of weak MD5 hash
def hash_it(data):
    return hashlib.md5(data.encode()).hexdigest()

# B602: subprocess call with shell=True (shell injection risk)
def run_cmd(user_input):
    subprocess.run(f"echo {user_input}", shell=True)

# B307: use of eval
def compute(expr):
    return eval(expr)

def add(a: int, b: int) -> int:
    return a + b

result: str = add(1, 2)
