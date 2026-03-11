#!/usr/bin/env python3
"""Diffie-Hellman key exchange demo."""
import sys, random
p=int(sys.argv[1]) if len(sys.argv)>1 else 23  # prime
g=int(sys.argv[2]) if len(sys.argv)>2 else 5   # generator
a=random.randint(2,p-2)  # Alice's secret
b=random.randint(2,p-2)  # Bob's secret
A=pow(g,a,p); B=pow(g,b,p)  # public values
sa=pow(B,a,p); sb=pow(A,b,p)  # shared secret
print(f"Public params: p={p}, g={g}")
print(f"Alice: secret={a}, public={A}")
print(f"Bob:   secret={b}, public={B}")
print(f"Shared secret: Alice={sa}, Bob={sb}")
print(f"{'✓ Keys match!' if sa==sb else '✗ Error'}")
