import assert from "node:assert/strict";
import { test } from "node:test";
import {
  BUILDING_TYPES,
  ROOM_SIZES,
  STAGES,
  TIMELINES,
  formatReasonNl,
  scoreLead,
  validateSubmission,
  type QuizAnswers,
} from "./quiz.ts";

/**
 * Tests for the quiz scoring.
 *
 * Lesson L1 governs the shape of these: a fixture where every member scores the
 * same passes while the bug ships. So the signal tests vary ONE answer at a time
 * across a base lead and assert the delta, and the threshold tests are built to
 * land exactly on the boundary rather than near it.
 */

/** A lead that scores in the middle, so a change in any direction is visible. */
const BASE: QuizAnswers = {
  buildingType: "kantoor",
  roomNeed: ["echo"],
  roomSize: "200-1000",
  stage: "budget",
  timeline: "3-6-maanden",
  budgetKnown: "nee",
  name: "Test Persoon",
  company: "Testbedrijf BV",
  email: "test@voorbeeld.nl",
  phone: "0612345678",
  note: "",
  consent: true,
};

const lead = (over: Partial<QuizAnswers>): QuizAnswers => ({ ...BASE, ...over });

/* -------------------------------------------------------------------------- */
/* The two cases from the meeting                                             */
/* -------------------------------------------------------------------------- */

test("Michael's usual customer scores hot on every point", () => {
  const result = scoreLead(
    lead({
      buildingType: "kantoor",
      roomSize: "1000-plus",
      stage: "klaar",
      timeline: "binnen-3-maanden",
      budgetKnown: "ja",
      company: "Van der Berg Vastgoed",
    }),
  );
  assert.equal(result.score, "hot");
  assert.equal(result.points, 13);
  assert.equal(result.points, result.maxPoints, "the best possible lead must reach maxPoints");
});

test("the lead that wasted the last campaign scores cold", () => {
  // Meeting line 481: low-intent, info-gathering, price-sensitive, no company.
  const result = scoreLead(
    lead({
      buildingType: "woning",
      roomSize: "tot-200",
      stage: "idee",
      timeline: "later",
      budgetKnown: "nee",
      company: "",
    }),
  );
  assert.equal(result.score, "cold");
  assert.equal(result.points, 0);
});

/* -------------------------------------------------------------------------- */
/* Each signal moves the score on its own                                     */
/* -------------------------------------------------------------------------- */

test("stage is worth 0/2/3/4 and nothing else moves", () => {
  const points = STAGES.map((stage) => scoreLead(lead({ stage })).points);
  assert.deepEqual(points, [5, 7, 8, 9], "idee, budget, aanbesteding, klaar");
  // The four values must be distinct, or this test would pass on a constant.
  assert.equal(new Set(points).size, 4);
});

test("timeline is worth 3/2/1/0/0", () => {
  const points = TIMELINES.map((timeline) => scoreLead(lead({ timeline })).points);
  assert.deepEqual(points, [8, 7, 6, 5, 5]);
  assert.ok(new Set(points).size > 1, "timeline must actually change the score");
});

test("a known budget is worth exactly 2", () => {
  const no = scoreLead(lead({ budgetKnown: "nee" })).points;
  const yes = scoreLead(lead({ budgetKnown: "ja" })).points;
  assert.equal(yes - no, 2);
});

test("room size is worth 0/1/2 and unknown scores as the smallest", () => {
  const bySize = Object.fromEntries(
    ROOM_SIZES.map((roomSize) => [roomSize, scoreLead(lead({ roomSize })).points]),
  );
  assert.equal(bySize["1000-plus"] - bySize["tot-200"], 2);
  assert.equal(bySize["200-1000"] - bySize["tot-200"], 1);
  assert.equal(bySize["onbekend"], bySize["tot-200"]);
});

test("the six B2B branches score the fit point and a house does not", () => {
  const scored = Object.fromEntries(
    BUILDING_TYPES.map((buildingType) => [buildingType, scoreLead(lead({ buildingType })).points]),
  );
  for (const b2b of ["zwembad", "kantoor", "school", "hotel-horeca", "museum-cultuur", "zorg"]) {
    assert.equal(scored[b2b], 7, `${b2b} should carry the fit point`);
  }
  assert.equal(scored["woning"], 6, "a private house is a real answer worth zero fit");
  assert.equal(scored["anders"], 6);
});

test("a company name is worth exactly 1, and whitespace is not a company name", () => {
  assert.equal(scoreLead(lead({ company: "ACME BV" })).points - scoreLead(lead({ company: "" })).points, 1);
  assert.equal(scoreLead(lead({ company: "   " })).points, scoreLead(lead({ company: "" })).points);
});

/* -------------------------------------------------------------------------- */
/* Thresholds, landed on exactly                                              */
/* -------------------------------------------------------------------------- */

test("the hot threshold is 9, tested from both sides of the line", () => {
  // 8 points: klaar(4) + 3-6-maanden(2) + kantoor(1) + bedrijf(1), no budget, tot-200.
  const eight = scoreLead(lead({ stage: "klaar", timeline: "3-6-maanden", roomSize: "tot-200", budgetKnown: "nee" }));
  assert.equal(eight.points, 8);
  assert.equal(eight.score, "warm");

  // 9 points: the same lead one step sooner.
  const nine = scoreLead(lead({ stage: "klaar", timeline: "binnen-3-maanden", roomSize: "tot-200", budgetKnown: "nee" }));
  assert.equal(nine.points, 9);
  assert.equal(nine.score, "hot");
});

test("the warm threshold is 5, tested from both sides of the line", () => {
  const two = scoreLead(lead({ stage: "idee", timeline: "later", roomSize: "tot-200", budgetKnown: "nee" }));
  assert.equal(two.points, 2);
  assert.equal(two.score, "cold");

  const five = scoreLead(lead({ stage: "budget", timeline: "6-12-maanden", roomSize: "tot-200", budgetKnown: "nee" }));
  assert.equal(five.points, 5);
  assert.equal(five.score, "warm");

  const justUnder = scoreLead(lead({ stage: "budget", timeline: "later", roomSize: "tot-200", budgetKnown: "nee" }));
  assert.equal(justUnder.points, 4);
  assert.equal(justUnder.score, "cold");
});

/* -------------------------------------------------------------------------- */
/* The reason is derived, and it is checkable                                 */
/* -------------------------------------------------------------------------- */

test("the reason's stated score equals the sum of the signals it lists", () => {
  // L17 turned on this file: a summary may not assert a number it did not compute.
  for (const stage of STAGES) {
    for (const timeline of TIMELINES) {
      const result = scoreLead(lead({ stage, timeline }));
      const summed = result.signals.reduce((t, s) => t + s.points, 0);
      assert.equal(result.points, summed);
      assert.match(result.reason, new RegExp(`Score ${result.points} van ${result.maxPoints}`));
    }
  }
});

test("maxPoints equals the sum of what every signal could contribute", () => {
  const result = scoreLead(BASE);
  assert.equal(
    result.maxPoints,
    result.signals.reduce((t, s) => t + s.max, 0),
  );
});

test("the reason names what held the score back, not only what carried it", () => {
  const cold = scoreLead(lead({ stage: "idee", timeline: "later", budgetKnown: "nee", company: "" }));
  assert.match(cold.reason, /budget nog niet bekend/);
  assert.match(cold.reason, /geen bedrijfsnaam/);
  assert.match(cold.reason, /orienteert zich/);
});

test("an unknown room size says so rather than reporting a number nobody gave", () => {
  assert.match(scoreLead(lead({ roomSize: "onbekend" })).reason, /oppervlakte onbekend/);
});

test("each score band opens with its own instruction to Michael", () => {
  assert.match(formatReasonNl("hot", 13, scoreLead(BASE).signals), /^Bel vandaag\./);
  assert.match(formatReasonNl("warm", 6, scoreLead(BASE).signals), /^Bellen, nog niet rijden\./);
  assert.match(formatReasonNl("cold", 1, scoreLead(BASE).signals), /^Lage urgentie\./);
});

test("the reason carries no em dash, which is a hard ban in this repo", () => {
  for (const stage of STAGES) {
    assert.ok(!scoreLead(lead({ stage })).reason.includes("—"));
  }
});

/* -------------------------------------------------------------------------- */
/* Validation: this is where a stranger's input becomes a row                 */
/* -------------------------------------------------------------------------- */

const WIRE = {
  buildingType: "zwembad",
  roomNeed: ["echo", "vocht"],
  roomSize: "1000-plus",
  stage: "aanbesteding",
  timeline: "binnen-3-maanden",
  budgetKnown: "ja",
  name: "Jan Jansen",
  company: "Zwembad Beheer BV",
  email: "jan@zwembadbeheer.nl",
  phone: "+31 6 12 34 56 78",
  note: "Het bad galmt erg.",
  consent: true,
};

test("a complete submission validates and keeps every answer", () => {
  const result = validateSubmission(WIRE);
  assert.equal(result.ok, true);
  if (!result.ok) return;
  assert.equal(result.answers.buildingType, "zwembad");
  assert.deepEqual(result.answers.roomNeed, ["echo", "vocht"]);
  assert.equal(result.answers.note, "Het bad galmt erg.");
});

test("every required field is required, one at a time", () => {
  for (const field of ["buildingType", "roomSize", "stage", "timeline", "budgetKnown", "name", "email", "phone"]) {
    const broken = { ...WIRE, [field]: field === "name" || field === "email" || field === "phone" ? "" : "onzin" };
    const result = validateSubmission(broken);
    assert.equal(result.ok, false, `${field} should be required`);
    if (!result.ok) assert.ok(result.errors.includes(field), `errors should name ${field}, got ${result.errors}`);
  }
});

test("no consent, no row", () => {
  const result = validateSubmission({ ...WIRE, consent: false });
  assert.equal(result.ok, false);
  if (!result.ok) assert.ok(result.errors.includes("consent"));
});

test("a value the UI never renders cannot reach the score", () => {
  // A hand-crafted POST claiming a stage that carries no weight must be rejected
  // outright rather than scored as zero, which would look like a real cold lead.
  const result = validateSubmission({ ...WIRE, stage: "definitely-buying" });
  assert.equal(result.ok, false);
});

test("unknown room needs are dropped, known ones survive", () => {
  const result = validateSubmission({ ...WIRE, roomNeed: ["echo", "gekkigheid", "licht"] });
  assert.equal(result.ok, true);
  if (result.ok) assert.deepEqual(result.answers.roomNeed, ["echo", "licht"]);
});

test("free text is capped so a row cannot be used as storage", () => {
  const result = validateSubmission({ ...WIRE, note: "a".repeat(5000), name: "b".repeat(5000) });
  assert.equal(result.ok, true);
  if (!result.ok) return;
  assert.equal(result.answers.note.length, 1000);
  assert.equal(result.answers.name.length, 200);
});

test("a phone number must carry at least 8 digits, formatting aside", () => {
  assert.equal(validateSubmission({ ...WIRE, phone: "+31 (0)6 12 34 56 78" }).ok, true);
  assert.equal(validateSubmission({ ...WIRE, phone: "06-123" }).ok, false);
});

test("garbage input does not throw", () => {
  for (const input of [null, undefined, 42, "string", [], { nested: { deep: true } }]) {
    const result = validateSubmission(input);
    assert.equal(result.ok, false);
  }
});
