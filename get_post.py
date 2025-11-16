from beem import Hive
from beem.comment import Comment

# Conectar a un nodo de Hive
hive = Hive(node=["https://api.hive.blog"])

# Obtener un post específico
author = "trinolazala"
permlink = "chichiriviche-venezuela"

# Crear una instancia de Comment
post = Comment(f"@{author}/{permlink}", blockchain_instance=hive)

# Imprimir el post
for key, value in post.items():
    print(f"{key}: {value}")
