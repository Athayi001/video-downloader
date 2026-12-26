const btn = document.getElementById("downloadBtn");
const statusEl = document.getElementById("status");

btn.addEventListener("click", async () => {
  const url = document.getElementById("url").value.trim();
  const quality = document.getElementById("quality").value;
  if (!url) { statusEl.textContent = "Please paste a video link first."; return; }
  btn.disabled = true;
  statusEl.textContent = "Downloading… please wait.";
  try {
    const response = await fetch("/api/download", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ url, quality })
    });
    if (!response.ok) {
      const data = await response.json().catch(() => ({}));
      throw new Error(data.error || "Download failed.");
    }
    const blob = await response.blob();
    const link = document.createElement("a");
    link.href = URL.createObjectURL(blob);
    const cd = response.headers.get("Content-Disposition") || "";
    const m = cd.match(/filename\*=UTF-8''([^;]+)|filename="?([^";]+)"?/);
    link.download = m ? decodeURIComponent(m[1] || m[2]) : "video.mp4";
    document.body.appendChild(link);
    link.click();
    link.remove();
    URL.revokeObjectURL(link.href);
    statusEl.textContent = "✅ Done. Check your Downloads folder.";
  } catch (error) {
    statusEl.textContent = "❌ " + error.message;
  } finally {
    btn.disabled = false;
  }
});
