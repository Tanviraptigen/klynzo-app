const { contextBridge } = require("electron");

contextBridge.exposeInMainWorld("klynzoDesktop", Object.freeze({
  platform: process.platform,
  appName: "Klynzo"
}));
