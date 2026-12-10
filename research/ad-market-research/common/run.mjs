// 在 Node.js 18+ 里运行某篇研究的 compute.js，把结果写进 data/。
// 用法（在研究文件夹里）：node ../common/run.mjs STUDY10 data/results.json
import fs from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";

const [fnName, outFile] = process.argv.slice(2);
await import(pathToFileURL(path.resolve(path.dirname(new URL(import.meta.url).pathname), "browser.js")).href);
await import(pathToFileURL(path.resolve("compute.js")).href);
const res = await globalThis[fnName]();
fs.mkdirSync(path.dirname(outFile), { recursive: true });
fs.writeFileSync(outFile, JSON.stringify(res));
console.log("wrote", outFile);
