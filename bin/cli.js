#!/usr/bin/env node
"use strict";

const fs = require("fs");
const os = require("os");
const path = require("path");

const PKG_ROOT = path.resolve(__dirname, "..");
const PKG = JSON.parse(fs.readFileSync(path.join(PKG_ROOT, "package.json"), "utf8"));
const SKILL_DIR_NAME = "bralti";

function printHelp() {
  console.log(`
BRALTI Engineering Workshop Skill CLI (v${PKG.version})

Usage:
  npx bralti install [options]
  npx bralti uninstall [options]

Commands:
  install       Install bralti into .agents/skills/bralti
  uninstall     Remove installed bralti skill

Options:
  -g, --global              Install/uninstall globally under ~/.gemini/config/skills/bralti
      --providers=<name>    Target provider (default: antigravity)
      --target <dir>        Target project directory (defaults to current working directory)
  -h, --help                Show this help message
  -v, --version             Show version

Examples:
  npx bralti install
  npx bralti install --global
  npx bralti uninstall
`.trim());
}

function parseArgs(argv) {
  const opts = {
    command: "install",
    global: false,
    provider: "antigravity",
    target: process.cwd(),
    help: false,
    version: false,
  };

  const positional = [];
  for (let i = 0; i < argv.length; i++) {
    const arg = argv[i];
    if (arg === "-g" || arg === "--global") {
      opts.global = true;
    } else if (arg === "-h" || arg === "--help") {
      opts.help = true;
    } else if (arg === "-v" || arg === "--version") {
      opts.version = true;
    } else if (arg === "--target") {
      if (!argv[i + 1]) throw new Error("--target requires a directory path.");
      opts.target = path.resolve(argv[++i]);
    } else if (arg.startsWith("--target=")) {
      opts.target = path.resolve(arg.slice("--target=".length));
    } else if (arg === "--providers" || arg === "--provider" || arg === "--agent") {
      if (!argv[i + 1]) throw new Error(`${arg} requires a provider name.`);
      opts.provider = argv[++i].toLowerCase();
    } else if (arg.startsWith("--providers=")) {
      opts.provider = arg.slice("--providers=".length).toLowerCase();
    } else if (arg.startsWith("--provider=")) {
      opts.provider = arg.slice("--provider=".length).toLowerCase();
    } else if (arg.startsWith("--agent=")) {
      opts.provider = arg.slice("--agent=".length).toLowerCase();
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

function resolveDestination(opts) {
  return opts.global
    ? path.join(os.homedir(), ".gemini", "config", "skills", SKILL_DIR_NAME)
    : path.join(opts.target, ".agents", "skills", SKILL_DIR_NAME);
}

function install(opts) {
  if (opts.provider !== "antigravity") {
    console.log(`Note: Provider '${opts.provider}' is not yet customized; installing Antigravity .agents/skills/ layout.`);
  }

  const src = path.join(PKG_ROOT, ".agents", "skills", SKILL_DIR_NAME);
  const dest = resolveDestination(opts);
  if (path.resolve(src) === path.resolve(dest)) {
    console.log(`Already installed in place at: ${dest}`);
    return;
  }

  const existed = fs.existsSync(dest);
  fs.rmSync(dest, { recursive: true, force: true });
  fs.mkdirSync(path.dirname(dest), { recursive: true });
  fs.cpSync(src, dest, { recursive: true });

  console.log(`${existed ? "Updated" : "Installed"} BRALTI Engineering Workshop skill (v${PKG.version}):`);
  console.log(`  ${dest}`);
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

  if (opts.help) return printHelp();
  if (opts.version) return console.log(PKG.version);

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
