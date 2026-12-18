// Minimal extraction only. No credentials, payment fields, browsing history or page storage.
const title = document.querySelector('h1')?.textContent?.trim() || document.title;
chrome.runtime.onMessage.addListener((message, _sender, sendResponse) => {
  if (message?.type === "TRUEFIT_GET_PRODUCT") {
    sendResponse({title: title.slice(0,180), url: location.href});
  }
});
