/**
 * A sliding-window rate limit, held in memory.
 *
 * WHY IN MEMORY. It stores no personal data at all, which a Postgres table
 * keyed on an address would (locked default L13). The app runs one Fly machine
 * (`min_machines_running = 0`, a single `shared-cpu-1x`), so there is exactly
 * one window and it is the right one. If the app is ever scaled to two machines
 * this becomes per-machine and the effective limit doubles, which is a known and
 * acceptable loosening rather than a silent break. It is documented here so the
 * next person scaling it knows to move this to Postgres or Redis.
 *
 * WHAT IT IS FOR. Michael's last campaign produced a batch of leads he later
 * researched and found to be fake (meeting line 184). This does not stop a
 * determined attacker; it stops a script from filling the table overnight and
 * making his phone buzz forty times.
 */

const WINDOW_MS = 60 * 60 * 1000;
const MAX_PER_WINDOW = 5;

const HITS_KEY = Symbol.for("spandesign.rateLimit.hits");
type GlobalWithHits = typeof globalThis & { [HITS_KEY]?: Map<string, number[]> };

function hits(): Map<string, number[]> {
  const globalWithHits = globalThis as GlobalWithHits;
  if (!globalWithHits[HITS_KEY]) globalWithHits[HITS_KEY] = new Map();
  return globalWithHits[HITS_KEY];
}

export type RateLimitResult = { allowed: boolean; remaining: number; retryAfterSeconds: number };

export function checkRateLimit(key: string, now = Date.now()): RateLimitResult {
  const store = hits();
  const recent = (store.get(key) ?? []).filter((at) => now - at < WINDOW_MS);

  if (recent.length >= MAX_PER_WINDOW) {
    const oldest = Math.min(...recent);
    store.set(key, recent);
    return {
      allowed: false,
      remaining: 0,
      retryAfterSeconds: Math.max(1, Math.ceil((WINDOW_MS - (now - oldest)) / 1000)),
    };
  }

  recent.push(now);
  store.set(key, recent);

  // Opportunistic sweep so a long-running process does not hold every key it has
  // ever seen. Cheap because the map is small by construction.
  if (store.size > 5000) {
    for (const [otherKey, times] of store) {
      if (times.every((at) => now - at >= WINDOW_MS)) store.delete(otherKey);
    }
  }

  return { allowed: true, remaining: MAX_PER_WINDOW - recent.length, retryAfterSeconds: 0 };
}

/** Exposed so a test can start from a known state. */
export function resetRateLimit(): void {
  hits().clear();
}
