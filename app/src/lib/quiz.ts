/**
 * The quiz: its questions, and the scoring that sorts a serious buyer from a
 * browser.
 *
 * WHY THIS FILE IS PURE. It imports nothing. That is deliberate and load-bearing
 * (lesson L21): `node --test` runs TypeScript directly on Node 24, but it
 * resolves neither the `@/` path alias nor an extensionless import, and it
 * refuses a JSON import without an attribute Next does not need. Keeping the
 * scoring free of every import is what lets it be tested on real answers rather
 * than trusted because it compiles (lesson L3).
 *
 * WHY THE SCORE IS ADDITIVE AND NOT A MODEL. Michael has to be able to disagree
 * with it (CLAUDE.md principle 7). A weighted sum over named signals can be read
 * back to him in one sentence: this lead scored hot BECAUSE the stage is tender,
 * the timeline is under three months and the budget is known. A model that
 * cannot say why would be the wrong tool for a business where the cost of a
 * wrong call is a two-hour drive.
 *
 * WHERE THE WEIGHTS COME FROM. The meeting, not from taste. Michael drove to all
 * 60 leads from his last campaign and roughly 80% turned out to be gathering
 * information or planning long-term (meeting line 130), converting 2 of them
 * (line 480). The root cause he names is that the leads were low-intent and
 * price-sensitive. So the two signals carrying the most weight are the ones that
 * separate those 48 wasted drives from the 2 sales: how far along the buying
 * process the room is, and how soon they intend to build. Nothing here scores a
 * lead on how big the project sounds, because that is the judgement Michael
 * makes on the phone, and it is exactly the judgement a wrong guess would poison.
 */

/* -------------------------------------------------------------------------- */
/* Questions                                                                  */
/* -------------------------------------------------------------------------- */

/**
 * The question ids, in the order they are asked.
 *
 * Order is a qualification decision, not a layout one. The room comes first
 * because it is the question the visitor came to answer and it costs them
 * nothing to answer honestly. Contact details come last, once they have spent
 * two minutes and have a reason to finish. Asking for a phone number first is
 * what turns a quiz back into a contact form.
 */
export const QUESTION_IDS = [
  "buildingType",
  "roomNeed",
  "roomSize",
  "stage",
  "timeline",
  "budgetKnown",
  "contact",
] as const;

export type QuestionId = (typeof QUESTION_IDS)[number];

/** A question whose answer is one option from a fixed list. */
export type ChoiceQuestion = {
  id: Exclude<QuestionId, "contact">;
  kind: "single" | "multiple";
  options: readonly string[];
};

/**
 * The six branches SPANdesign sells into, plus the two honest escape hatches.
 *
 * `woning` and `anders` exist because a quiz with no way to say "none of these"
 * makes people pick the nearest wrong answer, which corrupts the tag rather than
 * recording the truth. They score zero on fit; they are not filtered out, and
 * Michael still sees the lead.
 */
export const BUILDING_TYPES = [
  "zwembad",
  "kantoor",
  "school",
  "hotel-horeca",
  "museum-cultuur",
  "zorg",
  "woning",
  "anders",
] as const;

/** What the room actually needs. Multiple answers allowed: rooms have more than one problem. */
export const ROOM_NEEDS = ["echo", "vocht", "uitstraling", "oud-plafond", "licht"] as const;

export const ROOM_SIZES = ["tot-200", "200-1000", "1000-plus", "onbekend"] as const;

export const STAGES = ["idee", "budget", "aanbesteding", "klaar"] as const;

export const TIMELINES = ["binnen-3-maanden", "3-6-maanden", "6-12-maanden", "later", "onbekend"] as const;

export const BUDGET_KNOWN = ["ja", "nee"] as const;

export const QUESTIONS: readonly ChoiceQuestion[] = [
  { id: "buildingType", kind: "single", options: BUILDING_TYPES },
  { id: "roomNeed", kind: "multiple", options: ROOM_NEEDS },
  { id: "roomSize", kind: "single", options: ROOM_SIZES },
  { id: "stage", kind: "single", options: STAGES },
  { id: "timeline", kind: "single", options: TIMELINES },
  { id: "budgetKnown", kind: "single", options: BUDGET_KNOWN },
];

/* -------------------------------------------------------------------------- */
/* Answers                                                                    */
/* -------------------------------------------------------------------------- */

export type BuildingType = (typeof BUILDING_TYPES)[number];
export type RoomNeed = (typeof ROOM_NEEDS)[number];
export type RoomSize = (typeof ROOM_SIZES)[number];
export type Stage = (typeof STAGES)[number];
export type Timeline = (typeof TIMELINES)[number];

export type QuizAnswers = {
  buildingType: BuildingType;
  roomNeed: RoomNeed[];
  roomSize: RoomSize;
  stage: Stage;
  timeline: Timeline;
  budgetKnown: "ja" | "nee";
  name: string;
  company: string;
  email: string;
  phone: string;
  /** Free text. Optional, capped, and never scored. */
  note: string;
  /** Explicit, unticked by default (L13). No consent, no store. */
  consent: boolean;
};

/* -------------------------------------------------------------------------- */
/* Scoring                                                                    */
/* -------------------------------------------------------------------------- */

export type LeadScore = "hot" | "warm" | "cold";

/**
 * One scoring signal that fired, carrying the answer it read.
 *
 * `value` is kept alongside `points` on purpose: it is what makes the reason
 * auditable. "stage +3" is an assertion; "stage aanbesteding +3" can be checked
 * against the stored answers, which is the difference between a reason and a
 * claim (CLAUDE.md principle 6).
 */
export type Signal = {
  code: "stage" | "timeline" | "budgetKnown" | "roomSize" | "company" | "buildingType";
  value: string;
  points: number;
  /** Points this signal could have contributed at best. Lets the reason say what is missing. */
  max: number;
};

export type ScoreResult = {
  score: LeadScore;
  points: number;
  maxPoints: number;
  signals: Signal[];
  /** Michael's one-line explanation, in Dutch. Derived from `signals`, never written by hand. */
  reason: string;
};

const STAGE_POINTS: Record<Stage, number> = {
  idee: 0,
  budget: 2,
  aanbesteding: 3,
  klaar: 4,
};

const TIMELINE_POINTS: Record<Timeline, number> = {
  "binnen-3-maanden": 3,
  "3-6-maanden": 2,
  "6-12-maanden": 1,
  later: 0,
  onbekend: 0,
};

const ROOM_SIZE_POINTS: Record<RoomSize, number> = {
  "1000-plus": 2,
  "200-1000": 1,
  "tot-200": 0,
  onbekend: 0,
};

/** The six branches Michael sells into score the fit point. A house or "anders" does not. */
const B2B_BUILDING_TYPES: readonly BuildingType[] = [
  "zwembad",
  "kantoor",
  "school",
  "hotel-horeca",
  "museum-cultuur",
  "zorg",
];

const MAX_POINTS = 4 + 3 + 2 + 2 + 1 + 1;

/**
 * Thresholds.
 *
 * Set so that the lead Michael describes as his usual customer clears `hot`, and
 * the lead that wasted his last campaign lands in `cold`. Worked through on the
 * two cases from the meeting:
 *
 *   Ready to build, within three months, budget known, 1200 m2 office, company
 *   named  ->  4 + 3 + 2 + 2 + 1 + 1 = 13  ->  hot
 *   Idea stage, timeline later, no budget, small room, no company
 *              ->  0 + 0 + 0 + 0 + 0 + 1 =  1  ->  cold
 *
 * A lead sitting between them is `warm`, which is the honest answer: it means
 * the quiz does not know, and Michael should call rather than drive.
 */
const HOT_AT = 9;
const WARM_AT = 5;

export function scoreLead(answers: QuizAnswers): ScoreResult {
  const signals: Signal[] = [
    {
      code: "stage",
      value: answers.stage,
      points: STAGE_POINTS[answers.stage] ?? 0,
      max: 4,
    },
    {
      code: "timeline",
      value: answers.timeline,
      points: TIMELINE_POINTS[answers.timeline] ?? 0,
      max: 3,
    },
    {
      code: "budgetKnown",
      value: answers.budgetKnown,
      points: answers.budgetKnown === "ja" ? 2 : 0,
      max: 2,
    },
    {
      code: "roomSize",
      value: answers.roomSize,
      points: ROOM_SIZE_POINTS[answers.roomSize] ?? 0,
      max: 2,
    },
    {
      code: "buildingType",
      value: answers.buildingType,
      points: B2B_BUILDING_TYPES.includes(answers.buildingType) ? 1 : 0,
      max: 1,
    },
    {
      code: "company",
      value: answers.company.trim() ? "ingevuld" : "leeg",
      points: answers.company.trim() ? 1 : 0,
      max: 1,
    },
  ];

  const points = signals.reduce((total, signal) => total + signal.points, 0);
  const score: LeadScore = points >= HOT_AT ? "hot" : points >= WARM_AT ? "warm" : "cold";

  return {
    score,
    points,
    maxPoints: MAX_POINTS,
    signals,
    reason: formatReasonNl(score, points, signals),
  };
}

/* -------------------------------------------------------------------------- */
/* The reason, in Michael's language                                          */
/* -------------------------------------------------------------------------- */

/**
 * Dutch labels for what each answer means in a sentence.
 *
 * These live here rather than in `messages/nl.json` because they are not site
 * copy: they are never rendered to a visitor. They are written for Michael, in
 * the alert and on the admin page, and English has no use for them because he
 * reads Dutch. Putting them in the message catalogue would publish them to the
 * public site's bundle for no reason.
 */
const VALUE_LABELS_NL: Record<string, string> = {
  // stage
  idee: "orienteert zich",
  budget: "budget wordt gemaakt",
  aanbesteding: "zit in een aanbesteding",
  klaar: "klaar om te bouwen",
  // timeline
  "binnen-3-maanden": "binnen 3 maanden",
  "3-6-maanden": "over 3 tot 6 maanden",
  "6-12-maanden": "over 6 tot 12 maanden",
  later: "later dan een jaar",
  onbekend: "tijdlijn onbekend",
  // room size
  "1000-plus": "meer dan 1000 m2",
  "200-1000": "200 tot 1000 m2",
  "tot-200": "tot 200 m2",
  // building type
  zwembad: "zwembad",
  kantoor: "kantoor",
  school: "school",
  "hotel-horeca": "hotel of horeca",
  "museum-cultuur": "museum of cultuur",
  zorg: "zorg",
  woning: "particuliere woning",
  anders: "ander gebouw",
};

function label(value: string): string {
  return VALUE_LABELS_NL[value] ?? value;
}

/**
 * Builds the sentence Michael reads.
 *
 * It names what carried the score AND what held it back, because a reason that
 * only lists the positives cannot be disagreed with. A cold lead that says
 * "orienteert zich, tijdlijn onbekend, budget nog niet bekend" tells him in one
 * glance whether the quiz read the room correctly or missed something.
 */
export function formatReasonNl(score: LeadScore, points: number, signals: Signal[]): string {
  const bySignal = (code: Signal["code"]) => signals.find((s) => s.code === code);

  const stage = bySignal("stage");
  const timeline = bySignal("timeline");
  const budget = bySignal("budgetKnown");
  const size = bySignal("roomSize");
  const building = bySignal("buildingType");
  const company = bySignal("company");

  const parts: string[] = [];

  if (building) parts.push(label(building.value));
  if (size && size.value !== "onbekend") parts.push(label(size.value));
  else parts.push("oppervlakte onbekend");
  if (stage) parts.push(label(stage.value));
  if (timeline) parts.push(label(timeline.value));
  parts.push(budget?.points ? "budget bekend" : "budget nog niet bekend");
  if (company && !company.points) parts.push("geen bedrijfsnaam");

  const headline =
    score === "hot"
      ? "Bel vandaag"
      : score === "warm"
        ? "Bellen, nog niet rijden"
        : "Lage urgentie";

  return `${headline}. ${parts.join(", ")}. Score ${points} van ${MAX_POINTS}.`;
}

/* -------------------------------------------------------------------------- */
/* Validation                                                                 */
/* -------------------------------------------------------------------------- */

export type ValidationResult =
  | { ok: true; answers: QuizAnswers }
  | { ok: false; errors: string[] };

const MAX_TEXT = 200;
const MAX_NOTE = 1000;

function isOneOf<T extends string>(options: readonly T[], value: unknown): value is T {
  return typeof value === "string" && (options as readonly string[]).includes(value);
}

function cleanText(value: unknown, max: number): string {
  if (typeof value !== "string") return "";
  return value.trim().slice(0, max);
}

/**
 * Validates one submission from the wire.
 *
 * Written as a total function over `unknown` rather than a cast, because this is
 * the one place on the site where a stranger's input becomes a stored row. Every
 * field is checked against the same option lists the UI renders from, so a
 * hand-crafted POST cannot introduce a value the scoring has no weight for and
 * silently score zero.
 */
export function validateSubmission(input: unknown): ValidationResult {
  const errors: string[] = [];
  const body = (typeof input === "object" && input !== null ? input : {}) as Record<string, unknown>;

  if (!isOneOf(BUILDING_TYPES, body.buildingType)) errors.push("buildingType");
  if (!isOneOf(ROOM_SIZES, body.roomSize)) errors.push("roomSize");
  if (!isOneOf(STAGES, body.stage)) errors.push("stage");
  if (!isOneOf(TIMELINES, body.timeline)) errors.push("timeline");
  if (!isOneOf(BUDGET_KNOWN, body.budgetKnown)) errors.push("budgetKnown");

  const rawNeeds = Array.isArray(body.roomNeed) ? body.roomNeed : [];
  const roomNeed = rawNeeds.filter((n): n is RoomNeed => isOneOf(ROOM_NEEDS, n));

  const name = cleanText(body.name, MAX_TEXT);
  const email = cleanText(body.email, MAX_TEXT);
  const phone = cleanText(body.phone, MAX_TEXT);

  if (!name) errors.push("name");
  // Deliberately loose. A regex that rejects a valid address loses a lead, which
  // costs more than a bounced email. This checks shape, not deliverability.
  if (!email.includes("@") || !email.includes(".") || email.length < 6) errors.push("email");
  if (phone.replace(/\D/g, "").length < 8) errors.push("phone");
  if (body.consent !== true) errors.push("consent");

  if (errors.length) return { ok: false, errors };

  return {
    ok: true,
    answers: {
      buildingType: body.buildingType as BuildingType,
      roomNeed,
      roomSize: body.roomSize as RoomSize,
      stage: body.stage as Stage,
      timeline: body.timeline as Timeline,
      budgetKnown: body.budgetKnown as "ja" | "nee",
      name,
      company: cleanText(body.company, MAX_TEXT),
      email,
      phone,
      note: cleanText(body.note, MAX_NOTE),
      consent: true,
    },
  };
}
