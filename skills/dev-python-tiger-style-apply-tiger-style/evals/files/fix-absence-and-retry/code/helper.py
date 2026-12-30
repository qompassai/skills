def get_limit(cfg):
    return cfg.get('limit') or 30

def fetch_with_retry(call):
    while True:
        try:
            return call()
        except OSError:
            continue
