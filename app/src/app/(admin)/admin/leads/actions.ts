"use server";

import { revalidatePath } from "next/cache";
import { isAdmin, signIn, signOut } from "@/lib/admin-auth";
import { overrideScore } from "@/lib/leads";
import type { LeadScore } from "@/lib/quiz";

/**
 * The two things Michael can do on the lead list: get in, and disagree with a
 * score.
 *
 * Every action re-checks `isAdmin()` for itself. A server action is a public
 * endpoint: it is reachable by anyone who can construct the request, and the
 * fact that the page rendering the button was gated does not gate the button.
 */

export type SignInState = { error: string | null };

export async function signInAction(_previous: SignInState, formData: FormData): Promise<SignInState> {
  const password = String(formData.get("password") ?? "");
  const ok = await signIn(password);
  if (!ok) return { error: "Onjuist wachtwoord." };
  revalidatePath("/admin/leads");
  return { error: null };
}

export async function signOutAction(): Promise<void> {
  await signOut();
  revalidatePath("/admin/leads");
}

const SCORES: LeadScore[] = ["hot", "warm", "cold"];

export async function overrideAction(formData: FormData): Promise<void> {
  if (!(await isAdmin())) return;

  const id = Number(formData.get("id"));
  if (!Number.isInteger(id) || id <= 0) return;

  const raw = String(formData.get("score") ?? "");
  // An empty value clears the override and restores the computed score.
  const score = SCORES.includes(raw as LeadScore) ? (raw as LeadScore) : null;
  const note = String(formData.get("note") ?? "");

  await overrideScore(id, score, note);
  revalidatePath("/admin/leads");
}
