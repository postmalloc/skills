#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const skillRoot = path.resolve(__dirname, "..");
const command = process.argv[2];

function usage() {
  console.log(`Intent Compiler skill

Package path:
  ${skillRoot}

Commands:
  intent-compiler path
  intent-compiler copy [target]

Default target:
  .agents/skills/intent-compiler`);
}

function copySkill(targetArg) {
  const target = path.resolve(process.cwd(), targetArg || ".agents/skills/intent-compiler");
  if (fs.existsSync(target)) {
    console.error(`Target already exists: ${target}`);
    process.exitCode = 1;
    return;
  }
  fs.mkdirSync(path.dirname(target), { recursive: true });
  fs.cpSync(skillRoot, target, {
    recursive: true,
    filter: (source) => {
      const relative = path.relative(skillRoot, source);
      return !relative.startsWith("node_modules") && !relative.startsWith("dist");
    }
  });
  console.log(target);
}

if (!command) {
  usage();
} else if (command === "path") {
  console.log(skillRoot);
} else if (command === "copy") {
  copySkill(process.argv[3]);
} else if (command === "help" || command === "--help" || command === "-h") {
  usage();
} else {
  console.error(`Unknown command: ${command}`);
  usage();
  process.exitCode = 1;
}
