// content.js — Runs on LeetCode problem pages

function scrapeProblem() {
  const titleEl = document.querySelector(
    '[data-cy="question-title"], h4.text-title-large, h1'
  );
  const title = titleEl ? titleEl.innerText.trim() : document.title;

  // Description container
  const descEl = document.querySelector(
    '[data-key="description-content"] .content__u3I1, ' +
    '.question-content__JfgR, ' +
    '[class*="description"] [class*="content"], ' +
    '.elfjS'
  );
  const description = descEl ? descEl.innerText.trim() : "";

  // Extract image URLs from description
  const imageUrls = [];
  if (descEl) {
    const imgs = descEl.querySelectorAll("img");
    imgs.forEach(img => {
      const src = img.src || img.getAttribute("src");
      if (src && !src.startsWith("data:")) {
        imageUrls.push(src);
      }
    });
  }

  // Examples and constraints
  const examples = [];
  const constraints = [];
  if (descEl) {
    const text = descEl.innerText;
    const exampleMatches = text.matchAll(/Example \d+:([\s\S]*?)(?=Example \d+:|Constraints:|$)/g);
    for (const m of exampleMatches) examples.push(m[1].trim());

    const constraintMatch = text.match(/Constraints:([\s\S]*?)(?=Follow-up:|$)/);
    if (constraintMatch) {
      constraintMatch[1].split("\n").forEach(line => {
        const l = line.trim();
        if (l) constraints.push(l);
      });
    }
  }

  return { title, description, examples, constraints, imageUrls };
}

chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
  if (message.action === "getProblem") {
    sendResponse(scrapeProblem());
  }
});