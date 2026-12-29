<section class="intro" aria-labelledby="intro-title">
  <p class="eyebrow">Senior Distributed Systems Engineer</p>
  <h1 id="intro-title">Making complex systems <br>easier to live with.</h1>
  <p class="intro-lead">I’m Rich Majewski. I work on high-performance computing (HPC) and AI in heterogeneous hyperscale data centers. I’m interested in how the whole system works, especially where its parts don’t quite agree. I also build software for the things I use, from the Linux desktop to a pocket-sized reader.</p>
  <div class="intro-links"><a class="button" href="about/#current-work-title">My engineering work <span aria-hidden="true">→</span></a><a class="text-link" href="projects/">Software &amp; downloads <span aria-hidden="true">↗</span></a></div>
</section>

<section class="engineering-work" aria-labelledby="engineering-title">
  <div class="section-heading"><h2 id="engineering-title">The work behind the interfaces</h2><span class="section-note">HPC / AI / Distributed systems</span></div>
  <div class="engineering-intro"><p>At <a href="https://thiswayglobal.com/">ThisWay Global</a>, I work on <a href="https://amalgamy.ai/">Amalgamy.ai</a>, bringing HPC and AI workloads together with the infrastructure they need. My work spans workload planning and allocation, the boundaries between components, and how the resulting system gets deployed and operated.</p><p>Years of being responsible for running systems have a way of changing how you design them. I want to know what happens when a dependency disappears, a request cannot be satisfied, or an upgrade stops halfway through.</p></div>
  <div class="engineering-questions">
    <div><h3>What can actually run?</h3><p>Make requirements and constraints explicit, so placement decisions can be understood and checked.</p></div>
    <div><h3>Where do the parts meet?</h3><p>Give components clear responsibilities and contracts, without tying the whole system to one implementation.</p></div>
    <div><h3>Who has to live with it?</h3><p>Consider installation, observability, upgrades and recovery while designing the system, not after shipping it.</p></div>
  </div>
  <p class="section-tail"><a class="text-link" href="about/#current-work-title">More about the work and how I approach it <span aria-hidden="true">→</span></a></p>
</section>

<section class="selected-work" aria-labelledby="work-title">
  <div class="section-heading"><h2 id="work-title">Public software</h2><span class="section-note">Built to be used.</span></div>
  <article class="feature">
    <div class="feature-copy">
      <p class="eyebrow">Linux desktop / Featured project</p>
      <h3>Kairna</h3>
      <p class="feature-deck">Compressed images.<br>At home on your desktop.</p>
      <p>Browse DwarFS, SquashFS, and EROFS images in Dolphin. Find a photo, preview it, and extract just that file with Kairna.</p>
      <p class="project-meta">C++ · Qt 6 · KDE Frameworks</p>
      <div class="project-links"><a href="https://kairna.entropy.quest/">Visit the project <span aria-hidden="true">↗</span></a><a href="https://github.com/UglyEgg/kairna">Source</a></div>
    </div>
    <figure class="feature-image"><a href="assets/kairna-size-map.png" aria-label="View full Kairna screenshot"><img src="assets/kairna-size-map.png" width="1100" height="740" alt="Kairna showing the Size Map of the Field Notes image" fetchpriority="high"></a><figcaption>Size Map shows which folders take up the most space before compression.</figcaption></figure>
  </article>
  <article class="feature">
    <div class="feature-copy">
      <p class="eyebrow">Writing / Featured project</p>
      <h3>Plainwright</h3>
      <p class="feature-deck">Markdown without<br>the machinery.</p>
      <p>A native KDE editor where you work directly in the formatted document. Tables, images, equations, and diagrams are there when you need them; your files stay ordinary Markdown.</p>
      <p class="project-meta">Free to use · Proprietary software</p>
      <div class="project-links"><a href="https://github.com/UglyEgg/Plainwright">Explore Plainwright <span aria-hidden="true">↗</span></a><a href="https://github.com/UglyEgg/Plainwright/releases/latest">Downloads</a></div>
    </div>
    <figure class="feature-image"><a href="assets/plainwright.webp" aria-label="View full Plainwright screenshot"><img src="assets/plainwright.webp" width="1100" height="820" alt="Plainwright editing an illustrated proposal with formatted prose, a local image, and a table" loading="lazy"></a><figcaption>Write in the document, with the source always within reach.</figcaption></figure>
  </article>
  <div class="project-grid">
    <article class="project-card">
      <a class="project-image" href="https://github.com/UglyEgg/proton-vpn-kde"><img src="assets/plasma-vpn.webp" width="900" height="560" alt="Plasma VPN’s connection overview, shown with a simulated connection" loading="lazy"></a>
      <div class="card-heading"><h3><a href="https://github.com/UglyEgg/proton-vpn-kde">Plasma VPN</a></h3><span class="status">Public alpha</span></div>
      <p>A native KDE home for Proton VPN, with a clear view of your connection and controls that fit the desktop.</p>
    </article>
    <article class="project-card">
      <a class="project-image" href="https://github.com/UglyEgg/boot-story"><img src="assets/boot-story.webp" width="1000" height="764" alt="Boot Story showing startup phases and the systemd critical path" loading="lazy"></a>
      <div class="card-heading"><h3><a href="https://github.com/UglyEgg/boot-story">Boot Story</a></h3></div>
      <p>Where did startup time go? A visual explanation of your Linux boot, separating real delays from work happening alongside them.</p>
    </article>
    <article class="project-card">
      <a class="project-image" href="https://github.com/UglyEgg/zram-monitor"><img src="assets/zram-monitor.webp" width="430" height="350" alt="zRAM Monitor showing compressed memory, physical RAM cost, and memory pressure" loading="lazy"></a>
      <div class="card-heading"><h3><a href="https://github.com/UglyEgg/zram-monitor">zRAM Monitor</a></h3></div>
      <p>A Plasma widget that explains what memory compression is doing, how much RAM it saves, and when the system is under pressure.</p>
    </article>
  </div>
  <p class="section-tail"><a class="text-link" href="projects/">More projects, tools, and experiments <span aria-hidden="true">→</span></a></p>
</section>

<section class="home-background" aria-labelledby="background-title">
  <p class="eyebrow">A bit of background</p>
  <div><h2 id="background-title">A long view of systems.</h2><p>My background spans infrastructure operations, private cloud, platform engineering, and reliability. I’ve operated production environments at multi-thousand-node scale. I’ve spent a lot of that time asking why people are doing work the system ought to be doing for them. That question still follows me from the data center to the desktop.</p><a class="text-link" href="about/">More about my background <span aria-hidden="true">→</span></a></div>
</section>

<section class="home-writing" aria-labelledby="writing-title">
  <div class="section-heading"><h2 id="writing-title">From the notebook</h2><a href="writing/">All writing <span aria-hidden="true">→</span></a></div>
  <a class="writing-link" href="writing/20260328-approaching_v_1/"><time datetime="2026-03-28">28 Mar 2026</time><div><h3>Approaching v1.0: what changes</h3><p>When software becomes something other people depend on, the work changes.</p></div><span aria-hidden="true">↗</span></a>
</section>
