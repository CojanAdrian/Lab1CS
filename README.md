# Laboratory Work no. 1 - Caesar Cipher

Implementation of the Caesar cipher for the Romanian alphabet (n = 31 letters).

- **Task 1.1** - Caesar cipher with one key (shift from 1 to 30)
- **Task 1.2** - Caesar cipher with two keys (shift + keyword of at least 7 letters, used to permute the alphabet)

Letters are coded with Table 2 (A = 0, Ă = 1, Â = 2, ..., Z = 30), not with ASCII/Unicode codes.
Ş and Ţ (with cedilla) are accepted and treated as Ș and Ț.

## How to run

```
python caesar.py
```

Formulas:
- encryption: `c = (x + k) mod 31`
- decryption: `m = (y - k) mod 31`
