#!/usr/bin/env node
"use strict";

const fs = require("fs");
const os = require("os");
const path = require("path");
const { spawnSync } = require("child_process");

const PKG_ROOT = path.resolve(__dirname, "..");
const PKG = JSON.parse(fs.readFileSync(path.join(PKG_ROOT, "package.json"), "utf8"));
const PLUGIN_DIR_NAME = "bralti-workshop";
const SKILL_DIR_NAME = "bralti";

function printHelp() {
  console.log(`
BRALTI Engineering Workshop CLI (v${PKG.version})

Usage:
  npx github:bralti/bralti-workshop install [options]
  npx github:bralti/bralti-workshop uninstall [options]

Commands:
  install       Install the full Antigravity plugin (plugin.json + hooks.json + skills/bralti)
  uninstall     Remove the installed plugin or standalone skill

Options:
  -g, --global        Install/uninstall globally under ~/.gemini/config/ (all projects)
      --skill-only    Install/uninstall only skills/bralti/ (no plugin.json or hooks.json)
      --target <dir>  Target project directory (defaults to current working directory)
  -h, --help          Show this help message
  -v, --version       Show version

Examples:
  npx github:bralti/bralti-workshop install
  npx github:bralti/bralti-workshop install --global
  npx github:bralti/bralti-workshop install --skill-only
  npx github:bralti/bralti-workshop uninstall --global
`.trim());
}

function parseArgs(argv) {
  const opts = {
    command: "install",
    global: false,
    skillOnly: false,
    target: process.cwd(),
    help: false,
    version: false,
  };

  const positional = [];
  for (let i = 0; i < argv.length; i++) {
    const arg = argv[i];
    if (arg === "-g" || arg === "--global") {
      opts.global = true;
    } else if (arg === "--skill-only") {
      opts.skillOnly = true;
    } else if (arg === "-h" || arg === "--help") {
      opts.help = true;
    } else if (arg === "-v" || arg === "--version") {
      opts.version = true;
    } else if (arg === "--target") {
      if (!argv[i + 1]) {
        throw new Error("--target requires a directory path.");
      }
      opts.target = path.resolve(argv[++i]);
    } else if (arg.startsWith("--target=")) {
      opts.target = path.resolve(arg.slice("--target=".length));
    } else if (arg.startsWith("-")) {
      throw new Error(`Unknown option: ${arg}`);
    } else {
      positional.push(arg);
    }
  }

  if (positional.length > 0) {
    opts.command = positional[0].toLowerCase();
  }
  return opts;
}

function detectPython3Command() {
  const candidates =
    process.platform === "win32"
      ? [
          { exe: "py", args: ["-3"], label: "py -3" },
          { exe: "python3", args: [], label: "python3" },
          { exe: "python", args: [], label: "python" },
        ]
      : [
          { exe: "python3", args: [], label: "python3" },
          { exe: "python", args: [], label: "python" },
        ];

  for (const c of candidates) {
    try {
      const res = spawnSync(c.exe, [...c.args, "--version"], {
        encoding: "utf8",
        windowsHide: true,
        timeout: 4000,
      });
      const combined = `${res.stdout || ""}\n${res.stderr || ""}`;
      if (res.status === 0 && /Python\s+3\./i.test(combined)) {
        return { cmd: c.label, version: combined.trim() };
      }
    } catch {
      // Try next candidate
    }
  }
  return null;
}

function resolveBaseRoot(opts) {
  return opts.global
    ? path.join(os.homedir(), ".gemini", "config")
    : path.join(opts.target, ".agents");
}

function resolveDestination(opts) {
  const base = resolveBaseRoot(opts);
  return opts.skillOnly
    ? path.join(base, "skills", SKILL_DIR_NAME)
    : path.join(base, "plugins", PLUGIN_DIR_NAME);
}

function copyDirClean(src, dest) {
  fs.rmSync(dest, { recursive: true, force: true });
  fs.mkdirSync(path.dirname(dest), { recursive: true });
  fs.cpSync(src, dest, { recursive: true });
}

function rewriteHooksPython(hooksJsonPath, pyCmd) {
  const raw = fs.readFileSync(hooksJsonPath, "utf8");
  const parsed = JSON.parse(raw);

  const patchHandler = (handler) => {
    if (handler && typeof handler.command === "string") {
      handler.command = handler.command.replace(/^(?:py\s+-3|python3|python)\s+/, `${pyCmd} `);
    }
  };

  for (const hookDef of Object.values(parsed)) {
    if (!hookDef || typeof hookDef !== "object") continue;
    for (const [eventName, groups] of Object.entries(hookDef)) {
      if (!Array.isArray(groups)) continue;
      if (eventName === "PreToolUse" || eventName === "PostToolUse") {
        for (const group of groups) {
          if (group && Array.isArray(group.hooks)) {
            group.hooks.forEach(patchHandler);
          }
        }
      } else {
        groups.forEach(patchHandler);
      }
    }
  }

  fs.writeFileSync(hooksJsonPath, JSON.stringify(parsed, null, 2) + "\n", "utf8");
}

function install(opts) {
  const dest = resolveDestination(opts);
  const existed = fs.existsSync(dest);
  const srcSkill = path.join(PKG_ROOT, "skills", SKILL_DIR_NAME);

  if (opts.skillOnly) {
    copyDirClean(srcSkill, dest);
    console.log(`${existed ? "Updated" : "Installed"} BRALTI standalone skill (v${PKG.version}):`);
    console.log(`  ${dest}`);
    console.log("\nNote: --skill-only installs /bralti without plugin.json or lifecycle hooks.json.");
    console.log("Start a new Antigravity session and run `/bralti brain` to begin.");
    return;
  }

  // Full Antigravity Plugin install
  fs.rmSync(dest, { recursive: true, force: true });
  fs.mkdirSync(dest, { recursive: true });

  for (const file of ["plugin.json", "hooks.json", "README.md", "LICENSE"]) {
    const srcFile = path.join(PKG_ROOT, file);
    if (fs.existsSync(srcFile)) {
      fs.copyFileSync(srcFile, path.join(dest, file));
    }
  }
  fs.cpSync(srcSkill, path.join(dest, "skills", SKILL_DIR_NAME), { recursive: true });

  const py = detectPython3Command();
  const hooksDest = path.join(dest, "hooks.json");
  if (py) {
    rewriteHooksPython(hooksDest, py.cmd);
  }

  console.log(`${existed ? "Updated" : "Installed"} BRALTI Engineering Workshop plugin (v${PKG.version}):`);
  console.log(`  ${dest}`);
  console.log("  Includes: plugin.json, hooks.json, and skills/bralti/ (commands, agents, references, templates, scripts, hooks)");

  if (py) {
    console.log(`  Hooks runtime configured: \`${py.cmd}\` (${py.version})`);
  } else {
    console.log("  Warning: Python 3 was not detected on PATH. Install Python 3 for hooks.json safety/state guards to run.");
  }

  // Warn if a legacy standalone skill copy exists alongside the plugin
  const standaloneSkillPath = path.join(resolveBaseRoot(opts), "skills", SKILL_DIR_NAME);
  if (fs.existsSync(standaloneSkillPath)) {
    console.log(`\nNote: Found an existing standalone skill at: ${standaloneSkillPath}`);
    console.log("Consider removing it (`uninstall --skill-only`) so `/bralti` is not loaded twice.");
  }

  console.log("\nReady! Open a new Antigravity chat and type `/bralti brain` or `/bralti go`.");
}

function uninstall(opts) {
  const dest = resolveDestination(opts);
  if (!fs.existsSync(dest)) {
    console.log(`Nothing to remove at: ${dest}`);
    return;
  }
  fs.rmSync(dest, { recursive: true, force: true });
  console.log(`Removed: ${dest}`);
}

function main() {
  let opts;
  try {
    opts = parseArgs(process.argv.slice(2));
  } catch (err) {
    console.error(`Error: ${err.message}`);
    console.error("Run with --help for usage.");
    process.exit(1);
  }

  if (opts.help) {
    printHelp();
    return;
  }
  if (opts.version) {
    console.log(PKG.version);
    return;
  }

  if (opts.command === "install") {
    install(opts);
  } else if (opts.command === "uninstall") {
    uninstall(opts);
  } else {
    console.error(`Unknown command: ${opts.command}`);
    printHelp();
    process.exit(1);
  }
}

main();
