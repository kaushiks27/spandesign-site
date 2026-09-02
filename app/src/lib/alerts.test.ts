import { strict as assert } from "node:assert";
import { afterEach, test } from "node:test";
import { phoneRecipients } from "./alerts.ts";

/**
 * The recipient list decides whether Michael is told a lead exists at all, and
 * it is edited as a secret, by hand, under time pressure. A stray space or a
 * trailing comma silently costing him an alert is exactly the failure this
 * covers.
 */

const original = { ...process.env };

afterEach(() => {
  process.env.ALERT_PHONE_TO = original.ALERT_PHONE_TO;
  process.env.MICHAEL_ALERT_NUMBER = original.MICHAEL_ALERT_NUMBER;
});

test("two numbers, however they were typed", () => {
  process.env.MICHAEL_ALERT_NUMBER = undefined;
  delete process.env.MICHAEL_ALERT_NUMBER;
  for (const raw of [
    "+917338933122,+31641072376",
    "+917338933122, +31641072376",
    " +917338933122 , +31641072376 ",
    "+917338933122,+31641072376,",
  ]) {
    process.env.ALERT_PHONE_TO = raw;
    assert.deepEqual(phoneRecipients(), ["+917338933122", "+31641072376"], `failed on ${raw!}`);
  }
});

test("an empty or unset list means nobody, not an empty string recipient", () => {
  delete process.env.MICHAEL_ALERT_NUMBER;
  for (const raw of ["", "   ", ",", " , "]) {
    process.env.ALERT_PHONE_TO = raw;
    assert.deepEqual(phoneRecipients(), []);
  }
  delete process.env.ALERT_PHONE_TO;
  assert.deepEqual(phoneRecipients(), []);
});

test("the deprecated MICHAEL_ALERT_NUMBER still works, and the new name wins", () => {
  // A deployment that has not had its secrets renamed must not go silent.
  delete process.env.ALERT_PHONE_TO;
  process.env.MICHAEL_ALERT_NUMBER = "+31641072376";
  assert.deepEqual(phoneRecipients(), ["+31641072376"]);

  process.env.ALERT_PHONE_TO = "+917338933122,+31641072376";
  assert.deepEqual(phoneRecipients(), ["+917338933122", "+31641072376"]);
});
