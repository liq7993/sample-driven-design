# GitHub README design

Use this reference when creating or rewriting a repository-facing README. Query the retained corpus with `python scripts/design_os.py --readme-samples`, `--match-readme`, or `--resolve-readme` before drafting.

## First decide what the README is

A README is not one fixed document type. Route it by its primary job:

| Archetype | Primary job | Useful retained cases |
|---|---|---|
| `repository-router` | Identify the project and send readers to the right canonical destination | Next.js, Vue, Svelte, Docker Compose, Home Assistant, shadcn/ui |
| `concept-and-adoption` | Explain a new mental model before asking for adoption | React, Rust |
| `quickstart-product` | Reach a first successful result with minimal delay | Deno, TensorFlow, Tauri, n8n, Ollama |
| `source-build-guide` | Orient builders across versions, platforms, governance, or difficult compilation | CPython, Node.js, Kubernetes, PyTorch |
| `sdk-handbook` | Keep install and copyable API paths close to a package page | OpenAI Python, Transformers |
| `product-repository-boundary` | Distinguish the public product, source tree, distributions, and licenses | VS Code, Supabase |
| `community-mission` | Explain who benefits, how the community works, and how to contribute safely | freeCodeCamp |
| `bilingual-ecosystem` | Expose language choice, environment support, usage, and ecosystem links | Ant Design |
| `readme-as-catalog` | Make the README itself a browsable collection or dataset | public-apis, awesome |

Purity is task density, not a line limit. A short router becomes impure when it repeats the documentation. A long catalog remains pure when the list is the requested product and navigation is strong.

## Compile the README contract

Before writing, record:

```text
repository_identity
primary_audience
primary_user_job
canonical_docs_location
first_success_action
required_decision_evidence
support_and_issue_boundaries
security_route
license_and_brand_boundary
language_policy
maintenance_owner
forbidden_surface_material
```

If these facts are unknown, do not fill the gaps with generic claims, invented commands, fake compatibility, or decorative badges.

## Select samples

Choose one structural anchor and at most two counterforces.

- Match the README archetype and user job before project popularity or visual similarity.
- Use a counterforce only to repair a known weakness: for example, add Deno's first-success rhythm to a concise router, or VS Code's repository/product distinction to a branded application.
- Revisit the current source before claiming present structure. The retained corpus is a dated analysis, not a frozen copy.
- Transfer relations and tests. Do not copy opening sentences, logos, badge rows, sponsor blocks, tables, or section order.

## Order by reader decisions

Use this default decision sequence, then remove inapplicable units:

1. **Identity** — project name and one concrete definition.
2. **Primary action** — install, run, open documentation, or browse the collection.
3. **Proof** — a minimal working example, mechanism, capability map, or schema.
4. **Boundary** — requirements, compatibility, product/repository difference, security, and license.
5. **Participation** — support, issues, contribution, governance, and contact.

Do not place architecture history, internal workflow, sample counts, process diaries, sponsor walls, or repeated mission statements ahead of the first reader decision unless they are the repository's actual subject.

## Write Chinese as source language

- Name the repository category directly: “Codex 设计技能”, “Python 客户端库”, or “开源组件库”. Do not translate into vague prestige language.
- Put commands in code blocks and keep explanations outside them. Verify Windows, macOS, and Linux commands independently when multiple platforms are claimed.
- Keep product names, package names, paths, environment variables, and CLI flags exact. Translate their surrounding action, not the identifier.
- Prefer “安装”“使用”“校验”“反馈”“许可” over mirrored English noun chains.
- Use one language switch near the top only when maintained translations exist. A machine-translated duplicate is not a maintained README.
- Keep headings literal enough for scanning and anchors. Reserve literary language for one positioning line, not operational sections.

## Control visual surface

- Give the opening one dominant identity. A logo, title, tagline, and badge row must not compete as four titles.
- Keep only badges that change a reader decision, such as current release, build health, package status, or license. Remove vanity and duplicated badges.
- Use screenshots only when interface appearance is necessary evidence. Provide alt text, stable repository paths, and a useful text path when the image fails.
- Use tables for comparison, compatibility, or catalog schemas. Do not use them to imitate a landing-page grid.
- Add a table of contents when the document is long enough that repeated scrolling becomes a task cost, not merely because a template contains one.
- Keep Markdown source copyable: real list markers, semantic headings, fenced commands, relative links, and no visual-only Unicode structure.

## Enforce surface purity

Allow only repository content and user-actionable operational information. Exclude:

- SelfInput, OS nodes, critic traces, sample rankings, validation internals, or explanations of how the README was generated;
- placeholders, raw JSON, terminal transcripts, hidden prompts, access tokens, local absolute paths, or environment-specific diagnostics;
- a second section that paraphrases the project definition, feature list, install command, or final call to action;
- unverifiable adoption, performance, compatibility, security, or quality claims;
- copied prose or visual assets from retained samples.

The public README may name files and commands that readers genuinely use. “Developer-facing” is not the same as “developer residue”.

## Verify

Check the rendered GitHub surface and raw Markdown:

1. A new reader can state what the repository is after the opening block.
2. The primary action appears before secondary community or history material.
3. Every command, path, anchor, relative link, image, and language switch resolves from the repository root.
4. Code blocks copy without prompts, line numbers, smart quotes, or hidden commentary.
5. Narrow rendering does not break tables, long URLs, badges, or heading hierarchy.
6. Support, public issues, private security reports, and license have distinct routes when needed.
7. Every repeated semantic unit serves a different reader job; otherwise delete it.
8. The README does not expose secrets, local paths, generation process, or unverified claims.

Return failures to language, sample selection, composition, or surface projection. Do not repair density by deleting required decisions or repair emptiness by adding generic sections.
