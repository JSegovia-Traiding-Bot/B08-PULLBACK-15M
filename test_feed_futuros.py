import requests

PROTO = "https" + ":" + "//"
ACTIVOS = [
    "BTCUSDT", "ETHUSDT", "SOLUSDT", "BNBUSDT", "ADAUSDT",
    "ATOMUSDT", "UNIUSDT", "NEARUSDT", "LINKUSDT", "DOTUSDT",
    "AVAXUSDT", "OPUSDT", "ZECUSDT", "APTUSDT", "LTCUSDT"
]

def probar_gateio():
    print("=== PRUEBA 1: GATE.IO FUTUROS PERPETUOS USDT-M ===")
    ok_count = 0
    for sym in ACTIVOS:
        contrato = sym.replace("USDT", "_USDT")
        url = PROTO + "/".join(["api.gateio.ws", "api", "v4", "futures", "usdt", "candlesticks"])
        try:
            r = requests.get(url, params={"contract": contrato, "interval": "15m", "limit": 950}, timeout=15)
            if r.status_code == 200:
                data = r.json()
                print(f"[OK] {contrato}: HTTP 200 | Velas recibidas: {len(data)} | Ultimo cierre: {data[-1].get('c')}")
                if len(data) >= 900:
                    ok_count += 1
            else:
                print(f"[FAIL] {contrato}: HTTP {r.status_code} | {r.text[:100]}")
        except Exception as e:
            print(f"[ERR] {contrato}: {e}")
    print(f"RESULTADO GATE.IO: {ok_count}/{len(ACTIVOS)} contratos listos (>=900 velas).\n")

def probar_kucoin():
    print("=== PRUEBA 2: KUCOIN FUTUROS PERPETUOS USDT-M ===")
    ok_count = 0
    for sym in ACTIVOS:
        ksym = "XBTUSDTM" if sym == "BTCUSDT" else sym + "M"
        url = PROTO + "/".join(["kucoin.com", "api", "v1", "kline", "query"])
        try:
            r = requests.get(url, params={"symbol": ksym, "granularity": 15}, timeout=15)
            if r.status_code == 200:
                data = r.json().get("data", [])
                print(f"[OK] {ksym}: HTTP 200 | Velas recibidas: {len(data)}")
                if len(data) >= 200:
                    ok_count += 1
            else:
                print(f"[FAIL] {ksym}: HTTP {r.status_code}")
        except Exception as e:
            print(f"[ERR] {ksym}: {e}")
    print(f"RESULTADO KUCOIN: {ok_count}/{len(ACTIVOS)} contratos respondieron.\n")

if __name__ == "__main__":
    probar_gateio()
    probar_kucoin()
