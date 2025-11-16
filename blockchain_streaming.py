from beem.blockchain import Blockchain
from beem import Hive

# Conectar a un nodo de Hive
h = Hive(node=["https://api.hive.blog"])

# Crear una instancia de Blockchain
b = Blockchain(h)

# Para poder probar el código debajo, necesitamos descomentarlo.
# Para ello eliminan los """ y """ al inicio y al final del código.

# Iterar sobre los bloques en tiempo real
"""
print("📡 Escuchando los bloques de Hive...")
for block in b.blocks():
    for key, value in block.items():
        print("\n")
        print(key, ":", value)
"""
    
# Iterar sobre las operaciones en tiempo real
"""
print("📡 Escuchando el stream de Hive...")
for op in b.stream(opNames=["None"]):
    print("\n")
    print(op)
"""
# Si queremos filtrar por opNames=["transfer"] ; opNames=["custom_json"]

# Iterar sobre las transacciones en tiempo real
"""
for block in b.blocks():
    for key, value in block.items():
        if key == "transactions":
            print("📝 Transacciones en el bloque:")
            for tx in value:
                for tx_key, tx_value in tx.items():
                   if tx_key == "operations":
                        print("Operaciones en la transacción:")
                        for op in tx_value:
                            print("\n") 
                            print(" ", op)
"""