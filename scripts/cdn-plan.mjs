// Which files go into which jsDelivr branch (cdn-*). Shared by publish-cdn.mjs and validate.mjs.
//
// catalog.cdn.shards maps a path prefix to a branch; the longest matching prefix wins.
// Every branch also gets the small common files (README.md, CREDITS.md, LICENSE, LICENSES/).
// catalog.cdn.pinned (optional) lists extra paths a branch keeps serving, so URLs that older app builds use stay valid.
export const COMMON = ['README.md', 'CREDITS.md', 'LICENSE', 'LICENSES/'];

export function refFor(shards, path) {
  let best = null;
  for (const prefix of Object.keys(shards)) if (path.startsWith(prefix) && (!best || prefix.length > best.length)) best = prefix;
  return best === null ? null : shards[best];
}

// files: [{ path, size }] of the repository tree. Returns { ref: { files: [paths], bytes } }.
export function planShards(catalog, files) {
  const shards = catalog.cdn.shards;
  const pinned = catalog.cdn.pinned || {};
  const plan = {};
  for (const ref of new Set(Object.values(shards))) plan[ref] = { files: [], bytes: 0 };
  const isCommon = (p) => COMMON.some((c) => (c.endsWith('/') ? p.startsWith(c) : p === c));
  const add = (ref, f) => { plan[ref].files.push(f.path); plan[ref].bytes += f.size; };
  const byPath = new Map(files.map((f) => [f.path, f]));
  for (const f of files) {
    if (isCommon(f.path)) { for (const ref of Object.keys(plan)) add(ref, f); continue; }
    const ref = refFor(shards, f.path);
    if (ref) add(ref, f);
  }
  for (const [ref, paths] of Object.entries(pinned)) {
    if (!plan[ref]) plan[ref] = { files: [], bytes: 0 };
    const have = new Set(plan[ref].files);
    for (const p of paths) if (byPath.has(p) && !have.has(p)) add(ref, byPath.get(p));
  }
  return plan;
}
