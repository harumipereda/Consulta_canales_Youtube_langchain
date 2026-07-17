import os
from dotenv import load_dotenv

# 1. Intentamos cargar el archivo
load_dotenv()

# 2. Revisamos si Python ve algún archivo .env en esta carpeta
print("¿Existe el archivo .env aquí?:", os.path.exists(".env"))

# 3. Revisamos qué tiene la variable
print("Tu API Key leída es:", os.getenv("GEMINI_API_KEY"))