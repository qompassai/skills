export interface Quota { retries: number; label: string }

export function withDefaults(q: Partial<Quota>): Quota {
  return {
    retries: q.retries || 3,
    label: q.label || 'unnamed',
  };
}

export function parseCount(text: string): number {
  return Number(text);
}
