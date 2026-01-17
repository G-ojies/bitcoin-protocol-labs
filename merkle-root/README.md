# Bitcoin Merkle Root Calculator

This project is a technical implementation of the Merkle Root calculation logic used in the Bitcoin protocol. 

### Features:
- **Double SHA-256:** Uses Bitcoin's standard `hash256` (SHA256 squared).
- **Little-Endian Support:** Correctly handles the byte-reversal required for Bitcoin block headers.
- **Odd-Node Handling:** Implements the duplication logic for unbalanced trees (the "Satoshi flaw").

### How to Run:
```bash
python merkle_root.py
