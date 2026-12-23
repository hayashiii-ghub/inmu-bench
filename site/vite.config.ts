import { createReadStream, readFileSync, statSync } from "node:fs";
import { cloudflare } from "@cloudflare/vite-plugin";
import { defineConfig, type Plugin } from "vite-plus";
import { files, page, play } from "./src/page.ts";

const TYPES: Record<string, string> = {
  html: "text/html; charset=utf-8",
  js: "text/javascript",
  mjs: "text/javascript",
  css: "text/css",
  json: "application/json",
  svg: "image/svg+xml",
  png: "image/png",
  webp: "image/webp",
  jpg: "image/jpeg",
  mp4: "video/mp4",
  wasm: "application/wasm",
};

// ページは README と runs/ から毎回組み立てる。動画と完成品は site/ の外にあるので、書いたまま配る。
const bench = (): Plugin => ({
  name: "inmu-bench",
  transformIndexHtml: {
    order: "pre",
    handler: (_, { path }) => (path.endsWith("/play/index.html") ? play() : page()),
  },
  configureServer(server) {
    server.middlewares.use((request, response, next) => {
      const path = new URL(request.url ?? "/", "http://localhost").pathname.slice(1);
      const file = files().get(path.endsWith("/") ? `${path}index.html` : path);
      if (!file) return next();
      response.setHeader("content-type", TYPES[file.split(".").at(-1) ?? ""] ?? "text/plain");
      response.setHeader("content-length", statSync(file).size);
      createReadStream(file).pipe(response);
    });
  },
  generateBundle() {
    for (const [fileName, file] of files()) {
      this.emitFile({ type: "asset", fileName, source: readFileSync(file) });
    }
  },
});

export default defineConfig({
  // テストはビルド結果と元のファイルを確かめるだけなので、Worker を起動しない。
  plugins: process.env.VITEST ? [] : [bench(), cloudflare()],
  environments: {
    client: { build: { rolldownOptions: { input: ["index.html", "play/index.html"] } } },
  },
  server: { host: "0.0.0.0", port: 8798 },
  fmt: { ignorePatterns: ["public/**"] },
  lint: { options: { typeAware: true, typeCheck: true } },
});
