// popup.js

const solveBtn = document.getElementById("solveBtn");
const btnText = document.querySelector(".btn-text");
const btnLoader = document.querySelector(".btn-loader");
const langSelect = document.getElementById("language");
const problemInfo = document.getElementById("problemInfo");
const problemTitle = document.getElementById("problemTitle");
const errorBox = document.getElementById("errorBox");
const resultSection = document.getElementById("resultSection");
const codeOutput = document.getElementById("codeOutput");
const codeLang = document.getElementById("codeLang");
const timeComplex = document.getElementById("timeComplex");
const spaceComplex = document.getElementById("spaceComplex");
const explanationOutput = document.getElementById("explanationOutput");
const copyBtn = document.getElementById("copyBtn");

function setLoading(loading) {
  solveBtn.disabled = loading;
  btnText.hidden = loading;
  btnLoader.hidden = !loading;
}

function showError(msg) {
  errorBox.textContent = msg;
  errorBox.hidden = false;
  resultSection.hidden = true;
}

function clearError() {
  errorBox.hidden = true;
  errorBox.textContent = "";
}

async function getActiveTab() {
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  return tab;
}

solveBtn.addEventListener("click", async () => {
  clearError();
  setLoading(true);

  try {
    const tab = await getActiveTab();

    if (!tab.url || !tab.url.includes("leetcode.com/problems/")) {
      showError("⚠️ Please navigate to a LeetCode problem page first.");
      setLoading(false);
      return;
    }

    // Get problem data from content script
    const problem = await chrome.tabs.sendMessage(tab.id, { action: "getProblem" });

    if (!problem || !problem.description) {
      showError("Could not extract the problem. Try refreshing the page.");
      setLoading(false);
      return;
    }

    // Show problem title
    problemTitle.textContent = problem.title;
    problemInfo.hidden = false;

    const language = langSelect.value;

    // Send to background to call backend
    const response = await new Promise((resolve) => {
      chrome.runtime.sendMessage({ action: "solve", problem, language }, resolve);
    });

    if (!response.success) {
      showError(`Backend error: ${response.error}`);
      setLoading(false);
      return;
    }

    const { code, explanation, time_complexity, space_complexity } = response.data;

    codeOutput.textContent = code;
    codeLang.textContent = language;
    timeComplex.textContent = time_complexity;
    spaceComplex.textContent = space_complexity;
    explanationOutput.textContent = explanation;
    resultSection.hidden = false;

  } catch (err) {
    showError(`Unexpected error: ${err.message}`);
  }

  setLoading(false);
});

copyBtn.addEventListener("click", async () => {
  const code = codeOutput.textContent;
  await navigator.clipboard.writeText(code);
  copyBtn.querySelector("span").textContent = "Copied!";
  setTimeout(() => {
    copyBtn.querySelector("span").textContent = "Copy";
  }, 1500);
});