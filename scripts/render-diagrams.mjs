// 把 diagrams/*.mmd 轉成 public/diagrams/*.svg
// 需要：@mermaid-js/mermaid-cli（mmdc）與一個 Chromium。
// 用法：MMDC=/path/to/mmdc CHROME=/path/to/chrome npm run diagrams
import { execFileSync } from 'node:child_process';
import { readdirSync, writeFileSync, mkdtempSync } from 'node:fs';
import { join } from 'node:path';
import { tmpdir } from 'node:os';

const mmdc = process.env.MMDC || 'mmdc';
const chrome = process.env.CHROME;
const dir = 'diagrams';
const out = 'public/diagrams';
const pp = join(mkdtempSync(join(tmpdir(), 'mmdc-')), 'puppeteer.json');
writeFileSync(pp, JSON.stringify({ ...(chrome ? { executablePath: chrome } : {}), args: ['--no-sandbox'] }));
for (const f of readdirSync(dir).filter((x) => x.endsWith('.mmd'))) {
  const target = join(out, f.replace(/\.mmd$/, '.svg'));
  execFileSync(mmdc, ['-i', join(dir, f), '-o', target, '-c', join(dir, 'mermaid-config.json'), '-p', pp, '-b', 'white'], { stdio: 'inherit' });
}
