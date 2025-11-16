from beem import Hive
from beem.blockchain import Blockchain

# Conectar a un nodo de Hive
h = Hive(node=["https://api.hive.blog"])

# Crear una instancia de Blockchain
b = Blockchain(h)

# Obtener una transacción específica por su ID
txid = "b67312c60e3d5dbaf6924b0af09bbdc96109c00b"

# Obtener la transacción
tx = b.get_transaction(txid)

# Imprimir la transacción
print("📝 Detalles de la transacción:")
for key, value in tx.items():
    print(key, ":", value)
