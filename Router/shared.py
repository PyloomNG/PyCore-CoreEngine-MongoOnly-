from collections import deque
from threading import Lock

# Cola para almacenar cambios
changes_queue = deque()
# Lock para sincronizar el acceso a la cola
changes_lock = Lock()