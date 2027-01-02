# Aariv Patel

I find and fix bugs and security problems in open source projects, and I'm a contributor with write access to [Git Town](https://github.com/git-town/git-town). I also build Mac apps for developers who work with AI coding agents.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stats/overview-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/stats/overview-light.svg">
  <img src="assets/stats/overview-light.svg" alt="GitHub stats showing contributions over the past year, merged pull requests in other projects, published advisories, current streak and busiest day">
</picture>

## Fixes in projects people use

| Project | Stars | What changed |
|:--|:--|:--|
| **[Chart.js](https://github.com/chartjs/Chart.js)** | 68k | [Animated charts no longer crash in a background worker.](https://github.com/chartjs/Chart.js/pull/12503) |
| **[bat](https://github.com/sharkdp/bat)** | 62k | [Piped output no longer gets borders and line numbers nobody asked for.](https://github.com/sharkdp/bat/pull/4151) |
| **[Reactive Resume](https://github.com/reactive-resume/reactive-resume)** | 47k | [Tagged PDFs are no longer reported as untagged.](https://github.com/reactive-resume/reactive-resume/pull/4009) |
| **[Black](https://github.com/psf/black)** | 42k | [A <code>code</code> key in <code>pyproject.toml</code> now gives a clear error instead of taking over the run.](https://github.com/psf/black/pull/5748) |
| **[Fabric.js](https://github.com/fabricjs/fabric.js)** | 32k | [One broken image no longer stops the rest of an SVG from loading.](https://github.com/fabricjs/fabric.js/pull/11234) |
| **[pipenv](https://github.com/pypa/pipenv)** | 25k | [Platform and Python version conditions no longer get lost when a package belongs to an extra.](https://github.com/pypa/pipenv/pull/6811) |
| **[urfave/cli](https://github.com/urfave/cli)** | 24k | Commands with a colon, such as <code>db:migrate</code>, now complete in [Bash](https://github.com/urfave/cli/pull/2641) and [fish](https://github.com/urfave/cli/pull/2737). |
| **[fasthttp](https://github.com/valyala/fasthttp)** | 24k | [Login headers are no longer sent in clear text when a site redirects from https to http.](https://github.com/valyala/fasthttp/pull/2636) |
| **[validator](https://github.com/go-playground/validator)** | 20k | [A value that points back to itself no longer hangs validation.](https://github.com/go-playground/validator/pull/1704) |

## Maintaining Git Town

I review community pull requests, triage issues and work on the commands people use to manage branches.

- I added [`git town propose --draft`](https://github.com/git-town/git-town/pull/6360) so you can open a draft pull request from the terminal.
- I fixed a [sync bug](https://github.com/git-town/git-town/pull/6342) that could silently discard changes from `main`. Git Town now stops and shows the conflict instead.

[My merged pull requests](https://github.com/git-town/git-town/pulls?q=is%3Apr+is%3Amerged+author%3Adraarivpatel-ui) · [Contributor credits in v24.3.0](https://github.com/git-town/git-town/releases/tag/v24.3.0)

## Security research

I report problems privately and link to them only after the maintainers publish them. These published advisories credit me as a reporter.

- **[goja](https://github.com/dop251/goja/security/advisories/GHSA-99v7-w4pm-qq65)**, critical. An integer overflow on 32-bit systems could corrupt memory.
- **[Bank-Vaults secrets webhook](https://github.com/bank-vaults/vault-secrets-webhook/security/advisories/GHSA-j86q-rx77-v3rh)**, critical. Someone who could write a Secret could read the webhook's own files and expose its cluster identity.
- **[valkey-operator](https://github.com/hyperspike/valkey-operator/security/advisories/GHSA-7jrm-p9f3-8fc3)**, critical. Clusters without TLS left their internal bus open with no login.
- **GoReleaser**, three advisories. Secrets could end up in logs through [failed Docker builds](https://github.com/goreleaser/goreleaser/security/advisories/GHSA-9r5f-rcwj-xjr9), [retry errors](https://github.com/goreleaser/goreleaser/security/advisories/GHSA-79fr-fm79-p6hc) and [a token type the redaction missed](https://github.com/goreleaser/goreleaser/security/advisories/GHSA-5gw7-cgm7-rvfg).
- **[Vue I18n](https://github.com/intlify/vue-i18n/security/advisories/GHSA-8372-hg7c-8476)**. A visitor could slow a server down through its language fallback.

[All published advisories](data/advisories.json) · [pyssrfcage](https://github.com/draarivpatel-ui/pyssrfcage), my Python guard against requests to private networks

## Featured projects

<table>
<tr>
<td align="center" valign="top" width="50%">
<a href="https://github.com/draarivpatel-ui/sentinel-lint"><img src="assets/new/sentinel-lint-card.jpg" width="360" alt="The sentinel-lint logo, a blue shield, with the kinds of files it checks"></a><br>
<b><a href="https://github.com/draarivpatel-ui/sentinel-lint">sentinel-lint</a></b><br>
Finds security mistakes in GitHub Actions, MCP configs, AI agent instructions, containers, Kubernetes and Terraform. Works offline.<br>
<a href="https://github.com/marketplace/actions/sentinel-lint">GitHub Marketplace</a> · <a href="https://www.npmjs.com/package/sentinel-lint">npm</a>
</td>
<td align="center" valign="top" width="50%">
<a href="https://github.com/draarivpatel-ui/wasitme"><img src="assets/new/wasitme-card.jpg" width="360" alt="The wasitme site: Was it me, or the model?"></a><br>
<b><a href="https://github.com/draarivpatel-ui/wasitme">wasitme</a></b><br>
Was it me, or the model? A timeline of what changed in your Claude Code and Codex sessions.<br>
<a href="https://draarivpatel-ui.github.io/wasitme/">Try it</a> · <a href="https://draarivpatel-ui.github.io/wasitme/#film">Launch film</a>
</td>
</tr>
</table>

## More tools

**[PiiScrub](https://github.com/draarivpatel-ui/piiscrub)**
Replaces sensitive details in a prompt with consistent placeholders, then restores them in the response. Both steps run locally in your browser.

**[Regatta](https://github.com/draarivpatel-ui/regatta)**
Runs several AI coding agents at once on macOS, with safety rails for operations that change a repository.

**[Armillary](https://github.com/draarivpatel-ui/armillary)**
A local-first Mac app that keeps the session history of every AI coding agent you use in one place.

**[Busyholm](https://github.com/draarivpatel-ui/busyholm)**
A papercut river island along the bottom of your screen that grows as your AI coding agents work.

**[Leadline](https://github.com/draarivpatel-ui/leadline)**
A viewer for EEG and sleep recordings that runs in the browser and never uploads the file. Not for diagnosis. [Try it](https://aariv.xyz/leadline/)

**[Stillfield](https://github.com/draarivpatel-ui/stillfield)**
Screens videos, GIFs and web pages for flashing that can trigger seizures. A screen, not a certification. [Try it](https://aariv.xyz/stillfield/)

**[Foldertrail](https://github.com/draarivpatel-ui/foldertrail)**
Turns a Garmin BaseCamp library into GPX files in the same folders, in the browser. The source is published for reference.

## More open source work

I [proposed a fix](https://github.com/MikeMcl/decimal.js/pull/278#issuecomment-7816613934) for an undefined variable that stopped a decimal.js test from running. The maintainer [applied the fix separately](https://github.com/MikeMcl/decimal.js/commit/8cff64998e1f46101fbb5166f5bef9669c9ced87) so the slow test could stay outside the main suite.

<details>
<summary>Other projects that have merged my work</summary>

Outside Git Town, I've had pull requests merged into projects including [ratatui/ratatui](https://github.com/ratatui/ratatui), [openobserve/openobserve](https://github.com/openobserve/openobserve), [unocss/unocss](https://github.com/unocss/unocss), [goreleaser/goreleaser](https://github.com/goreleaser/goreleaser), [assimp/assimp](https://github.com/assimp/assimp), [rs/zerolog](https://github.com/rs/zerolog), [reduxjs/redux-toolkit](https://github.com/reduxjs/redux-toolkit), [centrifugal/centrifugo](https://github.com/centrifugal/centrifugo), [lostisland/faraday](https://github.com/lostisland/faraday), [apache/iggy](https://github.com/apache/iggy), [vueuse/vueuse](https://github.com/vueuse/vueuse), [go-task/task](https://github.com/go-task/task), [TanStack/virtual](https://github.com/TanStack/virtual), [yahoo/serialize-javascript](https://github.com/yahoo/serialize-javascript), [agronholm/sqlacodegen](https://github.com/agronholm/sqlacodegen), [gocarina/gocsv](https://github.com/gocarina/gocsv), [harttle/liquidjs](https://github.com/harttle/liquidjs), [nih-at/libzip](https://github.com/nih-at/libzip), [kpdecker/jsdiff](https://github.com/kpdecker/jsdiff), [pyinfra-dev/pyinfra](https://github.com/pyinfra-dev/pyinfra), [erkamyaman/rust-anything](https://github.com/erkamyaman/rust-anything), [Gaurav-Gosain/tuios](https://github.com/Gaurav-Gosain/tuios), [gptme/gptme](https://github.com/gptme/gptme), [spencermountain/compromise](https://github.com/spencermountain/compromise), [YouROK/TorrServer](https://github.com/YouROK/TorrServer), [signintech/gopdf](https://github.com/signintech/gopdf), [punkpeye/fastmcp](https://github.com/punkpeye/fastmcp), [sparfenyuk/mcp-proxy](https://github.com/sparfenyuk/mcp-proxy), [chartjs/Chart.js](https://github.com/chartjs/Chart.js), [olekukonko/tablewriter](https://github.com/olekukonko/tablewriter), [authorizerdev/authorizer](https://github.com/authorizerdev/authorizer), [superlinked/sie](https://github.com/superlinked/sie), [urfave/negroni](https://github.com/urfave/negroni), [cweill/gotests](https://github.com/cweill/gotests), [Taiko2k/Tauon](https://github.com/Taiko2k/Tauon), [haydenbleasel/ultracite](https://github.com/haydenbleasel/ultracite), [go-fuego/fuego](https://github.com/go-fuego/fuego), [octanejs/octane](https://github.com/octanejs/octane), [sirkirby/unifi-mcp](https://github.com/sirkirby/unifi-mcp), [sunng87/handlebars-rust](https://github.com/sunng87/handlebars-rust), [warmbly/warmbly](https://github.com/warmbly/warmbly), [wormi4ok/evernote2md](https://github.com/wormi4ok/evernote2md), [igorshubovych/markdownlint-cli](https://github.com/igorshubovych/markdownlint-cli), [ohler55/ojg](https://github.com/ohler55/ojg), [horejsek/python-fastjsonschema](https://github.com/horejsek/python-fastjsonschema), [Cotal-AI/Cotal](https://github.com/Cotal-AI/Cotal), [kiki-ki/go-qo](https://github.com/kiki-ki/go-qo), [gofiber/contrib](https://github.com/gofiber/contrib), [marcosschroh/dataclasses-avroschema](https://github.com/marcosschroh/dataclasses-avroschema), [arnodel/golua](https://github.com/arnodel/golua), [FROWNINGdev/orm-lens](https://github.com/FROWNINGdev/orm-lens), [rm-hull/infix](https://github.com/rm-hull/infix), [mazznoer/csscolorparser](https://github.com/mazznoer/csscolorparser), [hslee16/Archy](https://github.com/hslee16/Archy), [laaielichter/Gulliver](https://github.com/laaielichter/Gulliver), [RizgarOzan/playcal](https://github.com/RizgarOzan/playcal), [gluesql/gluesql](https://github.com/gluesql/gluesql) and [k1LoW/tbls](https://github.com/k1LoW/tbls).

Merged lately.

- **handlebars-rust** keeps backslashes in [raw blocks](https://github.com/sunng87/handlebars-rust/pull/837), as handlebars.js does.
- **negroni** serves the [index file of a folder](https://github.com/urfave/negroni/pull/301) from an embedded file system.
- **markdownlint-cli** loads [custom rules written as ES modules](https://github.com/igorshubovych/markdownlint-cli/pull/723).
- **warmbly** waits as long as the [mail server asks](https://github.com/warmbly/warmbly/pull/1636) before it tries again.
- **Cotal** says [“not confirmed”](https://github.com/Cotal-AI/Cotal/pull/14559) when nobody answered, not “refused”.
- **playcal** names the [right line and file](https://github.com/RizgarOzan/playcal/pull/20) for a rejected line.
- **rust-anything** checks a port in a [sandbox](https://github.com/erkamyaman/rust-anything/pull/3247), [records the right input](https://github.com/erkamyaman/rust-anything/pull/3321) and [runs more TypeScript on Node 26](https://github.com/erkamyaman/rust-anything/pull/3334).
- **zerolog** prints [true and false in custom parts](https://github.com/rs/zerolog/pull/882) of the console output.
- **ojg** reports [every match at any depth](https://github.com/ohler55/ojg/pull/443), honors [omitzero](https://github.com/ohler55/ojg/pull/445) and [writes all fields of a struct](https://github.com/ohler55/ojg/pull/448).
- **golua** [loads scripts faster](https://github.com/arnodel/golua/pull/332), [prints faster](https://github.com/arnodel/golua/pull/341) and [saves open files on exit](https://github.com/arnodel/golua/pull/331).
- **dataclasses-avroschema** writes [Pydantic’s string types](https://github.com/marcosschroh/dataclasses-avroschema/pull/1014), such as addresses, instead of failing.
- **csscolorparser** keeps [srgb colors outside the usual range](https://github.com/mazznoer/csscolorparser/pull/17).
- **go-qo** keeps [large whole numbers in JSON exact](https://github.com/kiki-ki/go-qo/pull/143).
- **Gulliver** warns about [columns with the same name](https://github.com/laaielichter/Gulliver/pull/524) and compares [changed values by key](https://github.com/laaielichter/Gulliver/pull/522).
- **Octane** keeps [keyed components](https://github.com/octanejs/octane/pull/3999) when a page from the server comes alive.
- **ultracite** removes [ESLint’s editor settings](https://github.com/haydenbleasel/ultracite/pull/915) when a project moves away from it.
- **python-fastjsonschema** follows [references inside schemas named by a URN](https://github.com/horejsek/python-fastjsonschema/pull/281).
- **unifi-mcp** still warns that an [empty list of clients](https://github.com/sirkirby/unifi-mcp/pull/1435) may be incomplete.
- **infix** reads [products written with a dot](https://github.com/rm-hull/infix/pull/75).
- **Archy** shrinks its [cache after a big cleanup](https://github.com/hslee16/Archy/pull/2107).
- **gofiber/contrib** logs the [right line of code](https://github.com/gofiber/contrib/pull/3021) with zap.
- **evernote2md** reads [text blocks inside text blocks](https://github.com/wormi4ok/evernote2md/pull/173) in every note.
- **Fuego** gives [values of any type](https://github.com/go-fuego/fuego/pull/965) a valid name in the API description.
- **Faraday** sends [JSON for every “+json” type](https://github.com/lostisland/faraday/pull/1833).
- **orm-lens** ignores [changes that are only layout](https://github.com/FROWNINGdev/orm-lens/pull/545) when it compares models.

</details>

## Awards

<table>
<tr>
<td align="center" valign="top">
<a href="https://devpost.com/software/heatwise"><img src="assets/awards/eurekadev-2026-heatwise-2nd.jpg" height="210" alt="EurekaDev 2026 certificate: second place, Coding Track, for HeatWise"></a><br>
<b>2nd Place, Coding Track</b><br>
EurekaDev 2026 for <a href="https://devpost.com/software/heatwise">HeatWise</a>
</td>
<td align="center" valign="top">
<a href="https://devpost.com/software/screentalk-btpo84"><img src="assets/awards/codethecure-2026-screentalk-2nd.jpg" height="210" alt="International CodeTheCure Hackathon 2026 certificate: second place, Prevention and Education, for ScreenTalk"></a><br>
<b>2nd Place, Prevention and Education</b><br>
International CodeTheCure Hackathon 2026 for <a href="https://devpost.com/software/screentalk-btpo84">ScreenTalk</a>
</td>
</tr>
</table>

- **Honorable Mention** at the CSC Winter Sparkathon 2026, for [VentiLab](https://devpost.com/software/ventilab)
- **Honorable Mention, twice** at the Girls Who Code HHS Hackathon 2026, for [Flag Call](https://devpost.com/software/flag-call) and [SourceDesk](https://devpost.com/software/sourcedesk)

More hackathon projects are on [Devpost](https://devpost.com/draarivpatel-ui).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/draarivpatel-ui/draarivpatel-ui/output/github-snake-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/draarivpatel-ui/draarivpatel-ui/output/github-snake.svg">
  <img src="https://raw.githubusercontent.com/draarivpatel-ui/draarivpatel-ui/output/github-snake.svg" alt="A snake animation crossing my GitHub contribution graph">
</picture>
