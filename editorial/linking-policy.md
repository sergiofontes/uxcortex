<img src="../assets/logo_symbol.svg" alt="uxcortex" width="100">

# Linking Policy

Readers can reach the same idea through a discipline, an author, or a work. Follow the [Editorial Guidelines](guidelines.md#01-atomic-knowledge) by keeping one entry for each concept. Record each relationship once so readers can follow it in either direction.

### 01. Stable identifiers

Look for an existing entry before assigning a new ID. Use a unique English ID in kebab-case and save the file as `<id>.md`. In YAML front matter, refer to other entries by ID. In the text, use descriptive Markdown links.

If you rename *Grids* to *Layout grids*, keep `id: grids` and the filename `grids.md`. The title readers see can change without breaking links from other entries.

### 02. Relationship ownership

The entry that explains a relationship records it in its front matter. The [Editorial Taxonomy](taxonomy.md#03-identity-and-relationships) specifies which fields each entry requires. Store each relationship as a list of IDs, include each ID once per list, and preserve the published order of author credits.

| Field | Target type | Entry types that can declare the relationship |
| --- | --- | --- |
| `authors` | `author` | `work`, `framework` |
| `disciplines` | `discipline` | `author`, `work`, `concept`, `research`, `framework`, `tension`, `pattern` |
| `concepts` | `concept` | `work`, `insight`, `research`, `framework`, `tension`, `pattern`, `example`, `case-study`, `personal-note` |
| `sources` | `source` | All types except `source` |
| `works` | `work` | `insight`, `research`, `framework`, `tension`, `personal-note` |
| `related_tensions` | `tension` | `work`, `concept`, `insight`, `pattern` |
| `patterns` | `pattern` | `example`, `case-study` |
| `examples` | `example` | `case-study` |

Sometimes either entry can describe the relationship. If a tension compares two concepts, list them in the tension’s `concepts` field. A backlink lets readers find the comparison from either concept without copying the tension ID into both `related_tensions` lists.

### 03. Indexes and backlinks

A backlink shows which entries point to the one you’re reading. Build indexes and bibliographies from those incoming relationships. Keep suggested reading order and commentary in the text so editors can explain why a particular sequence matters.

The [entry for *Graphic Design: The New Basics*](taxonomy.md#05-one-work-across-disciplines) illustrates how three fields support different paths through the Library.

```yaml
authors: [ellen-lupton, jennifer-cole-phillips]
disciplines: [layout, visual-design]
concepts: [grids]
```

- **Author bibliographies.** Find books in `library/works/books/` whose `authors` list contains the author’s ID. This gives both authors credit without maintaining a separate `books` list on each profile.
- **Discipline indexes.** The book appears under layout and visual design. To include the concept in both indexes, set `disciplines: [layout, visual-design]` on `grids.md` as well. Each entry declares its own disciplines.
- **Concept backlinks.** Readers exploring grids can find the book because its `concepts` list includes `grids`.

### 04. Links in the text

Link the words that tell readers what they’ll find. Use paths relative to the file you’re editing. From `library/works/books/graphic-design-the-new-basics.md`, write `[layout grids](../../concepts/grids.md)` to take readers to the concept. A passing mention in the text does not add an entry to an index.

Use `works` to connect an entry to the Library’s reading notes and `sources` to identify the bibliographic records for the material you consulted. In the text, cite the relevant page, section, or timestamp so readers can [check the original claim](guidelines.md#03-intellectual-traceability).

### 05. Keeping links intact

When you move a file, update relative links to and from it. When you merge duplicates, choose the entry to keep, redirect references to its ID and path, and remove repeated IDs from affected lists.

Before marking an entry as reviewed, check that each ID resolves to exactly one entry of the expected type. Follow the Markdown links, including any section links. Flag missing or ambiguous targets for correction and leave the entry in draft until you can verify them.
