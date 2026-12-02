---
marp: true
theme: don
headingDivider: 2
---

<style>
section.chain p { text-align: center; margin-top: 10px; }
section.chain img { max-height: none; }
</style>

# From Prompt to Production: A Compliant-by-Design Toolchain for Government APIs
<!-- _class: title -->
<br/>

Dimitri van Hees
FOST Paris / Europe API
December 3, 2026
<!--
Slot: 10:15 - 10:40 (25 minutes), aim for 22 + questions
-->

## Introduction
<!-- _class: image -->
![ptolu](./ptolu.png)
<!--
- Dimitri van Hees: API architect, Product Owner developer.overheid.nl
- Co-owner and beer brewer @ Brouwtoren, Nijmegen
-->

## developer.overheid.nl
<!-- _class: image -->
![home](./home.png)
<!--
- 0:01
- Developer portal of the Dutch government
- One place for everyone who builds software for or within the government
- Knowledge base, blog, tools and registers
- Built in the open: everything on GitHub
- Standards only matter if developers actually apply them
- So we made compliance a chain of connected tools and registries, not a check at the end
-->

## Knowledge Base
<!-- _class: title -->
<!--
- 0:03
- Guidelines, standards, tutorials and tools for everyone who builds software for the government
-->

## Knowledge Base: AI widget
<!-- _class: image -->
![kennisbank-ai](./kennisbank-ai.png)
<!--
- Every rule of the API Design Rules explained, with examples in OpenAPI and the linter rule that checks it
- On every page: view or copy as Markdown, copy a prompt, open in Claude, ChatGPT or Google
- The prompt points the assistant to the Markdown source
-->

## Knowledge Base: Markdown
<!-- _class: image -->
![kennisbank-md](./kennisbank-md.png)
<!--
- Every page is also available as Markdown: add .md to the URL
- No navigation, no HTML noise: the clean source for language models
-->

## Knowledge Base: llms.txt
<!-- _class: image -->
![llms-txt](./llms-txt.png)
<!--
- /llms.txt: an index for language models, linking to the Markdown sources
- States that the Markdown is the source and that the official standard is leading
-->

## Open Source Register
<!-- _class: title -->

## Open Source Register
<!-- _class: image -->
![oss-register](./oss-register.png)
<!--
- oss.developer.overheid.nl
- Open source repositories of the Dutch government, fed by publiccode.yml
-->

## Open Source Register: details
<!-- _class: image -->
![oss-register-detail](./oss-register-detail.png)
<!--
- Example: our own OAS Generator, description and metadata straight from its publiccode.yml
-->

## API Register
<!-- _class: title -->

## API Register
<!-- _class: image -->
![api-register](./api-register.png)
<!--
- apis.developer.overheid.nl
- 329 APIs, OpenAPI-first: the OpenAPI Document is the registration
-->

## API Register: details
<!-- _class: image -->
![api-register-detail](./api-register-detail.png)
<!--
- ADR score per API, computed with the same checker you can run locally
- Open in ReDoc, Swagger, Stoplight, Bruno; download as OAS 3.0 or 3.1
-->

## Schema Register
<!-- _class: title -->

## Schema Register
<!-- _class: image -->
![schema-register](./schema-register.png)
<!--
- schemas.developer.overheid.nl
- Reusable JSON Schemas, health score, dependencies
- Beta: $ref while designing, copy or bundle for production
-->

## Schema Register: details
<!-- _class: image -->
![schema-register-detail](./schema-register-detail.png)
<!--
- Organisation: identified by its TOOI URI
- We will reuse this one in the Events API later
-->

## Skills Register
<!-- _class: title -->

## Skills Register
<!-- _class: image -->
![skills-register](./skills-register.png)
<!--
- Agent Skills: instructions and reference material your AI assistant loads when relevant
- Open format (agentskills.io): Claude Code, Codex, Cursor, Copilot, Gemini CLI and more
- 68 skills, filter by plugin and organisation
- Screenshot from the test environment: skills-register.don.projects.digilab.network
-->

## Skills Register: details
<!-- _class: image -->
![skills-register-detail](./skills-register-detail.png)
<!--
- don-apis: the API skill. Its SKILL.md routes the agent to the API Design Rules, tutorials and tools
- Skills are informative summaries (concept), the official standard is leading
-->

## How it all fits together: let's build an API!
<!-- _class: title -->
<!--
- 0:07
- One example along the way: an Events API
-->

## Mandatory standards

- Open Source
- OpenAPI Specification 3.1
- API Design Rules 2.2

<!--
- User story, told in words: we are going to build a government API, an Events API. The prompt in the first chain diagram says it
- These three standards apply to this API; the chain makes sure all three are met by design
-->

## API Design Rules (ADR)

- The Dutch standard for REST APIs
- Concrete, testable rules, for example:
  - `/core/uri-version`: the major version goes in the URI (`/v1`)
  - `/core/version-header`: return the full version in an `API-Version` header
  - `/core/no-trailing-slash`: no trailing slash in a path
  - `/core/path-segments-kebab-case`: path segments in kebab-case
  - `/core/error-handling/problem-details`: errors as `application/problem+json`
  - `/core/doc-openapi-contact`: contact information is mandatory
  - `/core/publish-openapi`: publish the OpenAPI Document at `/openapi.json`

<!--
- Each rule has an explanation with OpenAPI examples in the knowledge base, and a linter rule that checks it
-->

## Step 1: find the API skill
<!-- _class: chain -->
![w:963](./chain-2.png)
<!--
- Search the Skills Register for API: don-apis
- The skill knows a Dutch government API has to follow the API Design Rules, and loads them
- And it points the agent to the build flow (don-tools): OAS Generator, DON Checker, Schema Register, codegen
-->

## Step 2: fill in the input, together with AI
<!-- _class: chain -->
![w:972](./chain-3.png)
<!--
- The agent asks you what it cannot derive
- And searches the Schema Register for what already exists
-->

## input.yaml: reuse `Organisation`, add a filter

```yaml
oasVersion: '3.1'
title: Events API
description: Events for government developers
contact:
  name: developer.overheid.nl
  # ...
resources:
  - name: event
    plural: events
    filters: [organiser]
    schema:
      title: Event
      type: object
      required: [title, organiser]
      properties:
        title:
          type: string
        organiser:
          $ref: https://static.developer.overheid.nl/.../Organisation.schema.json
```

<style scoped>pre { font-size: 0.75em; }</style>
<!--
- The only thing the agent (or you) has to write
- Organisation identified by its TOOI URI, found in the Schema Register
- Filters become query parameters on the collection
-->

## Work in progress: Schema Design Rules

- The ADR say how an API behaves, not what goes inside its schemas
- Examples: `title` and `description` mandatory, examples must validate, file naming, versioning
- Standard extensions for the Dutch government, agreed upon once: `x-jsonld-type`, `x-unit`
- Goal: schemas that are reusable, fit for AI and production-ready
- The register's health score will be based on these rules
<!--
- Next JSON Schema version rejects unknown keywords without x-
- Issues on GitHub: Geonovum/KP-APIs, label "WG: Schema design rules"
-->

## Step 3: generate the contract
<!-- _class: chain -->
![w:1160](./chain-4.png)

## OAS Generator
<!-- _class: image -->
![tool-oas-generator](./tool-oas-generator.png)
<!--
- developer-overheid-nl.github.io/oas-generator
- Left: minimal input. Right: a complete OpenAPI 3.1 boilerplate
- The web app is for humans; the agent uses the same generator as a CLI
-->

## OAS Generator: a CLI on purpose

```sh
npx github:developer-overheid-nl/oas-generator input.yaml -o openapi.json
```

- Agents live on the command line: call a tool, read the output, decide
- Exit codes and structured output are signals an agent can act on
- The same tool in the browser: <https://developer-overheid-nl.github.io/oas-generator>

<style scoped>pre { font-size: 0.7em; }</style>
<!--
- Cosmetic: the CLI reads JSON today, and npm 12 needs --allow-git=all for GitHub packages
-->

## Boilerplate OpenAPI 3.1, ADR-compliant by default

```yaml
/events:
  get:
    operationId: listEvents
    parameters:
      - { name: organiser, in: query, required: false, schema: { type: string } }
    responses:
      "200":
        headers:
          API-Version: { $ref: "…/adr/2.2/common.yaml#/components/headers/API-Version" }
          Link: { $ref: "…/adr/2.2/common.yaml#/components/headers/Link" }
        content:
          application/json:
            schema: { $ref: "#/components/schemas/EventCollection" }
      "400": { $ref: "…/adr/2.2/common.yaml#/components/responses/BadRequest" }
```

<style scoped>pre { font-size: 0.62em; }</style>

- About 30 lines in, over 200 lines out (shown as YAML, `…` is `https://static.developer.overheid.nl/openapi-components`)
- Headers and error responses reused from the ADR components
<!--
- Collection wrapped in items, so paging can be added without a breaking change
-->

## Step 4: check it
<!-- _class: chain -->
![w:1160](./chain-5.png)

## DON Checker: API Design Rules
<!-- _class: image -->
![tool-adr-checker](./tool-adr-checker.png)
<!--
- developer-overheid-nl.github.io/don-checker/#/adr
- Pick the standard and the version, paste or load an OpenAPI Document
- Every finding links to the documentation in the knowledge base
- Same checker, same rules as the CLI and the API Register
-->

## DON Checker: validators answer the truth question

```sh
npx @developer-overheid-nl/don-checker@latest \
  validate --standard adr --input openapi.json
```

```
Errors (1)
  1. nlgov:include-major-version-in-uri
     message: Include the major version number in the URI.
     path: ["servers","0","url"]
```

- "Does this comply?" is answered by a tool with a fixed set of rules, not by the model
- Exit code 1: the agent (or your pipeline) has to iterate
- The generator left a TODO for the server URL, and the checker catches it

<style scoped>pre { font-size: 0.7em; }</style>

## Built on OpenLint

- Successor of Spectral, moving to Open Source Europe
- The Netherlands is on board via developer.overheid.nl, together with Italy and Germany
- Same ruleset format: existing rulesets, including the ADR, work unchanged
- Next: JSON Schema, so the Schema Design Rules become a ruleset too

```diff
- npx spectral lint openapi.yaml
+ npx openlint lint openapi.yaml
```
<!--
- Trigger in July: compromised dependency of Spectral, issues unanswered for weeks
-->

## The AI fix loop

```diff
- "url": "@TODO: Add server URL"
+ "url": "https://api.developer.overheid.nl/events/v1"
```

```
Diagnostics: 1 (errors 0, warnings 1, info 0, hints 0)
```

- The agent reads the error and the "how to fix" link, fixes, runs the checker again
- Exit code 0: on to the next step
- Same check after every refinement: extra endpoints, filters, fields
- The agent can't get past the rules. It may iterate, it may make mistakes, but it only moves on when the checker says yes
<!--
- Remaining warning: OAS 3.1 not yet on the list, mandatory from January 1
- The URL is fictional
-->

## Step 5: from contract to code
<!-- _class: chain -->
![w:1160](./chain-6.png)

## OpenAPI Generator

- Open source, generates servers and clients from an OpenAPI document
- 50+ languages and frameworks
- Bundle the OpenAPI Document first, so there are no external `$ref`s left

```sh
npx @redocly/cli bundle openapi.json --output openapi.bundled.json

npx @openapitools/openapi-generator-cli generate \
  -i openapi.bundled.json -g typescript-nestjs-server \
  -t ./nestjs-fastify -o ./events-api
```

<style scoped>pre { font-size: 0.65em; }</style>

## Codegen templates: our own flavour

- Templates on top of OpenAPI Generator, so the generated code follows the ADR
- Node.js, NestJS, Go, Java, Rust and Python
- Request validation and problem details included
- You write the business logic

```ts
@Get('/events')
listEvents(@Query('organiser') organiser: string | undefined, ...)
  : EventCollection | Promise<EventCollection> | Observable<EventCollection> {
  return this.eventsApi.listEvents(organiser, request, reply);
}
```

<style scoped>pre { font-size: 0.6em; }</style>
<!--
- Node/NestJS furthest along, the others are basic variants
-->

## Mock API, before writing a single line of logic

```sh
npm run dev-mock
curl -i http://localhost:1338/events
```

```
HTTP/1.1 200 OK
api-version: 1.0.0
link: </events?page=1&perPage=20>; rel="first", </events?page=1&perPage=20>; rel="last"
content-type: application/json; charset=utf-8

{"items":[{"title":"string","organiser":{
  "uri":"https://identifier.overheid.nl/tooi/id/gemeente/gm0518",
  "label":"gemeente Ambt Delden"}}]}
```

- Responses from the examples in the schemas: the reused `Organisation` brings real ones
- ADR headers included, request validation stays on
- Front-end and consumers can start right away

<style scoped>pre { font-size: 0.6em; }</style>

## Step 6: make it open source
<!-- _class: chain -->
![w:1160](./chain-7.png)

## Repo Docs Generator
<!-- _class: image -->
![tool-repo-docs-generator](./tool-repo-docs-generator.png)
<!--
- developer-overheid-nl.github.io/repo-docs-generator
- One input, all standard files: README.md, SECURITY.md, CONTRIBUTING.md, publiccode.yml, ...
-->

## Repo Docs Generator

```sh
npx github:developer-overheid-nl/repo-docs-generator input.json -o .
```

- README, CONTRIBUTING, CODE_OF_CONDUCT, LICENSE, SECURITY, CHANGELOG
- And a `publiccode.yml`
- Same pattern: the agent collects the input, the generator does the rest
- Existing project? The agent reads the git remote, `openapi.json` and `package.json`

<style scoped>pre { font-size: 0.7em; }</style>

## publiccode.yml: "OAS for open source repositories"

- Machine-readable metadata for public sector software
- Collaboration with the EU, Italy and Brussels
- Name, description, license, maintenance, contacts, standards it supports

```yaml
publiccodeYmlVersion: "0.7"
name: Events API
url: https://github.com/developer-overheid-nl/events-api
softwareType: standalone/backend
developmentStatus: beta
legal:
  license: EUPL-1.2
maintenance:
  type: internal
```

<style scoped>pre { font-size: 0.6em; }</style>
<!--
- Repository URL is fictional
-->

## DON Checker: publiccode.yml
<!-- _class: image -->
![tool-publiccode-checker](./tool-publiccode-checker.png)
<!--
- developer-overheid-nl.github.io/don-checker/#/publiccode
- Same tool, other standard: validated against the official publiccode.yml schema
-->

## DON Checker, again

```sh
npx @developer-overheid-nl/don-checker@latest \
  validate --standard publiccode --version 0.7 --input publiccode.yml
```

- Same tool, same CLI, other ruleset
- Swap the ruleset, and it works for anything with rules
- Exit code is the signal, for agents and pipelines alike

<style scoped>pre { font-size: 0.7em; }</style>

## The AI fix loop, again

- Invalid: the agent fixes `publiccode.yml` and runs the checker again
- Valid: ready to publish
- Exactly the same loop as for the API: one pattern, many standards

## Step 7: publish for reuse
<!-- _class: chain -->
![w:1160](./chain-8.png)
<!--
- API Register: POST the URL of the OpenAPI Document plus the TOOI URI of the organisation. The OpenAPI Document is the registration
- Same ruleset as the checker: the ADR score is visible to everyone
- OSS Register: via the API or by e-mail, we read as much as possible from publiccode.yml
-->

## Summary
<!-- _class: title -->
<!--
- 0:22
-->

## The whole chain
<!-- _class: chain -->
![w:1160](./chain-9.png)

## Tools in the loop

- **Generators** do the heavy, repetitive work, and they are deterministic
- **Validators** answer the truth question: "Does this comply?"
- **CLI** is the natural interface for agents: an exit code is a signal to iterate
- **AI** interprets intent and orchestrates, it is not the oracle of truth

## Standards are the foundation

- No AI agent? Every step works just as well without one
- Templates, generators and validators exist because standards exist
- More standardisation → tighter generators, sharper validators, fewer hallucinations, less token spend

## Thank you!
<!-- _class: title -->
<br/><br/>
Dimitri van Hees
E-mail: <d.vanhees@geonovum.nl>
LinkedIn: <https://www.linkedin.com/in/dimitrivanhees/>
Slides: <https://dvh.github.io/slideshows/20261203-fost>
Github: <https://github.com/developer-overheid-nl>
