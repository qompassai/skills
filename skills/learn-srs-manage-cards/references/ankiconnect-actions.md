# AnkiConnect action map (API version 6)

Every request the bundled `scripts/anki.sh` sends is a JSON body
`{action, version: 6, params}` built with `jq -n --arg/--argjson`
(no string interpolation of user content into JSON) and POSTed with
`curl` to `ANKI_URL` (default `http://localhost:8765` — localhost
by design; see the header comment in the script). The response is
unwrapped as `.result`, or raised as an error when `.error` is
non-null.

| Script action | AnkiConnect verb(s) | Params the script builds | Notes |
|---|---|---|---|
| `sync` | `sync` | — | Triggers Anki's own AnkiWeb sync on the user's account; opt-in per invocation, not needed by the create/read loop |
| `decks` | `deckNamesAndIds` | — | Prints the name→id map |
| `decks --stats` | `deckNamesAndIds`, then `findCards` per deck | `query: deck:"<name>"` and `query: is:due deck:"<name>"` | Emits `{name, id, total, due}` per deck |
| `models` | `modelNames` | — | Use this in preflight to check whether the Anki Markdown note types exist |
| `fields <model>` | `modelFieldNames` | `{modelName}` | Verify field names before authoring for a type |
| `find <query>` | `findNotes` | `{query}` | Anki query syntax, e.g. `deck:Spanish tag:verb`; use before `add` to check duplicates |
| `info <id>…` | `notesInfo` | `{notes: [ids]}` | IDs validated numeric (`require_id`) before use |
| `add` | `addNote` | `{note: {deckName, modelName, fields, tags}}` | Approval-gated (SKILL.md) |
| `add-bulk` | `addNotes` | `{notes: [{deckName, modelName, fields, tags}, …]}` | One note object per element of the input array; approval-gated |
| `update <id>` | `updateNoteFields` | `{note: {id, fields}}` | ID validated numeric; approval-gated |
| `delete <id>…` | `deleteNotes` | `{notes: [ids]}` | IDs validated numeric; approval-gated |
| `due [deck] [--limit N]` | `findCards`, then `cardsInfo` | `query: is:due [deck:"<name>"]`, then `{cards: [ids]}` | Limit validated numeric; default 10; prints `[]` when nothing is due |
| `review <card-id>` | `cardsInfo` | `{cards: [id]}` | ID validated numeric and passed via `jq --argjson` (project cure — upstream interpolated it into the JSON string) |
| `rate <card-id> <1-4>` | `answerCards` | `{answers: [{cardId, ease}]}` | ID and ease (1–4) both validated, both passed via `jq --argjson` (project cure, as above); approval-gated |
| `tags` | `getTags` | — | Full tag list |
| `tags --pattern <str>` | `getTags` | — | Filtered client-side: case-insensitive substring match |

Notes vs cards: `add`/`add-bulk`/`info`/`update`/`delete` operate on
**notes** (Anki's underlying records); `due`/`review`/`rate` operate
on **cards** (the review units a note generates). The script's split
matches Anki's own model.
