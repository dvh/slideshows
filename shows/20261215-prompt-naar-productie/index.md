---
marp: true
theme: don
headingDivider: 2
---

<style>
section.chain p { text-align: center; margin-top: 10px; }
section.chain img { max-height: none; }
</style>

# Van prompt naar productie: een compliant-by-design toolchain voor overheids-API's
<!-- _class: title -->
<br/>

Dimitri van Hees
15 december 2026
<!--
- Dimitri van Hees: API-architect, Product Owner developer.overheid.nl
- Mede-eigenaar en bierbrouwer bij Brouwtoren, Nijmegen
-->

## HLA: de repositories achter de keten
<!-- _class: chain -->
![w:1160](./repositories.png)
<!--
- 0:01
- developer.overheid.nl: het ontwikkelaarsportaal van de Nederlandse overheid, met kennisbank, blog, tools en registers
- Standaarden doen er pas toe als developers ze echt toepassen. Daarom is compliance bij ons een keten van gekoppelde tools en registers, geen controle achteraf
- Alles staat op github.com/developer-overheid-nl, een pijl betekent "levert aan"
- De kern: het OSS-register en de tools achter het API-register komen uit bij dezelfde don-checker en adr-rulesets. Lokaal goed is in het register goed
- Grijs is extern: de checker draait op OpenLint, de ADR worden automatisch gesynct vanaf Logius, en onze codegen-templates draaien op OpenAPI Generator
- Het API-register roept de checker aan via de Tools API, het OSS-register draait hem zelf als CLI
- don-site (de kennisbank) staat technisch los. De regels verwijzen er alleen met een link naar, voor de uitleg
- don-static levert de OpenAPI-components aan de OAS Generator en de schema's aan het Schema-register
- De Tools API is zelf gegenereerd met onze codegen-templates
- Het Skills-register verzamelt skills uit marketplaces, plugins en losse skills. Die kunnen overal staan, daarom staan ze niet in beeld. API en website zijn nog open PR's
- De oas-generator en de repo-docs-generator zijn losse tools, ze zitten niet in don-tools
- Niet in beeld: don-infra (deployment) en don-crawler (zoekt publiccode.yml voor het OSS-register)
-->

## Kennisbank
<!-- _class: title -->
<!--
- 0:03
- Richtlijnen, standaarden, tutorials en tools voor iedereen die software bouwt voor de overheid
-->

## Kennisbank: AI-widget
<!-- _class: image -->
![kennisbank-ai](../shared/kennisbank-ai-2026-12.png)
<!--
- Elke regel van de API Design Rules uitgelegd, met voorbeelden in OpenAPI en de linter-regel die erop controleert
- Op elke pagina: bekijk of kopieer als Markdown, kopieer een prompt, open in Claude, ChatGPT of Google
- De prompt verwijst de assistent naar de Markdown-bron
-->

## Kennisbank: Markdown
<!-- _class: image -->
![kennisbank-md](../shared/kennisbank-md-2026-12.png)
<!--
- Elke pagina is ook beschikbaar als Markdown: zet .md achter de URL
- Geen navigatie, geen HTML-ruis: de schone bron voor taalmodellen
-->

## Kennisbank: llms.txt
<!-- _class: image -->
![llms-txt](../shared/llms-txt-2026-12.png)
<!--
- /llms.txt: een index voor taalmodellen, met links naar de Markdown-bronnen
- Vermeldt dat de Markdown de bron is en dat de officiële standaard leidend is
-->

## OSS-register
<!-- _class: title -->

## OSS-register
<!-- _class: image -->
![oss-register](../shared/oss-register-2026-12.png)
<!--
- oss.developer.overheid.nl
- Open source repositories van de Nederlandse overheid, gevoed door publiccode.yml
-->

## OSS-register: details
<!-- _class: image -->
![oss-register-detail](../shared/oss-register-detail-2026-12.png)
<!--
- Voorbeeld: onze eigen OAS Generator, beschrijving en metadata rechtstreeks uit de publiccode.yml
-->

## API-register
<!-- _class: title -->

## API-register
<!-- _class: image -->
![api-register](../shared/api-register-2026-12.png)
<!--
- apis.developer.overheid.nl
- 329 API's, OpenAPI-first: het OpenAPI Document is de registratie
-->

## API-register: details
<!-- _class: image -->
![api-register-detail](../shared/api-register-detail-2026-12.png)
<!--
- ADR-score per API, berekend met dezelfde checker die je lokaal kunt draaien
- Openen in ReDoc, Swagger, Stoplight, Bruno; downloaden als OAS 3.0 of 3.1
-->

## Schema-register
<!-- _class: title -->

## Schema-register
<!-- _class: image -->
![schema-register](../shared/schema-register-2026-12.png)
<!--
- schemas.developer.overheid.nl
- Herbruikbare JSON Schema's, health score, dependencies
- Bèta: $ref tijdens het ontwerpen, kopiëren of bundelen voor productie
-->

## Schema-register: details
<!-- _class: image -->
![schema-register-detail](../shared/schema-register-detail-2026-12.png)
<!--
- Organisation: geïdentificeerd met de TOOI-URI
- Deze hergebruiken we straks in de Events API
-->

## Skills-register
<!-- _class: title -->

## Skills-register
<!-- _class: image -->
![skills-register](../shared/skills-register-2026-12.png)
<!--
- Agent Skills: instructies en naslagmateriaal die je AI-assistent laadt wanneer het relevant is
- Open formaat (agentskills.io): Claude Code, Codex, Cursor, Copilot, Gemini CLI en meer
- 68 skills, te filteren op plugin en organisatie
- Screenshot van de testomgeving: skills-register.don.projects.digilab.network
-->

## Skills-register: details
<!-- _class: image -->
![skills-register-detail](../shared/skills-register-detail-2026-12.png)
<!--
- don-apis: de API-skill. De SKILL.md wijst de agent de weg naar de API Design Rules, tutorials en tools
- Skills zijn informatieve samenvattingen (concept), de officiële standaard is leidend
-->

## Hoe het allemaal samenkomt
<!-- _class: title -->
<!--
- 0:07
- We gaan een API bouwen!
- Eén doorlopend voorbeeld: een Events API
-->

## Verplichte standaarden

- Open Source
- OpenAPI Specification 3.1
- API Design Rules

<!--
- Userstory, in woorden verteld: we gaan een overheids-API bouwen, een Events API. De prompt in het eerste ketendiagram zegt het al
- API Design Rules (ADR): de Nederlandse standaard voor HTTP-API's van de overheid. Elke regel staat met uitleg in de kennisbank en heeft een linter-regel
- Deze drie standaarden gelden voor deze API; de keten zorgt dat er by design aan alle drie wordt voldaan
-->

## Stap 1: vind de API-skill
<!-- _class: chain -->
![w:982](./chain-2.png)
<!--
- Zoek in het Skills-register op API: don-apis
- De skill weet dat een Nederlandse overheids-API aan de API Design Rules moet voldoen, en laadt ze in
- En hij wijst de agent op de build flow (don-tools): OAS Generator, DON Checker, Schema-register, codegen
-->

## Stap 2: vul de input in, samen met AI
<!-- _class: chain -->
![w:1022](./chain-3.png)
<!--
- De agent vraagt wat hij niet zelf kan afleiden
- En zoekt in het Schema-register naar wat er al is
-->

## Work in progress: Schema Design Rules

- De ADR zeggen hoe een API zich gedraagt, niet wat er in de schema's staat
- Voorbeelden: `title` en `description` verplicht, voorbeelden moeten valideren, bestandsnamen, versionering
- Standaard-extensies voor de Nederlandse overheid, één keer afgesproken: `x-jsonld-type`, `x-unit`
- Doel: schema's die herbruikbaar, geschikt voor AI en productierijp zijn
- De health score van het register wordt op deze regels gebaseerd
- Praat en schrijf mee! Mail naar <d.vanhees@geonovum.nl>
<!--
- De volgende versie van JSON Schema weigert onbekende keywords zonder x-
- Issues op GitHub: Geonovum/KP-APIs, label "WG: Schema design rules"
-->

## input.yaml: hergebruik `Organisation`, met filter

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
- Het enige dat de agent (of jijzelf) hoeft te schrijven
- Organisation geïdentificeerd met de TOOI-URI, gevonden in het Schema-register
- Filters worden queryparameters op de collectie
-->

## Stap 3: genereer het contract
<!-- _class: chain -->
![w:1160](./chain-4.png)

## OAS Generator: bewust een CLI

```sh
npx github:developer-overheid-nl/oas-generator input.yaml -o openapi.json
```

- Agents leven op de command line: tool aanroepen, output lezen, beslissen
- Exit codes en gestructureerde output zijn signalen waar een agent iets mee kan
- Dezelfde tool in de browser: <https://developer-overheid-nl.github.io/oas-generator>

<style scoped>pre { font-size: 0.7em; }</style>
<!--
- Cosmetisch: de CLI leest nu nog JSON, en npm 12 heeft --allow-git=all nodig voor GitHub-packages
-->

## OAS Generator
<!-- _class: image -->
![tool-oas-generator](../shared/tool-oas-generator-2026-12.png)
<!--
- developer-overheid-nl.github.io/oas-generator
- Links: minimale input. Rechts: een complete OpenAPI 3.1-boilerplate
- Dezelfde generator als webapp, voor mensen
-->

## Boilerplate OpenAPI 3.1, standaard ADR-compliant

```yaml
/events:
  get:
    operationId: listEvents
    parameters:
      - name: organiser
        in: query
        schema:
          type: string
    responses:
      "200":
        headers:
          API-Version:
            $ref: …/adr/2.2/common.yaml#/components/headers/API-Version
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/EventCollection"
      "400":
        $ref: …/adr/2.2/common.yaml#/components/responses/BadRequest
```

<style scoped>pre { font-size: 0.75em; }</style>
<!--
- … is https://static.developer.overheid.nl/openapi-components
- Zo'n 30 regels erin, ruim 200 regels eruit
- Headers en foutresponses hergebruikt uit de ADR-components
- Collectie verpakt in items, zodat paginering later kan zonder breaking change
-->

## Stap 4: valideer het OpenAPI Document
<!-- _class: chain -->
![w:1160](./chain-5.png)

## DON Checker: API Design Rules
<!-- _class: image -->
![tool-adr-checker](../shared/tool-adr-checker-2026-12.png)
<!--
- developer-overheid-nl.github.io/don-checker/#/adr
- Kies de standaard en de versie, plak of laad een OpenAPI Document
- Elke bevinding linkt naar de documentatie in de kennisbank
- Dezelfde checker, dezelfde regels als de CLI en het API-register
-->

## DON Checker: antwoord op de waarheidsvraag

```sh
npx @developer-overheid-nl/don-checker validate --standard adr --input openapi.json
```

```
Errors (1)
  1. nlgov:include-major-version-in-uri
     message: Include the major version number in the URI.
     path: ["servers","0","url"]
```

- Exit code 1: de agent (of je pipeline) moet itereren
- De generator liet een TODO staan als server-URL, de checker ziet dat
- Gebouwd op OpenLint, de opvolger van Spectral:

```diff
- npx spectral lint openapi.yaml
+ npx openlint lint openapi.yaml
```

<style scoped>pre { font-size: 0.7em; }</style>
<!--
- OpenLint verhuist naar Open Source Europe; Nederland doet mee via developer.overheid.nl, samen met Italië en Duitsland
- Zelfde ruleset-formaat: bestaande rulesets, ook de ADR, werken ongewijzigd
- Aanleiding in juli: gecompromitteerde dependency van Spectral, issues wekenlang onbeantwoord
-->

## Stap 5: van contract naar code
<!-- _class: chain -->
![w:1160](./chain-6.png)

## Codegen-templates: onze eigen smaken

- Open source
- Templates bovenop OpenAPI Generator, zodat de gegenereerde code de ADR volgt
- Node.js, NestJS, Go, Java, Rust en Python
- Requestvalidatie en problem details inbegrepen
- Jij schrijft de businesslogica

```ts
@Get('/events')
listEvents(@Query('organiser') organiser: string | undefined, ...)
  : EventCollection | Promise<EventCollection> | Observable<EventCollection> {
  return this.eventsApi.listEvents(organiser, request, reply);
}
```

<style scoped>pre { font-size: 0.6em; }</style>
<!--
- Node/NestJS is het verst, de andere zijn basisvarianten
-->

## Stap 6: maak het open source
<!-- _class: chain -->
![w:1160](./chain-7.png)

## Repo Docs Generator
<!-- _class: image -->
![tool-repo-docs-generator](../shared/tool-repo-docs-generator-2026-12.png)
<!--
- developer-overheid-nl.github.io/repo-docs-generator
- Eén input, alle standaardbestanden: README.md, SECURITY.md, CONTRIBUTING.md, publiccode.yml, ...
-->

## Repo Docs Generator

```sh
npx github:developer-overheid-nl/repo-docs-generator input.json -o .
```

- README, CONTRIBUTING, CODE_OF_CONDUCT, LICENSE, SECURITY, CHANGELOG
- En een `publiccode.yml`
- Zelfde patroon: de agent verzamelt de input, de generator doet de rest
- Bestaand project? De agent leest de git remote, `openapi.json` en `package.json`

<style scoped>pre { font-size: 0.7em; }</style>

## publiccode.yml: "OAS voor open source repo's"

- Machineleesbare metadata voor software van de publieke sector
- Beheerd door de Europese Commissie
- Naam, beschrijving, licentie, onderhoud, contactpersonen, ondersteunde standaarden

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

<style scoped>pre { font-size: 0.75em; }</style>
<!--
- Repository-URL is fictief
-->

## Nog een keer de DON Checker

```sh
npx @developer-overheid-nl/don-checker@latest \
  validate --standard publiccode --version 0.7 --input publiccode.yml
```

- Zelfde tool, zelfde CLI, andere ruleset
- Wissel de ruleset en het werkt voor alles met regels
- De exit code is het signaal, voor agents én pipelines

<style scoped>pre { font-size: 0.7em; }</style>

## DON Checker: publiccode.yml
<!-- _class: image -->
![tool-publiccode-checker](../shared/tool-publiccode-checker-2026-12.png)
<!--
- developer-overheid-nl.github.io/don-checker/#/publiccode
- Zelfde tool, andere standaard: gevalideerd tegen het officiële publiccode.yml-schema
-->

## Stap 7: publiceer voor hergebruik
<!-- _class: chain -->
![w:1160](./chain-8.png)
<!--
- Push code en documentatie naar code.overheid.nl, onze nieuwe Forgejo-instance. Van daaruit naar het API-register en het OSS-register
- API-register: POST de URL van het OpenAPI Document plus de TOOI-URI van de organisatie. Het OpenAPI Document is de registratie
- Zelfde ruleset als de checker: de ADR-score is voor iedereen zichtbaar
- OSS-register: via de API of per e-mail, we lezen zoveel mogelijk uit publiccode.yml
-->

## Samenvatting
<!-- _class: title -->
<!--
- 0:22
-->

## Tools in the loop

- **Generators** doen het zware, repetitieve werk, en ze zijn deterministisch
- **Validators** beantwoorden de waarheidsvraag: "Voldoet dit?"
- **CLI** is de natuurlijke interface voor agents: een exit code is een signaal om te itereren
- **AI** interpreteert de intentie en orkestreert, het is niet het orakel van de waarheid

## Standaarden zijn het fundament

- Geen AI-agent? Elke stap werkt net zo goed zonder
- Templates, generators en validators bestaan omdat er standaarden bestaan
- Meer standaardisatie → strakkere generators, scherpere validators, minder hallucinaties, minder tokens

## Bedankt!
<!-- _class: title -->
<br/><br/>
Dimitri van Hees
E-mail: <d.vanhees@geonovum.nl>
LinkedIn: <https://www.linkedin.com/in/dimitrivanhees/>
Slides: <https://dvh.github.io/slideshows/20261215-prompt-naar-productie>
Github: <https://github.com/developer-overheid-nl>
