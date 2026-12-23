// 会話の記録から、依頼から納品までの時間と使用量を出す: node measure.mjs 記録.jsonl [納品の時刻]
// ponytail: Claude Code の記録の形だけに対応。ほかの道具で作った回は record.json に手で書く
import fs from 'node:fs';
import readline from 'node:readline';

const [file, until] = process.argv.slice(2), limit = until ? Date.parse(until) : Infinity, usage = new Map();
let start, end, model, toolCalls = 0, compactions = 0;
for await (const line of readline.createInterface({ input: fs.createReadStream(file) })) {
  let e; try { e = JSON.parse(line); } catch { continue; }
  const at = Date.parse(e.timestamp);
  if (at > limit) break;
  if (e.subtype === 'compact_boundary') compactions++;
  if (e.type === 'user' && !e.isMeta) start ??= at;
  if (e.type !== 'assistant' || e.message.model === '<synthetic>') continue;
  // 1つの返答が何行にも分かれ、どの行にも同じ番号と使用量が付くので、番号ごとに1回だけ数える
  end = at; model = e.message.model; usage.set(e.message.id, e.message.usage);
  toolCalls += e.message.content.filter(c => c.type === 'tool_use').length;
}
if (!start || !end) throw new Error('依頼か返答が見つかりません: ' + file);
const sum = k => [...usage.values()].reduce((a, u) => a + (u[k] || 0), 0);
console.log(JSON.stringify({
  model, start: new Date(start).toISOString(), delivered: new Date(end).toISOString(), hours: +((end - start) / 36e5).toFixed(2),
  replies: usage.size, toolCalls, compactions,
  tokens: { output: sum('output_tokens'), input: sum('input_tokens'), cacheRead: sum('cache_read_input_tokens'), cacheWrite: sum('cache_creation_input_tokens') },
}, null, 2));
