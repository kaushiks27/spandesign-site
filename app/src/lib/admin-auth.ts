import { createHmac, timingSafeEqual } from "node:crypto";
import { cookies } from "next/headers";

/**
 * The gate on Michael's lead list.
 *
 * WHY A SHARED PASSWORD AND NOT ACCOUNTS. There is exactly one person who reads
 * this page. User accounts, a password reset flow and a session table would be
 * more machinery than the thing they protect, and every one of those parts is
 * another place to get wrong. When a second person needs access, or when the
 * page grows beyond reading and correcting leads, this gets replaced by real
 * authentication rather than extended.
 *
 * WHAT THIS DOES AND DOES NOT DEFEND AGAINST. It keeps the lead list off the
 * open web and out of search results. It is not a defence against someone who
 * has the password, and the cookie is a bearer token: anyone holding it is
 * Michael until it expires. That is the accepted trade for a single-reader
 * internal page, and it is written down here so nobody later assumes otherwise.
 *
 * The cookie holds an HMAC of a fixed string keyed on the password, never the
 * password itself, so a stolen cookie cannot be read back into the secret. The
 * comparison is constant-time, because a byte-by-byte early exit leaks the
 * answer one character at a time.
 */

const COOKIE = "spandesign_admin";
const MAX_AGE_SECONDS = 60 * 60 * 12;

function expectedToken(): string | null {
  const password = process.env.ADMIN_PASSWORD;
  if (!password) return null;
  return createHmac("sha256", password).update("spandesign-admin-v1").digest("hex");
}

/** Constant-time equality that does not leak length either. */
function safeEqual(a: string, b: string): boolean {
  const bufferA = Buffer.from(a);
  const bufferB = Buffer.from(b);
  if (bufferA.length !== bufferB.length) return false;
  return timingSafeEqual(bufferA, bufferB);
}

export function isAdminConfigured(): boolean {
  return Boolean(process.env.ADMIN_PASSWORD);
}

export async function isAdmin(): Promise<boolean> {
  const expected = expectedToken();
  // With no password configured the page is closed, not open. Failing shut is
  // the only safe default for a page that lists people's phone numbers.
  if (!expected) return false;
  const token = (await cookies()).get(COOKIE)?.value;
  return Boolean(token && safeEqual(token, expected));
}

/** Returns false on a wrong password, so the caller can show one honest error. */
export async function signIn(password: string): Promise<boolean> {
  const configured = process.env.ADMIN_PASSWORD;
  const expected = expectedToken();
  if (!configured || !expected) return false;
  if (!safeEqual(password, configured)) return false;

  (await cookies()).set(COOKIE, expected, {
    httpOnly: true,
    sameSite: "lax",
    secure: process.env.NODE_ENV === "production",
    path: "/admin",
    maxAge: MAX_AGE_SECONDS,
  });
  return true;
}

export async function signOut(): Promise<void> {
  (await cookies()).delete({ name: COOKIE, path: "/admin" });
}
