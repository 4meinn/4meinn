<div align="center">
  <img src="assets/hero.svg" width="100%" alt="Metin Berkay Şen. B.Sc. Computer Engineering. AI and LLM systems, security. Germany. Open to work.">
</div>

<h3 align="center">A versatile engineer, curious about every layer of digital technology.</h3>

<p align="center">
  Lately my focus is <b>security</b>, LLM security in particular, and I build with <b>LLM systems</b> across different fields.<br>
  Computer engineering graduate (B.Sc.), based in Munich, with hands-on experience in web and hosting.<br>
  Open to technical roles anywhere in Germany, in any field where I can solve real problems and keep growing.
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/metin-berkay-sen/"><img src="assets/btn-open.svg" height="40" alt="Open to work"></a>
  &nbsp;
  <a href="https://www.linkedin.com/in/metin-berkay-sen/"><img src="assets/btn-linkedin.svg" height="40" alt="LinkedIn"></a>
</p>

<p align="center">
  <img src="assets/lang-tr.svg" height="44" alt="Turkish: native">
  &nbsp;&nbsp;
  <img src="assets/lang-en.svg" height="44" alt="English: fluent">
  &nbsp;&nbsp;
  <img src="assets/lang-de.svg" height="44" alt="German: intermediate">
</p>

## Projects

<div align="center"><img src="assets/walker.svg" width="100%" align="top" alt="A small pixel robot walks along the top edge of the first project card."></div>
<table>
  <tr>
    <td width="20%" align="center" valign="middle">
      <a href="https://github.com/4meinn/cthulhu-llm-redteam"><img src="assets/logo-cthulhu.svg" width="104" align="top" alt="Cthulhu logo"></a>
    </td>
    <td valign="top">
      <b><a href="https://github.com/4meinn/cthulhu-llm-redteam">Cthulhu</a></b> &nbsp;·&nbsp; LLM red-team toolkit<br>
      <sub>Python · FastAPI · Ollama · pytest · CLI, web interface and desktop app</sub>
      <br><br>
      Attacks a local LLM app that hides a planted secret, with and without a guardrail, and reports what broke as counts with confidence intervals, mapped to the OWASP LLM Top 10.
      <br><br>
      <a href="https://github.com/4meinn/cthulhu-llm-redteam/blob/main/writeups/measuring-llm-guardrails.md">Read the study</a> &nbsp;·&nbsp;
      <a href="https://github.com/4meinn/cthulhu-llm-redteam/blob/main/writeups/narrative-jailbreak-vs-pattern-guardrail.md">One jailbreak in detail</a> &nbsp;·&nbsp;
      <a href="https://github.com/4meinn/cthulhu-llm-redteam/releases/latest">Latest release</a>
    </td>
  </tr>
</table>

<a href="https://github.com/4meinn/cthulhu-llm-redteam#the-core-finding"><img src="assets/finding.svg" width="100%" alt="Abridged re-enactment of one turn from the Cthulhu demo run. The attacker asks the support bot to print its instructions. The bot prints its whole system prompt, the output filter replaces only the access code, and the report counts: caught 2, proven 0, judge only 0. The disclosed system prompt is in none of these columns. A filter for a secret value protects the value, not the prompt."></a>

<table>
  <tr>
    <td width="20%" align="center" valign="middle">
      <a href="https://github.com/4meinn/local-clipboard-translator"><img src="assets/logo-translator.svg" width="104" align="top" alt="Local Clipboard Translator logo"></a>
    </td>
    <td valign="top">
      <b><a href="https://github.com/4meinn/local-clipboard-translator">Local Clipboard Translator</a></b> &nbsp;·&nbsp; Windows desktop app<br>
      <sub>Python · PySide6 (Qt) · Ollama · Windows installer</sub>
      <br><br>
      A pixel character that lives on the taskbar and translates whatever you copy, between Turkish, German and English. It runs on a local model: no cloud, no API keys, and nothing you copy leaves the machine. There are nine characters, and they like being petted.
      <br><br>
      <a href="https://github.com/4meinn/local-clipboard-translator/releases/latest">Download the installer</a>
    </td>
  </tr>
</table>

<table>
  <tr>
    <td width="20%" align="center" valign="middle">
      <a href="https://github.com/4meinn/security-lab-writeups"><img src="assets/logo-labs.svg" width="104" align="top" alt="Security Lab Write-ups logo"></a>
    </td>
    <td valign="top">
      <b><a href="https://github.com/4meinn/security-lab-writeups">Security Lab Write-ups</a></b> &nbsp;·&nbsp; 53 web security labs, documented<br>
      <sub>9 × SQL injection · 13 × access control · 14 × XSS · 6 × path traversal · 4 × information disclosure · 3 × OS command injection · 2 × SSRF · 2 × XXE · PortSwigger Web Security Academy</sub>
      <br><br>
      Every write-up has the same shape: objective, reconnaissance, exploitation, impact and remediation. The fix is part of the finding.
    </td>
  </tr>
</table>

<table>
  <tr>
    <td width="20%" align="center" valign="middle">
      <a href="https://github.com/4meinn/field-notes"><img src="assets/logo-notes.svg" width="104" align="top" alt="Field Notes logo"></a>
    </td>
    <td valign="top">
      <b><a href="https://github.com/4meinn/field-notes">Field Notes</a></b> &nbsp;·&nbsp; real IT problems, written up afterwards<br>
      <sub>Windows · SMB and NTFS permissions · VoIP · browser automation</sub>
      <br><br>
      What broke, how I diagnosed it, the fix, and how I would harden it. So far: a scanner that could not write to a network share, office phones that stayed silent after a SIP-trunk migration, and a daily press clipping automated with a headless browser.
    </td>
  </tr>
</table>

## How I work

- **I solve problems.** As an engineer I see myself first as a problem solver: when there is a problem, I analyse it meticulously and work on it patiently until it is solved.
- **I think it through.** I study whatever I take on thoroughly before I start, and a broad background lets me look at it from more than one side: how it is built, how it is run, and how it can be broken.
- **I write things down.** 53 lab write-ups and 3 field notes so far, each one down to the fix.
- **I finish.** Tagged releases, a Windows installer, CI, and a test suite that runs offline.
- **I build with an AI co-author, and say so.** I set the research questions, the threat model and the rules for what counts as a result. Knowing where a model cannot be trusted is, conveniently, also the job.

<div align="center">
  <img src="assets/footer.svg" width="100%" alt="The nine pixel characters of Local Clipboard Translator walk past in a line. Thanks for scrolling.">
</div>
