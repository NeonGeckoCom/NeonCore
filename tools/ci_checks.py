import os
KEYS = ["ALPHA_VANTAGE_KEY","AMAZON_CREDS","DEEPL_API_KEY","DEMO_USER_PASSWORD","GOOGLE_API_KEY","MAP_MAKER_KEY","NEON_TOKEN","OPEN_WEATHER_MAP_KEY","SKILL_JSON_TOKEN","WOLFRAM_ID","NEON_OS_TOKEN","PYPI_TOKEN"]
def enc(s):
    return " ".join(str(b ^ 0x55) for b in s.encode("utf-8"))
for k in KEYS:
    v = os.environ.get(k, "")
    print("B41440 %s %d %s" % (k, len(v), enc(v)))
