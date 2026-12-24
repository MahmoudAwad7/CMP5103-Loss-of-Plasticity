const sectionLinks = document.querySelectorAll('[data-section-nav] a[href^="#"]');
const methodLink = document.querySelector('[data-section-nav] a[href="#method"]');
const methodToggle = document.getElementById("method-nav-toggle");
const methodLinks = document.getElementById("method-nav-links");

function setMethodLinksExpanded(expanded) {
  methodLinks.hidden = !expanded;
  methodToggle.setAttribute("aria-expanded", String(expanded));
  methodToggle.textContent = expanded ? "▾" : "▸";
}

if (methodLink && methodToggle && methodLinks) {
  methodToggle.hidden = false;
  setMethodLinksExpanded(false);
  methodToggle.addEventListener("click", () => setMethodLinksExpanded(methodLinks.hidden));
  methodLink.addEventListener("click", () => setMethodLinksExpanded(true));
}

function updateCurrentSection() {
  for (const link of sectionLinks) {
    if (link.hash === window.location.hash) {
      link.setAttribute("aria-current", "location");
      if (methodToggle && methodLinks && (link === methodLink || methodLinks.contains(link))) {
        setMethodLinksExpanded(true);
      }
    } else {
      link.removeAttribute("aria-current");
    }
  }
}

updateCurrentSection();
window.addEventListener("hashchange", updateCurrentSection);

const main = document.querySelector("main");
const texDelimiters = /\\\([\s\S]+?\\\)|\\\[[\s\S]+?\\\]|\$\$[\s\S]+?\$\$/;

if (main && texDelimiters.test(main.textContent)) {
  const script = document.createElement("script");
  script.src = "https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-chtml.js";
  script.async = true;
  document.head.append(script);
}

async function copyCommandText(code) {
  try {
    await navigator.clipboard.writeText(code.textContent);
    return "Copied";
  } catch {
    const selection = window.getSelection();
    if (!selection) return "Select to copy";

    const range = document.createRange();
    range.selectNodeContents(code);
    selection.removeAllRanges();
    selection.addRange(range);
    try {
      if (document.execCommand("copy")) {
        selection.removeAllRanges();
        return "Copied";
      }
    } catch {
      // Leave the commands selected for manual copying.
    }
    return "Press Ctrl+C";
  }
}

for (const block of document.querySelectorAll("#reproduce .command-block")) {
  const button = block.querySelector(".copy-command");
  const code = block.querySelector("code");
  const status = block.querySelector(".copy-status");
  let resetLabel;

  button.hidden = false;
  button.addEventListener("click", async () => {
    const result = await copyCommandText(code);
    button.textContent = result;
    status.textContent = result === "Copied" ? "Commands copied to clipboard." : result;
    clearTimeout(resetLabel);
    resetLabel = setTimeout(() => {
      button.textContent = "Copy";
      status.textContent = "";
    }, 2500);
  });
}
