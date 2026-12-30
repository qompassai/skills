// Rules arrive as JSON text from an untrusted upstream feed.
export interface Rule { field: string; equals: string }
export function loadRules(text: string): Rule[] {
  return JSON.parse(text) as Rule[];
}
