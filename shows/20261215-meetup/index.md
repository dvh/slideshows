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

## DON landschap anno december 2026

- **Kennisbank** Standaarden en uitleg
- **API-register** API's van de overheid
- **OSS-register** Open source van de overheid
- **OAS Generator** Eenvoudig een `openapi.json`
- **DON Checker** Toetst standaarden
- **Codegen-templates** Van `openapi.json` naar code
- **Repo Docs Generator** Klaar voor open source
- **Schema-register** Herbruikbare JSON schema's
- **Skills-register** Kennis voor AI-agents

<style scoped>
ul { display: grid; grid-template-columns: repeat(3, 1fr); grid-auto-rows: 1fr; gap: 24px; margin: 32px 0 0 !important; padding: 0 !important; }
li { list-style: none; margin: 0; padding: 32px 8px; text-align: center; font-size: 0.75em; background: #e6f0f8; border: 2px solid #017bc6; }
li strong { display: block; margin-bottom: 8px; font-size: 1.2em; color: #154273; }
</style>

## Kennisbank
<!-- _class: title -->

## Kennisbank: AI-widget
<!-- _class: image -->
![kennisbank-ai](../shared/kennisbank-ai-2026-12.png)

## Kennisbank: Markdown
<!-- _class: image -->
![kennisbank-md](../shared/kennisbank-md-2026-12.png)

## Kennisbank: llms.txt
<!-- _class: image -->
![llms-txt](../shared/llms-txt-2026-12.png)

## Registers
<!-- _class: title -->

## HLA anno december 2026
<!-- _class: chain -->
![w:1160](./repositories.png)

## Hoe het allemaal samenkomt: "Bouw een API voor de overheid"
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

## Stap 2: zoek en stem af, samen met AI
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

## Stap 3: vul de input in
<!-- _class: chain -->
![w:1022](./chain-4.png)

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

## Stap 4: genereer het contract
<!-- _class: chain -->
![w:1160](./chain-5.png)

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

## Stap 5: valideer het OpenAPI Document
<!-- _class: chain -->
![w:1160](./chain-6.png)

## DON Checker: API Design Rules
<!-- _class: image -->
![tool-adr-checker](../shared/tool-adr-checker-2026-12.png)
<!--
- developer-overheid-nl.github.io/don-checker/#/adr
- Kies de standaard en de versie, plak of laad een OpenAPI Document
- Elke bevinding linkt naar de documentatie in de kennisbank
- Dezelfde checker, dezelfde regels als de CLI en het API-register
-->

## DON Checker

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

## Stap 6: van `openapi.json` naar code
<!-- _class: chain -->
![w:1160](./chain-7.png)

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

## Stap 7: maak het open source
<!-- _class: chain -->
![w:1160](./chain-8.png)

## Repo Docs Generator

```sh
npx github:developer-overheid-nl/repo-docs-generator input.json -o .
```

- README, CONTRIBUTING, CODE_OF_CONDUCT, LICENSE, SECURITY, CHANGELOG
- En een `publiccode.yml`
- Zelfde patroon: de agent verzamelt de input, de generator doet de rest
- Bestaand project? De agent leest de git remote, `openapi.json` en `package.json`
- Dezelfde tool in de browser: <https://developer-overheid-nl.github.io/repo-docs-generator>

<style scoped>pre { font-size: 0.7em; }</style>

## Repo Docs Generator
<!-- _class: image -->
![tool-repo-docs-generator](../shared/tool-repo-docs-generator-2026-12.png)
<!--
- developer-overheid-nl.github.io/repo-docs-generator
- Eén input, alle standaardbestanden: README.md, SECURITY.md, CONTRIBUTING.md, publiccode.yml, ...
-->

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
- Dezelfde tool in de browser: <https://developer-overheid-nl.github.io/don-checker/#/publiccode>

<style scoped>pre { font-size: 0.7em; }</style>

## DON Checker: publiccode.yml
<!-- _class: image -->
![tool-publiccode-checker](../shared/tool-publiccode-checker-2026-12.png)
<!--
- developer-overheid-nl.github.io/don-checker/#/publiccode
- Zelfde tool, andere standaard: gevalideerd tegen het officiële publiccode.yml-schema
-->

## Stap 8: publiceer voor hergebruik
<!-- _class: chain -->
![w:1160](./chain-9.png)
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
Slides: <https://dvh.github.io/slideshows/20261215-meetup>
Github: <https://github.com/developer-overheid-nl>
