const trigger = document.getElementById("dwarfsctl-case-study-trigger");
const fallback = document.getElementById("dwarfsctl-case-study-fallback");
const dialog = document.getElementById("dwarfsctl-case-study-dialog");

if (typeof dialog.showModal === "function") {
  const body = dialog.querySelector(".case-study-body");
  const study = fallback.querySelector(".case-study-text");
  body.append(study);
  fallback.hidden = true;
  dialog.hidden = false;
  trigger.hidden = false;

  function openCaseStudy() {
    body.scrollTop = 0;
    dialog.showModal();
  }

  trigger.addEventListener("click", openCaseStudy);
  dialog.addEventListener("close", () => trigger.focus({ preventScroll: true }));

  if (window.location.hash === "#" + study.querySelector("h4").id) {
    trigger.scrollIntoView({ block: "center" });
    openCaseStudy();
  }
}
