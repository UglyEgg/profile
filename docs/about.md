<header class="page-intro"><p class="eyebrow">About</p><h1>Distributed systems.<br>Useful software.</h1><p class="page-lead">I’m Rich Majewski, a Senior Distributed Systems Engineer. My current work focuses heavily on high-performance computing (HPC) and AI in heterogeneous hyperscale data centers.</p></header>

<section class="about-section" aria-labelledby="current-work-title">
  <h2 id="current-work-title">My work today</h2>
  <div class="prose"><p>At <a href="https://thiswayglobal.com/">ThisWay Global</a>, I work on <a href="https://amalgamy.ai/">Amalgamy.ai</a>, a platform for orchestrating HPC and AI workloads. My contribution spans workload planning and resource allocation, integration between components, and the practical work of making a platform deployable and operable.</p><p>The interesting problems rarely stay inside one component. A planning decision has consequences for the allocator. An installation decision has consequences for running workloads. An interface that looks convenient today can make a different deployment unnecessarily difficult later.</p><p>My job is to work through those connections, turn requirements into explicit behavior, and help make the pieces agree. That involves architecture and implementation, but also testing assumptions, explaining tradeoffs, and revising a design when the evidence says it needs to change.</p></div>
</section>

<section class="about-section" aria-labelledby="decisions-title">
  <h2 id="decisions-title">The decisions between the boxes</h2>
  <div class="prose"><p>A diagram can make a distributed system look deceptively tidy. The arrows are where a lot of the work lives.</p><p>Take node maintenance. Before an upgrade, something needs to know whether the node is busy, stop new work arriving, let existing work finish, and know when it is safe to return the node to service. I want that lifecycle expressed clearly at the platform boundary, rather than teaching every component the details of one scheduler.</p><p>That is the kind of question I spend time on: where does a responsibility belong, what must remain true when things fail, and how do we demonstrate that the implementation does what we intended? The goal is a system people can reason about, not one that only its original author can rescue.</p></div>
</section>

<section class="about-section" aria-labelledby="background-title">
  <h2 id="background-title">Three decades in infrastructure</h2>
  <div class="prose"><p>I’ve worked through three decades of infrastructure evolution, from operations and private cloud to platform engineering and distributed systems. That includes production environments at multi-thousand-node scale and the automation needed to make them manageable.</p><p>I’ve built private-cloud provisioning workflows, worked on infrastructure migrations, and owned the reliability of customer-facing device fleets. The recurring problem is often the work people do to compensate for gaps between systems. I would rather fix the gap than make someone keep bridging it by hand.</p><p>That’s the part of engineering I keep coming back to: understanding why something is difficult, then changing the system so it doesn’t have to stay that way.</p></div>
</section>

<section class="about-section" aria-labelledby="learning-title">
  <h2 id="learning-title">It started with Zork</h2>
  <div class="prose"><p>I got into computers because I wanted to build a text adventure. I had a D&amp;D story in my head and wanted a computer to let someone else explore it.</p><p>I learned by typing programs out of magazines and library books, debugging my typos, and trying to make pieces of different programs work together. The game never quite happened. The learning did.</p><p>I’m self-taught in computing. I still tend to start with a picture of how something could work, then pull it apart until I understand what it would take to build it. Sometimes that becomes useful software. Sometimes I learn why the idea was wrong.</p></div>
</section>

<section class="about-section" aria-labelledby="building-title">
  <h2 id="building-title">What I’m building</h2>
  <div class="prose"><p>My public projects include Plainwright, a Markdown editor, and <a href="../projects/#kairna">Kairna</a>, a filesystem image manager for KDE Plasma, alongside other KDE desktop applications, archive systems, terminal libraries, and build tooling. Some are everyday tools; others are places to work through a harder engineering question.</p><p>I’m especially interested in making useful engineering accessible. Someone mounting a compressed image shouldn’t need to understand filesystems. Someone checking memory use should get an explanation, not just a pile of counters.</p><p>I also explore AI-assisted development and how to divide the work between human judgment, generative tools, and checks that can actually verify a result.</p><a class="text-link" href="../projects/">See the projects <span aria-hidden="true">→</span></a></div>
</section>

<section class="personal-section" aria-labelledby="outside-title">
  <figure><img src="../images/nile-monitor.webp" width="640" height="442" alt="A Nile monitor lizard" loading="lazy"><figcaption>A different kind of company.</figcaption></figure>
  <div><p class="eyebrow">Away from the keyboard</p><h2 id="outside-title">And then there’s the monitor.</h2><p>This is Pixie, my Nile monitor. I’ve spent years earning his trust, learning what makes him feel safe, and remembering that trust doesn’t switch off instinct.</p><p>I’m also drawn to fantasy, mythology, and the creatures people call monsters. Looking frightening and being malevolent are very different things.</p></div>
</section>

<section class="about-section contact-section" aria-labelledby="contact">
  <h2 id="contact">Get in touch</h2>
  <div class="prose"><p>For a project question, its GitHub repository is usually the best place to start. You can also find me on <a href="https://github.com/UglyEgg">GitHub</a> and <a href="https://www.linkedin.com/in/richardmajewski">LinkedIn</a>, or <a href="mailto:1bc82084-6150-4dc5-8d7e-4c284d7a1978@entropy.quest">send me an email</a>.</p><h3 id="resume">Looking for a résumé?</h3><p>The short version of my background is here. If you need the full professional history, <a href="mailto:1bc82084-6150-4dc5-8d7e-4c284d7a1978@entropy.quest?subject=Resume%20Request">request my résumé</a>.</p></div>
</section>
