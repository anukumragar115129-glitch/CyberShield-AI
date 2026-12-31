chrome.runtime.onInstalled.addListener(() => {
  chrome.contextMenus.create({ id: "check", title: "Check with ScamCheck", contexts: ["link"] });
});

chrome.contextMenus.onClicked.addListener(async (info, tab) => {
  let message;
  try {
    const res = await fetch("http://127.0.0.1:5001/check", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ url: info.linkUrl }),
    });
    if (!res.ok) throw new Error(res.status);
    const r = await res.json();
    message = `${r.verdict} (${r.score}/100)\n\n- ${r.reasons.join("\n- ")}`;
  } catch (e) {
    message = "Could not reach ScamCheck. Is the Flask app running on port 5001?";
  }
  chrome.scripting.executeScript({
    target: { tabId: tab.id },
    func: (text) => alert(text),
    args: [message],
  });
});
