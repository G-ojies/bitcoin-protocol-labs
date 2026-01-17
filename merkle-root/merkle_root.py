import hashlib

def double_sha256(data):
    """Bitcoin's standard hashing: SHA256(SHA256(data))"""
    return hashlib.sha256(hashlib.sha256(data).digest()).digest()

def calculate_merkle_root(txids):
    if not txids:
        return None
    
    # Bitcoin processes hashes in Little-Endian (reversed) format
    # We convert hex txids to binary and reverse them
    layer = [bytes.fromhex(txid)[::-1] for txid in txids]
    
    while len(layer) > 1:
        # If the number of hashes is odd, duplicate the last one
        if len(layer) % 2 != 0:
            layer.append(layer[-1])
        
        new_layer = []
        for i in range(0, len(layer), 2):
            # Pair and concatenate
            combined = layer[i] + layer[i+1]
            # Hash the pair
            new_layer.append(double_sha256(combined))
        layer = new_layer
        
    # Reverse back to Big-Endian hex for display
    return layer[0][::-1].hex()

# Example Test (Using actual TXIDs from a Bitcoin block)
if __name__ == "__main__":
    # Sample txids (Block #100,000)
    tx_list = [
        "8c14f0db3df150123e6f3dbbf30f8b955a8249b62ac1d1ff16284aefa3d06d87",
        "fff2525b8931402d0d2922c50705608f75787bd2b87e56995a7bdd0d379702a4"
    ]
    
    root = calculate_merkle_root(tx_list)
    print(f"Calculated Merkle Root: {root}")