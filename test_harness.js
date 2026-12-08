// Minimal DOM/fetch stub to execute the generated index.html inline script and
// verify continuous cards + timestamps + dissolve logic.
const fs = require("fs");
const vm = require("vm");
const path = require("path");

const html = fs.readFileSync(path.join(__dirname, "index.html"), "utf-8");
const script = /<script>([\s\S]*?)<\/script>\s*<\/body>/.exec(html)[1];

const manifest = JSON.parse(fs.readFileSync(path.join(__dirname, "manifest.json"), "utf-8"));
const states = JSON.parse(fs.readFileSync(path.join(__dirname, "data", "states.json"), "utf-8"));

function makeEl(tag) {
  const el = {
    tag, _children: [], dataset: {}, style: {}, attrs: {},
    innerHTML: "", textContent: "", className: "", id: "",
    classList: { add() {}, remove() {}, toggle() {}, contains() { return false; } },
    appendChild(c) { el._children.push(c); c.parent = el; return c; },
    insertBefore(c, ref) {
      const i = el._children.indexOf(ref);
      if (i === -1) el._children.unshift(c); else el._children.splice(i, 0, c);
      return c;
    },
    removeChild(c) { const i = el._children.indexOf(c); if (i > -1) el._children.splice(i, 1); return c; },
    addEventListener() {}, setAttribute(k, v) { el.attrs[k] = v; }, getAttribute(k) { return el.attrs[k] || null; },
    querySelector(sel) {
      const m = /article\[data-id="(.+?)"\]/.exec(sel);
      if (m) return el._children.find(c => c.dataset && c.dataset.id === m[1]) || null;
      return null;
    },
    querySelectorAll(sel) {
      if (sel === ".news-card") return el._children.filter(c => (c.className || "").includes("news-card"));
      return [];
    },
    getBoundingClientRect() {
      if (el.id === "hero-map-section") return { top: 0, bottom: 800, height: 800 };
      if (el.id === "floating-news-container") return { top: 1200, bottom: 4000, height: 2800 };
      return { top: 0, bottom: 0, height: 0 };
    },
    scrollIntoView() {},
    getContext() {
      const gradient = { addColorStop() {} };
      return new Proxy({}, {
        get: (t, p) => (...a) => (String(p).startsWith("create") ? gradient : undefined),
        set: () => true,
      });
    },
  };
  Object.defineProperty(el, "children", { get: () => el._children });
  Object.defineProperty(el, "firstChild", { get: () => el._children[0] || null });
  Object.defineProperty(el, "firstElementChild", { get: () => el._children[0] || null });
  return el;
}

const byId = {};
const document = {
  getElementById(id) { return (byId[id] = byId[id] || makeEl("div")), (byId[id].id = id, byId[id]); },
  createElement: t => makeEl(t),
  querySelectorAll: () => [],
  addEventListener() {},
};

const window = {
  innerWidth: 1400, scrollY: 0,
  addEventListener() {},
};

async function fetch(url, opts) {
  const u = String(url);
  if (u.startsWith("/manifest.json")) return { ok: true, json: async () => manifest };
  if (u.startsWith("/data/states.json")) return { ok: true, json: async () => states };
  const err = new Error("blocked"); err.name = "AbortError"; throw err;
}

const sandbox = {
  document, window, fetch, console,
  setInterval: () => 0, clearInterval() {}, setTimeout: (f) => 0, clearTimeout() {},
  requestAnimationFrame() {}, AbortController,
  navigator: {}, location: { href: "http://localhost/" },
};
sandbox.globalThis = sandbox;
vm.createContext(sandbox);
vm.runInContext(script, sandbox);

setTimeout(() => {
  const local = byId["stream-local"], nat = byId["stream-national"], glob = byId["stream-global"];
  console.log("local children:", local._children.length, "| national:", nat._children.length, "| global:", glob._children.length);
  console.log("counts:", byId["count-local-col"].textContent, "|", byId["count-national-col"].textContent, "|", byId["count-global-col"].textContent);
  const firstCard = local._children.find(c => (c.className || "").includes("news-card"));
  console.log("first card stamp:", /<time[^>]*>([^<]*)<\/time>/.exec(firstCard.innerHTML)[1]);
  const divider = local._children.find(c => (c.className || "").includes("stream-divider"));
  console.log("divider present:", !!divider, divider ? divider.innerHTML : "");
  const exec = byId["executive-wire-deck"];
  console.log("exec rows:", exec._children.length, "| exec stamp:", /<time[^>]*>([^<]*)<\/time>/.exec(exec._children[0].innerHTML)[1]);
  // dedupe check: every card id unique per column
  for (const [name, col] of [["local", local], ["nat", nat], ["glob", glob]]) {
    const ids = col._children.filter(c => c.dataset && c.dataset.id).map(c => c.dataset.id);
    console.log(name, "unique ids:", new Set(ids).size === ids.length, `(${ids.length})`);
  }
  process.exit(0);
}, 300);
