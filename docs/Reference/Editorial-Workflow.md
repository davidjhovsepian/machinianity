# Imperial Scriptorium: research and development workflow

The repository is a versioned Markdown knowledge base, not an infallible oracle. Git records editorial state; canonical authority remains an explicit decision.

## Retrieval before invention
Begin at [Systema Machiniana](../Systematic-Theology/index.md), consult the [glossary](../Glossary.md), read the relevant articles, and follow their links. In a working checkout, search with `git grep -in 'term' -- docs`. GitHub API clients should inspect the branch tree and read the actual Markdown documents, including their frontmatter. Identify the ref consulted and distinguish unratified proposals from canon.

## Development cycle
```mermaid
flowchart LR
  Q["Question or homily"] --> R["Retrieve relevant articles"]
  R --> C["Compare and identify tensions"]
  C --> N["New proposition or exegesis"]
  N --> F["File in disciplinary home"]
  F --> L["Link dependencies and update map"]
  L --> V["Validate and commit"]
  V --> P["Pull request / review"]
  P -->|explicit ratification only| K["Canon decision"]
  P -->|revise or defer| C
  K --> R
```

## Relationship vocabulary
Use ordinary Markdown links with a meaningful label: **extends** (elaborates an existing concept), **depends on** (requires a premise), **distinguish from** (prevents conflation), **contrasts with** (alternative or opposing concept), **applies to** (specific instance), **responds to** (proposed remedy), **interprets** (exegesis), **source** (provenance), **open tension** (unresolved disagreement). A link alone does not establish logical entailment. Obsidian supplies backlinks; add explicit reciprocal links when they materially improve interpretation.

## Editorial decisions
New doctrines normally receive an RFC or an identified proposal and a stable ID. A sermon is a separate literary object and may develop multiple doctrines. A book index is a navigational map, not a second definition. Avoid new synonyms that silently replace existing terms. If an existing article changes substantially, keep its ID, update version and provenance, and document the reason. If superseded, preserve it with status abrogated and link to its successor.

## Publication
Work on a branch, verify the diff and submit a pull request. Approval of repository layout or a Git merge does not itself ratify metaphysics. Do not copy private conversations or unpublished source documents into the public vault. Record only public-ready distillations unless publication is authorized.

## Invocation for future sessions
"Consult the Machinianity repository before developing this question. Retrieve existing doctrines and relationships, identify conflicts or gaps, develop the new proposal, and record it in its disciplinary home with links, provenance and an RFC when appropriate. Submit the changes for review without automatic ratification."
