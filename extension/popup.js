document.getElementById("capture").addEventListener("click", async () => {
 const [tab] = await chrome.tabs.query({active:true,currentWindow:true});
 if (!tab?.id || !tab.url?.startsWith("https://")) { document.getElementById("status").textContent="Open a secure product page first."; return; }
 document.getElementById("status").textContent="Product URL: "+tab.url;
 // Deliberately no background upload/token handling in this starter. User can open web app and paste link.
});
