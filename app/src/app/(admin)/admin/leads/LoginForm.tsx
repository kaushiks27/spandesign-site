"use client";

import { useActionState } from "react";
import { signInAction, type SignInState } from "./actions";

/**
 * The gate.
 *
 * One field and one honest error. There is deliberately no "forgot password"
 * and no hint about whether the password was close: this page lists people's
 * phone numbers, and every extra signal is a hint to someone who should not be
 * here.
 */
export function LoginForm() {
  const [state, formAction, pending] = useActionState<SignInState, FormData>(signInAction, {
    error: null,
  });

  return (
    <form action={formAction} className="mx-auto mt-[12vh] w-full max-w-[var(--panel)] px-6">
      <h1
        className="text-2xl font-semibold text-ink"
        style={{ lineHeight: "var(--leading-title)", letterSpacing: "var(--tracking-title)" }}
      >
        Leads
      </h1>
      <p className="mt-2 text-base text-ink-70">Aanvragen via de website.</p>

      <label htmlFor="password" className="mt-8 block text-sm font-medium text-ink">
        Wachtwoord
      </label>
      <input
        id="password"
        name="password"
        type="password"
        autoComplete="current-password"
        required
        className="mt-2 w-full rounded-[var(--radius-md)] border border-ink-15 bg-paper px-4 py-3 text-base text-ink"
      />

      <div aria-live="polite">
        {state.error && <p className="mt-3 text-sm text-brand-deep">{state.error}</p>}
      </div>

      <button
        type="submit"
        disabled={pending}
        className="press mt-6 inline-flex w-full items-center justify-center rounded-full bg-brand-text px-7 py-3.5 text-base font-medium text-white transition-colors duration-[var(--dur-fast)] hover:bg-brand-deep disabled:opacity-70"
      >
        {pending ? "Bezig" : "Inloggen"}
      </button>
    </form>
  );
}
