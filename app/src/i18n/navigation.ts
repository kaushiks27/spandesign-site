import { createNavigation } from "next-intl/navigation";
import { routing } from "./routing";

/**
 * Locale-aware navigation primitives. Components import `Link` and
 * `usePathname` from here, never from `next/link` or `next/navigation`, so a
 * language switch keeps the current page instead of dropping to the home page.
 */
export const { Link, redirect, usePathname, useRouter, getPathname } =
  createNavigation(routing);
