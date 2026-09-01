import { Pool } from "pg";

/**
 * The Postgres pool.
 *
 * One pool per process, cached on `globalThis` because Next's dev server
 * re-evaluates modules on every edit and a fresh `Pool` per reload leaks
 * connections until the database refuses new ones. The cache is keyed on a
 * symbol so nothing else can collide with it.
 *
 * CONNECTING. `spandesign-site-db` has a private ingress address only
 * (`fdaa:b8:cf83:0:1::4`), no public route: that is the privacy posture from
 * CLAUDE.md principle 8, not an oversight. In production the Fly app reaches it
 * over the internal network using the attached `DATABASE_URL` secret. Locally,
 * `flyctl proxy 5432 -a spandesign-site-db` forwards it to localhost and
 * `.env.local` points at that. There is no third path, and there is deliberately
 * no fallback to an in-memory store: a fallback that silently accepts leads
 * while storing them nowhere is worse than a visible failure.
 */

const POOL_KEY = Symbol.for("spandesign.pg.pool");

type GlobalWithPool = typeof globalThis & { [POOL_KEY]?: Pool };

export function getPool(): Pool {
  const globalWithPool = globalThis as GlobalWithPool;
  if (!globalWithPool[POOL_KEY]) {
    const connectionString = process.env.DATABASE_URL;
    if (!connectionString) {
      throw new Error(
        "DATABASE_URL is not set. In production it is a Fly secret; locally, run " +
          "`flyctl proxy 5432 -a spandesign-site-db` and point .env.local at localhost.",
      );
    }
    globalWithPool[POOL_KEY] = new Pool({
      connectionString,
      // Small: this app writes one row per lead, it is not a busy service, and
      // Fly's Postgres has a modest connection ceiling shared with other apps.
      max: 4,
      idleTimeoutMillis: 30_000,
      connectionTimeoutMillis: 10_000,
      // Fly's internal network is already private; its Postgres image does not
      // present a public CA-signed certificate, so verification is off for the
      // internal hop only. The traffic never leaves Fly's WireGuard mesh.
      ssl: connectionString.includes("localhost") ? false : { rejectUnauthorized: false },
    });
  }
  return globalWithPool[POOL_KEY];
}

/** True when the app is configured to reach a database at all. Lets a page explain itself instead of crashing. */
export function isDatabaseConfigured(): boolean {
  return Boolean(process.env.DATABASE_URL);
}
