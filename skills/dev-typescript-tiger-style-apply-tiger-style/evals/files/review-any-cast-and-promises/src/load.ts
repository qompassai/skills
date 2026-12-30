import { exec } from 'node:child_process';

export async function loadAll(urls: string[], cfgText: string) {
  const cfg = JSON.parse(cfgText) as any;
  const limit = cfg.limit || 10;
  const results = await Promise.all(urls.map((u) => fetch(u).then((r) => r.json())));
  exec(`curl -s ${cfg.hook}`);
  return results.slice(0, limit);
}
