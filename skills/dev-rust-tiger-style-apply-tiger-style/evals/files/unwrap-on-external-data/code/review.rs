// Starter (excerpt)
let cfg = load_config(path).unwrap();
let guard = store.lock().unwrap();
let _ = send(cfg, &guard);
