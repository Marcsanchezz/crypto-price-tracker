import time
import requests
from datetime import datetime

# URL de la API pública (No requiere API Key ni datos privados)
API_URL = "https://api.coingecko.com/api/v3/simple/price"

def obtener_precios(monedas=['bitcoin', 'ethereum', 'solana']):
    """Consulta la API pública y devuelve los precios actuales en EUR y USD."""
    params = {
        'ids': ','.join(monedas),
        'vs_currencies': 'eur,usd',
        'include_24hr_change': 'true'
    }
    
    try:
        respuesta = requests.get(API_URL, params=params, timeout=10)
        
        # Comprobamos si la petición fue exitosa (código HTTP 200)
        if respuesta.status_code == 200:
            return respuesta.json()
        else:
            print(f"⚠️ Error en la API: Código {respuesta.status_code}")
            return None
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Error de conexión: {e}")
        return None

def mostrar_pantalla(datos):
    """Muestra los datos en la terminal de forma organizada."""
    if not datos:
        return

    hora_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    print("\n" + "=" * 60)
    print(f" 📈 MONITOR DE MERCADO | {hora_actual}")
    print("=" * 60)
    
    for cripto, valores in datos.items():
        precio_eur = valores.get('eur', 0)
        precio_usd = valores.get('usd', 0)
        cambio_24h = valores.get('eur_24h_change', 0)
        
        # Formato visual según si sube o baja
        flecha = "▲" if cambio_24h >= 0 else "▼"
        
        print(f"  • {cripto.upper():<10}")
        print(f"    Precio   : {precio_eur:,.2f} €  ({precio_usd:,.2f} $)")
        print(f"    Var 24h  : {flecha} {cambio_24h:.2f}%")
        print("-" * 60)

if __name__ == "__main__":
    print("🚀 Iniciando rastreador de precios...")
    datos_cripto = obtener_precios()
    mostrar_pantalla(datos_cripto)