# Aariv Patel

I'm a contributor with write access to [Git Town](https://github.com/git-town/git-town). I also build Mac apps for developers who work with AI coding agents.

## Maintaining Git Town

I review community pull requests, triage issues and work on the commands people use to manage branches.

- I added [`git town propose --draft`](https://github.com/git-town/git-town/pull/6360) so you can open a draft pull request from the terminal.
- I fixed a [sync bug](https://github.com/git-town/git-town/pull/6342) that could silently discard changes from `main`. Git Town now stops and shows the conflict instead.

[My merged pull requests](https://github.com/git-town/git-town/pulls?q=is%3Apr+is%3Amerged+author%3Adraarivpatel-ui) · [Contributor credits in v24.3.0](https://github.com/git-town/git-town/releases/tag/v24.3.0)

## GitHub stats

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stats/overview-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/stats/overview-light.svg">
  <img src="assets/stats/overview-light.svg" alt="GitHub stats showing contributions over the past year, merged pull requests in other projects, published advisories, current streak and busiest day">
</picture>

## Featured projects

<table>
<tr>
<td align="center" valign="top" width="50%">
<a href="https://github.com/draarivpatel-ui/wasitme"><img src="assets/new/wasitme-card.jpg" width="360" alt="The wasitme site: Was it me, or the model?"></a><br>
<b><a href="https://github.com/draarivpatel-ui/wasitme">wasitme</a></b><br>
Was it me, or the model? A timeline of what changed in your Claude Code and Codex sessions.<br>
<a href="https://draarivpatel-ui.github.io/wasitme/">Try it</a> · <a href="https://draarivpatel-ui.github.io/wasitme/#film">Launch film</a>
</td>
<td align="center" valign="top" width="50%">
<a href="https://github.com/draarivpatel-ui/leadline"><img src="assets/new/leadline-card.jpg" width="360" alt="Leadline showing a night of sleep with its stages drawn as depth"></a><br>
<b><a href="https://github.com/draarivpatel-ui/leadline">Leadline</a></b><br>
A viewer for EEG and sleep recordings that runs in the browser and never uploads the file. Not for diagnosis.<br>
<a href="https://aariv.xyz/leadline/">Try it</a> · <a href="https://github.com/draarivpatel-ui/leadline/releases/tag/v0.1.0">Launch film</a>
</td>
</tr>
</table>

## More tools

**[PiiScrub](https://github.com/draarivpatel-ui/piiscrub)**
Replaces sensitive details in a prompt with consistent placeholders, then restores them in the response. Both steps run locally in your browser.

**[sentinel-lint](https://github.com/draarivpatel-ui/sentinel-lint)**
Checks GitHub Actions workflows, MCP configs, AI agent instruction files and Dockerfiles for security problems, with results for GitHub code scanning. [On the GitHub Marketplace](https://github.com/marketplace/actions/sentinel-lint)

**[Regatta](https://github.com/draarivpatel-ui/regatta)**
Runs several AI coding agents at once on macOS, with safety rails for operations that change a repository.

**[Armillary](https://github.com/draarivpatel-ui/armillary)**
A local-first Mac app that keeps the session history of every AI coding agent you use in one place.

**[Busyholm](https://github.com/draarivpatel-ui/busyholm)**
A papercut river island along the bottom of your screen that grows as your AI coding agents work.

**[Stillfield](https://github.com/draarivpatel-ui/stillfield)**
Screens videos, GIFs and web pages for flashing that can trigger seizures. A screen, not a certification. [Try it](https://aariv.xyz/stillfield/)

**[Foldertrail](https://github.com/draarivpatel-ui/foldertrail)**
Turns a Garmin BaseCamp library into GPX files in the same folders, in the browser. The source is published for reference.

## Open source contributions

I [proposed a fix](https://github.com/MikeMcl/decimal.js/pull/278#issuecomment-7816613934) for an undefined variable that stopped a decimal.js test from running. The maintainer [applied the fix separately](https://github.com/MikeMcl/decimal.js/commit/8cff64998e1f46101fbb5166f5bef9669c9ced87) so the slow test could stay outside the main suite.

<details>
<summary>Other projects that have merged my work</summary>

Outside Git Town, I've had pull requests merged into projects including [sharkdp/bat](https://github.com/sharkdp/bat), [pypa/pipenv](https://github.com/pypa/pipenv), [ratatui/ratatui](https://github.com/ratatui/ratatui), [valyala/fasthttp](https://github.com/valyala/fasthttp), [goreleaser/goreleaser](https://github.com/goreleaser/goreleaser), [assimp/assimp](https://github.com/assimp/assimp), [rs/zerolog](https://github.com/rs/zerolog), [reduxjs/redux-toolkit](https://github.com/reduxjs/redux-toolkit), [centrifugal/centrifugo](https://github.com/centrifugal/centrifugo), [lostisland/faraday](https://github.com/lostisland/faraday), [apache/iggy](https://github.com/apache/iggy), [fabricjs/fabric.js](https://github.com/fabricjs/fabric.js), [vueuse/vueuse](https://github.com/vueuse/vueuse), [urfave/cli](https://github.com/urfave/cli), [go-task/task](https://github.com/go-task/task), [TanStack/virtual](https://github.com/TanStack/virtual), [yahoo/serialize-javascript](https://github.com/yahoo/serialize-javascript), [agronholm/sqlacodegen](https://github.com/agronholm/sqlacodegen), [gocarina/gocsv](https://github.com/gocarina/gocsv), [harttle/liquidjs](https://github.com/harttle/liquidjs), [nih-at/libzip](https://github.com/nih-at/libzip), [kpdecker/jsdiff](https://github.com/kpdecker/jsdiff), [pyinfra-dev/pyinfra](https://github.com/pyinfra-dev/pyinfra), [go-playground/validator](https://github.com/go-playground/validator), [erkamyaman/rust-anything](https://github.com/erkamyaman/rust-anything), [Gaurav-Gosain/tuios](https://github.com/Gaurav-Gosain/tuios), [gptme/gptme](https://github.com/gptme/gptme), [spencermountain/compromise](https://github.com/spencermountain/compromise), [YouROK/TorrServer](https://github.com/YouROK/TorrServer) and [signintech/gopdf](https://github.com/signintech/gopdf).

</details>

## Security research

I report issues privately and link to advisories only after maintainers publish them. My public reporter credits include [Vue I18n](https://github.com/intlify/vue-i18n/security/advisories/GHSA-8372-hg7c-8476), [goja](https://github.com/dop251/goja/security/advisories/GHSA-99v7-w4pm-qq65), [tinyhttp](https://github.com/tinyhttp/tinyhttp/security/advisories/GHSA-2hj5-wq4x-72gm) and [TeamPass](https://github.com/nilsteampassnet/TeamPass/security/advisories/GHSA-q8c5-7v66-2cwp).

[All published advisories](data/advisories.json) · [pyssrfcage](https://github.com/draarivpatel-ui/pyssrfcage)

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
