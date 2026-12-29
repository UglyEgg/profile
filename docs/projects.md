<header class="page-intro"><p class="eyebrow">Projects</p><h1>Things I’ve built.</h1><p class="page-lead">Desktop tools, systems software, and a few experiments. Each starts with something I wanted to work better.</p></header>

<section aria-labelledby="desktop-title">
  <div class="section-heading"><h2 id="desktop-title">On the Linux desktop</h2><span class="section-note">Useful tools, close at hand.</span></div>
  <article class="project-detail" id="kairna">
    <div><p class="eyebrow">Images &amp; archives</p><h3 id="dwarfsctl">Kairna</h3><p>Create, browse, and extract DwarFS, SquashFS, and EROFS images. Mount an image read-only in Dolphin and it appears in Places, ready to open from other applications.</p><p>In Kairna, search for files, preview photos, or compare two images, even when they use different formats.</p><p class="project-meta">C++ · Qt 6 · KDE Frameworks</p><div class="project-links"><a href="https://kairna.entropy.quest/">Website &amp; downloads <span aria-hidden="true">↗</span></a><a href="https://github.com/UglyEgg/kairna">Source</a></div>
      <button class="case-study-trigger" id="kairna-case-study-trigger" type="button" aria-haspopup="dialog" hidden>Read the case study</button>
      <details class="case-study-fallback" id="kairna-case-study-fallback">
        <summary>Read the case study</summary>
        <section class="case-study-text prose" aria-labelledby="kairna-case-study">
          <h4 id="kairna-case-study">Making compressed images feel native in KDE</h4>
          <p>I started Kairna as DwarFSctl, with a simple goal. Opening a compressed filesystem image in KDE Plasma should feel as familiar as opening a folder. I moved the backend from Rust to C++ so it could read and extract images through the upstream DwarFS libraries. Keeping Rust would have meant maintaining a bridge to those libraries or continuing to call command-line tools. I took on the migration and the work of building, packaging, and testing a pinned engine for each supported distribution. That gave users a known engine with each install and kept image compatibility in upstream DwarFS’s hands.</p>
          <p>I made Dolphin the starting point because that’s where people already find, open, and copy files. I put common actions and image details in Dolphin’s own menus and Properties dialog, kept mount controls in the tray, and put search, comparison, and the Size Map in the standalone app. Using those existing surfaces saves users a trip to a separate app for routine tasks. It also means the integration has to honor the behavior people expect from their file manager.</p>
          <p>Adding SquashFS and EROFS tested which decisions could carry over. I kept the same browsing and extraction workflow across all three formats, while giving each format its own compression settings. That broader scope is why I renamed the project Kairna.</p>
          <p>Copying out of an image made that expectation concrete. If someone chooses to replace an existing file, the copy stages the new file and applies its permissions before putting it in place. I verified in live Plasma that a permission failure showed an error and left the existing destination intact.</p>
        </section>
      </details>
    </div>
    <figure><a href="../assets/kairna-size-map.png"><img src="../assets/kairna-size-map.png" width="1100" height="740" alt="Kairna displaying the Size Map of a SquashFS image"></a><figcaption>Sample project files, shown with KDE’s Breeze style.</figcaption></figure>
    <dialog class="case-study-dialog" id="kairna-case-study-dialog" aria-labelledby="kairna-case-study" hidden>
      <form method="dialog"><button type="submit" class="case-study-close" autofocus>Close</button></form>
      <div class="case-study-body"></div>
    </dialog>
  </article>
  <article class="project-detail" id="plainwright">
    <div><p class="eyebrow">Writing &amp; documents</p><h3>Plainwright</h3><p>A calm, native KDE Markdown editor. Read and edit formatted text in one surface, with contextual tools for headings, lists, tables, and links. The Markdown source stays accessible.</p><p>Work with local images, equations, and Mermaid diagrams, then preview and export a PDF. Documents remain ordinary files, without an account or a proprietary document database.</p><p class="project-meta">Free to use · Proprietary license · Private application source</p><div class="project-links"><a href="https://github.com/UglyEgg/Plainwright">Project &amp; documentation <span aria-hidden="true">↗</span></a><a href="https://github.com/UglyEgg/Plainwright/releases/latest">Downloads</a></div></div>
    <figure><a href="../assets/plainwright.webp"><img src="../assets/plainwright.webp" width="1100" height="820" alt="Plainwright editing an illustrated Markdown document with prose, an image, and a table" loading="lazy"></a><figcaption>The public repository distributes releases and documentation.</figcaption></figure>
  </article>
  <article class="project-detail" id="plasma-vpn">
    <div><p class="eyebrow">Networking / Public alpha</p><h3>Plasma VPN</h3><p>A native KDE Plasma client built around Proton’s official Linux VPN Core. A Kirigami Control Center brings server browsing, connection information, and settings into the desktop.</p><p>Independent community software; not affiliated with or endorsed by Proton.</p><p class="project-meta">C++ · Qt 6 · Kirigami · Python</p><div class="project-links"><a href="https://github.com/UglyEgg/proton-vpn-kde">Explore the project <span aria-hidden="true">↗</span></a></div></div>
    <figure><a href="../assets/plasma-vpn.webp"><img src="../assets/plasma-vpn.webp" width="900" height="560" alt="Plasma VPN’s connected-route overview" loading="lazy"></a><figcaption>Demo backend. Simulated connection; no real account or tunnel.</figcaption></figure>
  </article>
  <article class="project-detail" id="boot-story">
    <div><p class="eyebrow">Startup &amp; diagnostics</p><h3>Boot Story</h3><p>A visual explanation of a systemd boot. See the startup phases, the dependency chain that determined when the desktop was ready, and how this boot compares with previous ones.</p><p>Long activations are shown separately from the critical path, so “slow” doesn’t automatically mean “caused the delay.”</p><p class="project-meta">C++ · Qt 6 · Kirigami · systemd</p><div class="project-links"><a href="https://github.com/UglyEgg/boot-story">Explore the project <span aria-hidden="true">↗</span></a><a href="https://store.kde.org/p/2370130">KDE Store</a></div></div>
    <figure><a href="../assets/boot-story.webp"><img src="../assets/boot-story.webp" width="1000" height="764" alt="Boot Story with startup timeline, critical path, and boot history" loading="lazy"></a></figure>
  </article>
  <article class="project-detail" id="zram-monitor">
    <div><p class="eyebrow">Memory &amp; compression</p><h3>zRAM Monitor</h3><p>A compact Plasma widget that connects the numbers: uncompressed pages, their physical RAM cost, memory saved, and pressure on the system.</p><p>It makes memory compression easier to understand without needing several separate monitoring screens.</p><p class="project-meta">QML · KDE Plasma 6</p><div class="project-links"><a href="https://github.com/UglyEgg/zram-monitor">Explore the project <span aria-hidden="true">↗</span></a><a href="https://store.kde.org/p/2370040">KDE Store</a></div></div>
    <figure class="compact-image"><a href="../assets/zram-monitor.webp"><img src="../assets/zram-monitor.webp" width="430" height="350" alt="zRAM Monitor’s connected memory map and pressure history" loading="lazy"></a></figure>
  </article>
</section>

<section class="tools-section" aria-labelledby="tools-title">
  <div class="section-heading"><h2 id="tools-title">Under the surface</h2><span class="section-note">Systems &amp; developer tools</span></div>
  <article class="tool-row"><h3><a href="https://github.com/UglyEgg/rmu">RMU <span aria-hidden="true">↗</span></a></h3><div><p>A recoverable alternative to <code>rm</code>. Move files into the desktop’s standard Trash and manage recovery with <code>rmuctl</code>. Explicit deletion modes remain permanent.</p><span class="project-meta">Rust · Linux</span></div></article>
  <article class="tool-row"><h3><a href="https://github.com/UglyEgg/crushr">crushr <span aria-hidden="true">↗</span></a></h3><div><p>An archive system focused on verifiable integrity and recovery under corruption. It distinguishes verified data from damaged or unverifiable results.</p><span class="project-meta">Rust · Archive format development</span></div></article>
  <article class="tool-row"><h3><a href="https://github.com/UglyEgg/podCI">podCI <span aria-hidden="true">↗</span></a></h3><div><p>A local-first CI runner using Podman to keep build and test environments consistent across machines. Currently in stabilization, with active development paused.</p><span class="project-meta">Rust · Podman</span></div></article>
  <article class="tool-row"><h3><a href="https://github.com/UglyEgg/termgrid-core">termgrid-core <span aria-hidden="true">↗</span></a></h3><div><p>A terminal grid state engine with explicit Unicode width handling and damage tracking. Rendering state stays separate from the backend that displays it.</p><span class="project-meta">Rust · Library</span></div></article>
  <article class="tool-row"><h3><a href="https://github.com/UglyEgg/spdx-tools">SPDX Headers <span aria-hidden="true">↗</span></a></h3><div><p>Audit, add, and maintain SPDX license headers in Python projects, including checks that run before a commit.</p><span class="project-meta">Python · Developer tooling</span></div></article>
</section>

<section class="tools-section" aria-labelledby="personal-tools-title">
  <div class="section-heading"><h2 id="personal-tools-title">For the things I use</h2><span class="section-note">Music &amp; reading</span></div>
  <article class="tool-row"><h3><a href="https://github.com/UglyEgg/rockbox-music">rockbox-music <span aria-hidden="true">↗</span></a></h3><div><p>Validate an archival FLAC library, generate a portable Opus mirror, and sync it to a Rockbox player with preflight and verification checks.</p><span class="project-meta">Python · Linux · Rockbox</span></div></article>
  <article class="tool-row"><h3><a href="https://github.com/UglyEgg/linkwarden-koreader">Linkwarden Reader <span aria-hidden="true">↗</span></a></h3><div><p>A Linkwarden library inside KOReader, with offline articles and reading-state synchronization. A public release candidate still awaiting complete Kindle acceptance testing.</p><span class="project-meta">Lua · KOReader · Release candidate</span></div></article>
</section>

<p class="section-tail">This is a selection. <a href="https://github.com/UglyEgg?tab=repositories">Browse my public repositories on GitHub <span aria-hidden="true">↗</span></a></p>

<script src="../assets/case-study.js" defer></script>
