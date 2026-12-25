const { app, BrowserWindow, shell } = require("electron");
const path = require("node:path");

function createWindow() {
  const win = new BrowserWindow({
    width: 1460,
    height: 940,
    minWidth: 960,
    minHeight: 640,
    backgroundColor: "#0b1220",
    title: "Klynzo ERP — Business & B2B Control OS",
    webPreferences: {
      preload: path.join(__dirname, "preload.cjs"),
      contextIsolation: true,
      nodeIntegration: false,
      sandbox: true
    }
  });

  // Standalone ERP Desktop App boots directly into seller.html (ERP OS)
  win.loadFile(path.join(__dirname, "renderer", "seller.html"));
  win.webContents.setWindowOpenHandler(({ url }) => {
    if (url.startsWith("https://") || url.startsWith("http://")) {
      shell.openExternal(url);
    } else if (url.endsWith("/index.html") || url.endsWith("/b2b") || url.endsWith("/b2b.html") || url === "file:///") {
      shell.openExternal("https://b2b.klynzo.pages.dev");
    }
    return { action: "deny" };
  });
}

app.whenReady().then(() => {
  createWindow();
  app.on("activate", () => {
    if (BrowserWindow.getAllWindows().length === 0) createWindow();
  });
});

app.on("window-all-closed", () => {
  if (process.platform !== "darwin") app.quit();
});
