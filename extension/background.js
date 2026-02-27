// background.js — Service worker

const BACKEND_URL = "http://localhost:8000/api/solve";

async function imageUrlToBase64(url) {
  try {
    const response = await fetch(url);
    const blob = await response.blob();
    return await new Promise((resolve, reject) => {
      const reader = new FileReader();
      reader.onloadend = () => {
        // result is "data:image/png;base64,XXXX" — strip the prefix
        const base64 = reader.result.split(",")[1];
        const mimeType = blob.type || "image/png";
        resolve({ base64, mimeType });
      };
      reader.onerror = reject;
      reader.readAsDataURL(blob);
    });
  } catch (e) {
    console.warn("Could not fetch image:", url, e);
    return null;
  }
}

chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
  if (message.action === "solve") {
    const { problem, language } = message;

    (async () => {
      try {
        // Convert image URLs to base64
        const images = [];
        if (problem.imageUrls && problem.imageUrls.length > 0) {
          for (const url of problem.imageUrls.slice(0, 5)) { // max 5 images
            const img = await imageUrlToBase64(url);
            if (img) images.push(img);
          }
        }

        const payload = {
          title: problem.title,
          description: problem.description,
          examples: problem.examples,
          constraints: problem.constraints,
          language,
          images,
        };

        const res = await fetch(BACKEND_URL, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(payload),
        });

        if (!res.ok) throw new Error(`Server error: ${res.status}`);
        const data = await res.json();
        sendResponse({ success: true, data });
      } catch (err) {
        sendResponse({ success: false, error: err.message });
      }
    })();

    return true; // Keep channel open for async
  }
});