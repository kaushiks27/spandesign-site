"use client";

import { useLocale, useTranslations } from "next-intl";
import { useCallback, useId, useMemo, useRef, useState } from "react";
import {
  BUDGET_KNOWN,
  BUILDING_TYPES,
  ROOM_NEEDS,
  ROOM_SIZES,
  STAGES,
  TIMELINES,
  type BuildingType,
  type RoomNeed,
  type RoomSize,
  type Stage,
  type Timeline,
} from "@/lib/quiz";

/**
 * The quiz. It replaces the contact form (locked default L4).
 *
 * WHY ONE QUESTION PER SCREEN. A single page of nine fields is a form, and a
 * form is what Michael already has. Asking one thing at a time is what makes a
 * director answer "we are ready to build" honestly instead of scanning for the
 * smallest set of boxes that gets them a price. It also means the visitor is
 * never looking at a question they have not reached.
 *
 * WHY THE CONTACT DETAILS ARE LAST. Everything before them costs the visitor
 * nothing to answer. By the time the phone number is asked they have spent two
 * minutes describing their room, which is the point at which asking is
 * reasonable. Asking first is what turns this back into a contact form.
 *
 * WHY SINGLE-CHOICE STEPS ADVANCE THEMSELVES. Picking an answer and then
 * pressing Next is two actions for one decision. The selection is shown for a
 * beat first so the choice is visibly registered, and Back is on every screen,
 * so nothing is lost (apple-design §16.2, agency). Multi-select cannot do this:
 * there is no way to know the visitor is finished, so it keeps its Next.
 *
 * ACCESSIBILITY. The options are real radios and checkboxes inside labels, not
 * styled buttons, so arrow-key navigation, grouping and the accessible name all
 * come from the platform. Each step is a fieldset with a legend, and the
 * heading is what a screen reader lands on when the step changes.
 */

type StepId = "buildingType" | "roomNeed" | "roomSize" | "stage" | "timeline" | "budgetKnown" | "contact";

const STEPS: StepId[] = [
  "buildingType",
  "roomNeed",
  "roomSize",
  "stage",
  "timeline",
  "budgetKnown",
  "contact",
];

/** The single-choice steps and the options each renders, in the order asked. */
const SINGLE_CHOICE = {
  buildingType: BUILDING_TYPES,
  roomSize: ROOM_SIZES,
  stage: STAGES,
  timeline: TIMELINES,
  budgetKnown: BUDGET_KNOWN,
} as const;

type Answers = {
  buildingType: BuildingType | null;
  roomNeed: RoomNeed[];
  roomSize: RoomSize | null;
  stage: Stage | null;
  timeline: Timeline | null;
  budgetKnown: "ja" | "nee" | null;
  name: string;
  company: string;
  email: string;
  phone: string;
  note: string;
  consent: boolean;
};

const EMPTY: Answers = {
  buildingType: null,
  roomNeed: [],
  roomSize: null,
  stage: null,
  timeline: null,
  budgetKnown: null,
  name: "",
  company: "",
  email: "",
  phone: "",
  note: "",
  consent: false,
};

type Status = "editing" | "sending" | "done";
type ErrorKind = "fields" | "generic" | "rateLimited" | "storage" | null;

export function Quiz() {
  const t = useTranslations("quizForm");
  const tc = useTranslations("contact");
  const locale = useLocale();
  const fieldId = useId();

  const [answers, setAnswers] = useState<Answers>(EMPTY);
  const [step, setStep] = useState(0);
  const [direction, setDirection] = useState<"forward" | "back">("forward");
  const [status, setStatus] = useState<Status>("editing");
  const [errorKind, setErrorKind] = useState<ErrorKind>(null);
  const [fieldErrors, setFieldErrors] = useState<string[]>([]);
  const [honeypot, setHoneypot] = useState("");

  // Set once, on first render. The server rejects a submission that arrives
  // faster than a human could produce one.
  const [startedAt] = useState(() => Date.now());
  const headingRef = useRef<HTMLHeadingElement>(null);
  const advanceTimer = useRef<ReturnType<typeof setTimeout> | null>(null);

  const stepId = STEPS[step];
  const isLast = step === STEPS.length - 1;
  const phone = tc("phone");

  /**
   * Moves focus to the new step's heading so a screen reader announces the
   * question rather than leaving the user on a button that has just vanished.
   */
  const focusHeading = useCallback(() => {
    // The heading is rendered by the next paint, after the key change remounts it.
    requestAnimationFrame(() => headingRef.current?.focus());
  }, []);

  const goTo = useCallback(
    (next: number, dir: "forward" | "back") => {
      setDirection(dir);
      setStep(next);
      setErrorKind(null);
      focusHeading();
    },
    [focusHeading],
  );

  const goNext = useCallback(() => goTo(Math.min(step + 1, STEPS.length - 1), "forward"), [goTo, step]);
  const goBack = useCallback(() => {
    if (advanceTimer.current) clearTimeout(advanceTimer.current);
    goTo(Math.max(step - 1, 0), "back");
  }, [goTo, step]);

  /** A single choice records the answer, shows it for a beat, then moves on. */
  const chooseSingle = useCallback(
    (key: keyof typeof SINGLE_CHOICE, value: string) => {
      setAnswers((previous) => ({ ...previous, [key]: value }));
      if (advanceTimer.current) clearTimeout(advanceTimer.current);
      const reduced =
        typeof window !== "undefined" &&
        window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      // Under reduced motion the pause has nothing to show, so it is dropped.
      advanceTimer.current = setTimeout(goNext, reduced ? 0 : 260);
    },
    [goNext],
  );

  const toggleNeed = useCallback((need: RoomNeed) => {
    setAnswers((previous) => ({
      ...previous,
      roomNeed: previous.roomNeed.includes(need)
        ? previous.roomNeed.filter((existing) => existing !== need)
        : [...previous.roomNeed, need],
    }));
  }, []);

  /** Mirrors the server's rules so the visitor is told before they submit. */
  const contactErrors = useMemo(() => {
    const errors: string[] = [];
    if (!answers.name.trim()) errors.push("name");
    if (!answers.email.includes("@") || !answers.email.includes(".") || answers.email.trim().length < 6) {
      errors.push("email");
    }
    if (answers.phone.replace(/\D/g, "").length < 8) errors.push("phone");
    if (!answers.consent) errors.push("consent");
    return errors;
  }, [answers.name, answers.email, answers.phone, answers.consent]);

  async function submit() {
    setFieldErrors(contactErrors);
    if (contactErrors.length) {
      setErrorKind("fields");
      return;
    }

    setStatus("sending");
    setErrorKind(null);

    try {
      // Trailing slash on purpose. `trailingSlash: true` (S-5, so the Dutch urls
      // stay byte-identical to WordPress) makes `/api/leads` redirect here, and a
      // redirected POST is a POST whose body can be dropped: a quiz that loses
      // leads silently. Posting to the canonical form means there is no redirect
      // to survive.
      const response = await fetch("/api/leads/", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          ...answers,
          website: honeypot,
          startedAt,
          locale,
          sourcePage: typeof window !== "undefined" ? window.location.pathname : "/contact",
        }),
      });

      if (response.ok) {
        setStatus("done");
        focusHeading();
        return;
      }

      setStatus("editing");
      if (response.status === 429) setErrorKind("rateLimited");
      else if (response.status === 503) setErrorKind("storage");
      else if (response.status === 422) {
        const body = (await response.json().catch(() => ({}))) as { fields?: string[] };
        setFieldErrors(body.fields ?? []);
        setErrorKind("fields");
      } else setErrorKind("generic");
    } catch {
      setStatus("editing");
      setErrorKind("generic");
    }
  }

  /* ---------------------------------------------------------------------- */
  /* Done                                                                   */
  /* ---------------------------------------------------------------------- */

  if (status === "done") {
    return (
      <section className="mx-auto w-full max-w-[var(--container)] px-6 py-[var(--space-3xl)] sm:px-8">
        <div className="max-w-[var(--measure)]">
          <h2
            ref={headingRef}
            tabIndex={-1}
            className="text-[clamp(1.75rem,4vw,2.5rem)] font-semibold text-ink outline-none"
            style={{ lineHeight: "var(--leading-title)", letterSpacing: "var(--tracking-title)" }}
          >
            {t("success.heading")}
          </h2>
          <p className="mt-5 text-lg text-ink-70">{t("success.body", { phone })}</p>
          <button
            type="button"
            className="press mt-9 inline-flex items-center justify-center rounded-full border border-ink-15 px-7 py-3.5 text-base font-medium text-ink transition-colors duration-[var(--dur-fast)] hover:bg-ink-08"
            onClick={() => {
              setAnswers(EMPTY);
              setFieldErrors([]);
              setStatus("editing");
              goTo(0, "back");
            }}
          >
            {t("success.again")}
          </button>
        </div>
      </section>
    );
  }

  /* ---------------------------------------------------------------------- */
  /* The steps                                                              */
  /* ---------------------------------------------------------------------- */

  const progress = ((step + 1) / STEPS.length) * 100;

  return (
    <section className="mx-auto w-full max-w-[var(--container)] px-6 py-[var(--space-2xl)] sm:px-8">
      <div className="max-w-[var(--measure)]">
        {/* Progress. Both a bar and a sentence: the bar is fast to read and the
            sentence is what a screen reader announces. */}
        <div className="mb-10">
          <p
            data-quiz-progress
            className="text-xs font-medium uppercase text-ink-50"
            style={{ letterSpacing: "var(--tracking-label)" }}
          >
            <span data-numeric>{t("progress", { current: step + 1, total: STEPS.length })}</span>
          </p>
          <div className="mt-3 h-1 w-full overflow-hidden rounded-full bg-ink-15" aria-hidden="true">
            <div
              className="progress-fill h-full w-full bg-brand"
              style={{ transform: `scaleX(${progress / 100})` }}
            />
          </div>
        </div>

        {/* `key` remounts on every step so @starting-style runs the entry. */}
        <div key={step} className="step-enter" data-dir={direction}>
          {stepId === "contact" ? (
            <ContactStep
              answers={answers}
              setAnswers={setAnswers}
              fieldErrors={fieldErrors}
              fieldId={fieldId}
              headingRef={headingRef}
              honeypot={honeypot}
              setHoneypot={setHoneypot}
            />
          ) : stepId === "roomNeed" ? (
            <fieldset className="border-0 p-0">
              <legend className="sr-only">{t("questions.roomNeed")}</legend>
              <h2
                ref={headingRef}
                tabIndex={-1}
                className="text-[clamp(1.5rem,3.5vw,2.25rem)] font-semibold text-ink outline-none"
                style={{ lineHeight: "var(--leading-title)", letterSpacing: "var(--tracking-title)" }}
              >
                {t("questions.roomNeed")}
              </h2>
              <p className="mt-3 text-base text-ink-70">{t("questions.roomNeedHelp")}</p>
              <div className="mt-8 grid gap-3">
                {ROOM_NEEDS.map((need) => (
                  <OptionRow
                    key={need}
                    type="checkbox"
                    name="roomNeed"
                    value={need}
                    checked={answers.roomNeed.includes(need)}
                    onChange={() => toggleNeed(need)}
                    label={t(`options.roomNeed.${need}`)}
                  />
                ))}
              </div>
            </fieldset>
          ) : (
            <fieldset className="border-0 p-0">
              <legend className="sr-only">{t(`questions.${stepId}`)}</legend>
              <h2
                ref={headingRef}
                tabIndex={-1}
                className="text-[clamp(1.5rem,3.5vw,2.25rem)] font-semibold text-ink outline-none"
                style={{ lineHeight: "var(--leading-title)", letterSpacing: "var(--tracking-title)" }}
              >
                {t(`questions.${stepId}`)}
              </h2>
              {(stepId === "roomSize" || stepId === "budgetKnown") && (
                <p className="mt-3 text-base text-ink-70">{t(`questions.${stepId}Help`)}</p>
              )}
              <div className="mt-8 grid gap-3">
                {SINGLE_CHOICE[stepId as keyof typeof SINGLE_CHOICE].map((option: string) => (
                  <OptionRow
                    key={option}
                    type="radio"
                    name={stepId}
                    value={option}
                    checked={answers[stepId as keyof typeof SINGLE_CHOICE] === option}
                    onChange={() => chooseSingle(stepId as keyof typeof SINGLE_CHOICE, option)}
                    label={t(`options.${stepId}.${option}`)}
                  />
                ))}
              </div>
            </fieldset>
          )}
        </div>

        {/* Errors sit above the controls, and are announced when they appear. */}
        <div aria-live="polite" className="mt-8 empty:mt-0">
          {errorKind && (
            <p className="rounded-[var(--radius-md)] border border-ink-15 bg-brand-wash px-5 py-4 text-base text-ink">
              {errorKind === "fields" ? t("errors.fields") : t(`errors.${errorKind}`, { phone })}
            </p>
          )}
        </div>

        <div className="mt-10 flex flex-wrap items-center gap-4">
          {step > 0 && (
            <button
              type="button"
              onClick={goBack}
              className="press inline-flex items-center justify-center rounded-full border border-ink-15 px-6 py-3 text-base font-medium text-ink transition-colors duration-[var(--dur-fast)] hover:bg-ink-08"
            >
              {t("back")}
            </button>
          )}

          {isLast ? (
            <button
              type="button"
              onClick={submit}
              disabled={status === "sending"}
              className="press inline-flex items-center justify-center rounded-full bg-brand-text px-7 py-3.5 text-base font-medium text-white transition-colors duration-[var(--dur-fast)] hover:bg-brand-deep disabled:opacity-70"
            >
              {status === "sending" ? t("submitting") : t("submit")}
            </button>
          ) : (
            stepId === "roomNeed" && (
              <button
                type="button"
                onClick={goNext}
                className="press inline-flex items-center justify-center rounded-full bg-brand-text px-7 py-3.5 text-base font-medium text-white transition-colors duration-[var(--dur-fast)] hover:bg-brand-deep"
              >
                {t("next")}
              </button>
            )
          )}
        </div>
      </div>
    </section>
  );
}

/* -------------------------------------------------------------------------- */
/* One option                                                                 */
/* -------------------------------------------------------------------------- */

/**
 * A real input inside a label.
 *
 * The input is visually hidden rather than `display: none`, so it still takes
 * focus and still exposes its checked state; the label carries the styling and
 * the whole row is the hit target, which is what makes this comfortable at
 * 375px. The checked ring uses `--brand`, legal here because a border is a
 * non-text element needing 3:1 and it measures 4.03:1.
 */
function OptionRow({
  type,
  name,
  value,
  checked,
  onChange,
  label,
}: {
  type: "radio" | "checkbox";
  name: string;
  value: string;
  checked: boolean;
  onChange: () => void;
  label: string;
}) {
  return (
    <label
      className={`press flex cursor-pointer items-center gap-4 rounded-[var(--radius-md)] border bg-paper px-5 py-4 text-base transition-colors duration-[var(--dur-fast)] has-[:focus-visible]:outline has-[:focus-visible]:outline-2 has-[:focus-visible]:outline-offset-2 has-[:focus-visible]:outline-[var(--brand)] ${
        checked ? "border-brand bg-brand-wash text-ink" : "border-ink-15 text-ink hover:bg-ink-08"
      }`}
    >
      <input
        type={type}
        name={name}
        value={value}
        checked={checked}
        onChange={onChange}
        className="sr-only"
      />
      <span
        aria-hidden="true"
        className={`flex h-5 w-5 shrink-0 items-center justify-center border-2 transition-colors duration-[var(--dur-fast)] ${
          type === "radio" ? "rounded-full" : "rounded-[0.25rem]"
        } ${checked ? "border-brand bg-brand" : "border-ink-50 bg-paper"}`}
      >
        {checked && (
          <svg viewBox="0 0 12 12" className="h-3 w-3" fill="none" stroke="#ffffff" strokeWidth="2.5">
            <path d="M2 6.5 4.75 9 10 3.5" strokeLinecap="round" strokeLinejoin="round" />
          </svg>
        )}
      </span>
      <span>{label}</span>
    </label>
  );
}

/* -------------------------------------------------------------------------- */
/* The last step                                                              */
/* -------------------------------------------------------------------------- */

function ContactStep({
  answers,
  setAnswers,
  fieldErrors,
  fieldId,
  headingRef,
  honeypot,
  setHoneypot,
}: {
  answers: Answers;
  setAnswers: React.Dispatch<React.SetStateAction<Answers>>;
  fieldErrors: string[];
  fieldId: string;
  headingRef: React.RefObject<HTMLHeadingElement | null>;
  honeypot: string;
  setHoneypot: (value: string) => void;
}) {
  const t = useTranslations("quizForm");
  const set = (key: keyof Answers) => (event: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) =>
    setAnswers((previous) => ({ ...previous, [key]: event.target.value }));

  const invalid = (field: string) => fieldErrors.includes(field);

  return (
    <div>
      <h2
        ref={headingRef}
        tabIndex={-1}
        className="text-[clamp(1.5rem,3.5vw,2.25rem)] font-semibold text-ink outline-none"
        style={{ lineHeight: "var(--leading-title)", letterSpacing: "var(--tracking-title)" }}
      >
        {t("questions.contact")}
      </h2>
      <p className="mt-3 text-base text-ink-70">{t("questions.contactHelp")}</p>

      <div className="mt-8 grid gap-5">
        <Field
          id={`${fieldId}-name`}
          label={t("fields.name")}
          value={answers.name}
          onChange={set("name")}
          autoComplete="name"
          invalid={invalid("name")}
        />
        <Field
          id={`${fieldId}-company`}
          label={`${t("fields.company")} (${t("optional")})`}
          value={answers.company}
          onChange={set("company")}
          autoComplete="organization"
          invalid={false}
        />
        <Field
          id={`${fieldId}-phone`}
          label={t("fields.phone")}
          value={answers.phone}
          onChange={set("phone")}
          autoComplete="tel"
          type="tel"
          inputMode="tel"
          invalid={invalid("phone")}
        />
        <Field
          id={`${fieldId}-email`}
          label={t("fields.email")}
          value={answers.email}
          onChange={set("email")}
          autoComplete="email"
          type="email"
          inputMode="email"
          invalid={invalid("email")}
        />

        <div>
          <label htmlFor={`${fieldId}-note`} className="block text-sm font-medium text-ink">
            {`${t("fields.note")} (${t("optional")})`}
          </label>
          <textarea
            id={`${fieldId}-note`}
            rows={3}
            value={answers.note}
            onChange={set("note")}
            className="mt-2 w-full rounded-[var(--radius-md)] border border-ink-15 bg-paper px-4 py-3 text-base text-ink"
          />
        </div>

        {/* The honeypot. Hidden from people, visible to a bot that fills every field. */}
        <div className="honeypot" aria-hidden="true">
          <label htmlFor={`${fieldId}-website`}>Website</label>
          <input
            id={`${fieldId}-website`}
            name="website"
            type="text"
            tabIndex={-1}
            autoComplete="off"
            value={honeypot}
            onChange={(event) => setHoneypot(event.target.value)}
          />
        </div>

        <label
          className={`flex cursor-pointer items-start gap-3 rounded-[var(--radius-md)] border px-5 py-4 text-base ${
            invalid("consent") ? "border-brand-deep bg-brand-wash" : "border-ink-15 bg-paper"
          }`}
        >
          <input
            type="checkbox"
            checked={answers.consent}
            onChange={(event) => setAnswers((previous) => ({ ...previous, consent: event.target.checked }))}
            className="mt-1 h-5 w-5 shrink-0 accent-[var(--brand-text)]"
          />
          <span className="text-ink">{t("consent")}</span>
        </label>
        {invalid("consent") && <p className="text-sm text-brand-deep">{t("consentRequired")}</p>}
      </div>
    </div>
  );
}

function Field({
  id,
  label,
  value,
  onChange,
  autoComplete,
  type = "text",
  inputMode,
  invalid,
}: {
  id: string;
  label: string;
  value: string;
  onChange: (event: React.ChangeEvent<HTMLInputElement>) => void;
  autoComplete: string;
  type?: string;
  inputMode?: "tel" | "email" | "text";
  invalid: boolean;
}) {
  return (
    <div>
      <label htmlFor={id} className="block text-sm font-medium text-ink">
        {label}
      </label>
      <input
        id={id}
        type={type}
        inputMode={inputMode}
        autoComplete={autoComplete}
        value={value}
        onChange={onChange}
        aria-invalid={invalid || undefined}
        className={`mt-2 w-full rounded-[var(--radius-md)] border bg-paper px-4 py-3 text-base text-ink transition-colors duration-[var(--dur-fast)] ${
          invalid ? "border-brand-deep" : "border-ink-15"
        }`}
      />
    </div>
  );
}
