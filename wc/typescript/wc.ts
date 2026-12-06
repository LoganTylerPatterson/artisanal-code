import { readFileSync } from "node:fs";

// run with npx tsx wc.ts -c {file}
const args = process.argv.slice(2);
let flag = args[0]?.startsWith('-') ? args.shift() : undefined;
let filename = args.shift();

try {
  const buffer = readFileSync(filename ?? 0);
  const text = buffer.toString("utf-8");
  const byteCount = buffer.length;
  const lineCount = text.split('\n').length - 1;
  const wordCount = text.split(/\s+/).filter(Boolean).length;
  const characterCount = text.length;

  if (flag == '-c'){
    console.log(`${byteCount} ${filename}`);
  } else if (flag == '-l') {
    console.log(`${lineCount} ${filename}`)
  } else if (flag == '-w') {
    console.log(`${wordCount} ${filename}`);
  } else if (flag === '-m') {
    console.log(`${characterCount} ${filename}`);
  } else {
    console.log(`${byteCount} ${lineCount} ${wordCount} ${filename}`)
  }
} catch (error) {
  console.error(error);
  console.error(`ccwc: ${filename}: Unable to read file`);
  process.exit(1);
}
