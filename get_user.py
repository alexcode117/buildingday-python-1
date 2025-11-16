from beem import Hive
from beem.account import Account

# Conectar a un nodo de Hive
h = Hive(node=["https://api.hive.blog"])

# Obtener información de la cuenta
username = "joheredia21"  

# Crear una instancia de Account
account = Account(username, blockchain_instance=h)

# Imprimir información de la cuenta
for key, value in dict(account).items():
    print(key, ":", value)