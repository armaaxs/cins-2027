const menu = document.querySelector(".bar button");
const groups = document.querySelectorAll("nav details");
function closeMenus(keep) {
  for (const group of groups) if (group !== keep) group.open = false;
  if (!keep) menu.setAttribute("aria-expanded", "false");
}
document.addEventListener("click", (event) => {
  if (menu.contains(event.target)) {
    menu.setAttribute(
      "aria-expanded",
      menu.getAttribute("aria-expanded") !== "true",
    );
  } else {
    closeMenus(event.target.closest("summary")?.parentElement);
  }
});
document.addEventListener("keydown", (event) => {
  if (event.key === "Escape") {
    const open = document.querySelector("nav details[open]");
    if (menu.offsetWidth) menu.focus();
    else open?.querySelector("summary").focus();
    closeMenus();
  }
});
const header = document.querySelector("header");
const photo = document.querySelector(".backdrop");
const motion = matchMedia("(prefers-reduced-motion: no-preference)");
let frame;
function updateScene() {
  frame = null;
  header.classList.toggle("scrolled", scrollY > 0);
  // Move the artwork inside the clipped hero while the text scrolls normally.
  const offset = Math.min(Math.max(scrollY, 0), photo.offsetHeight) * 0.22;
  photo.style.transform = motion.matches
    ? "translateY(" + offset + "px)"
    : "none";
}
function scheduleScene() {
  if (!frame) frame = requestAnimationFrame(updateScene);
}
addEventListener("scroll", scheduleScene, { passive: true });
addEventListener("resize", scheduleScene);
motion.addEventListener("change", scheduleScene);
updateScene();

if ("IntersectionObserver" in window) {
  const reveal = new IntersectionObserver(
    (entries) => {
      for (const entry of entries) {
        if (!entry.isIntersecting) continue;
        if (motion.matches) entry.target.classList.add("revealed");
        reveal.unobserve(entry.target);
      }
    },
    { rootMargin: "0px 0px 60px" },
  );
  document
    .querySelectorAll(".track, .host .wrap")
    .forEach((item) => reveal.observe(item));
}

document.querySelector(".scroll-down").addEventListener("click", () => {
  document.getElementById("content").scrollIntoView();
});

function openLinkedCommittee() {
  const panel = document.getElementById(location.hash.slice(1));
  if (panel?.matches(".roster details")) panel.open = true;
}
openLinkedCommittee();
addEventListener("hashchange", openLinkedCommittee);
