import { it, expect } from "vitest";
import { speakSequence, ttsOptions } from "../../src/lib/tts";

it("本文の前に合図を読む", async () => {
  const spoken: string[] = [];
  Object.assign(globalThis, {
    window: globalThis,
    SpeechSynthesisUtterance: class { text: string; constructor(t: string) { this.text = t; } },
    speechSynthesis: {
      getVoices: () => [{ lang: "en-US", name: "v" }],
      addEventListener() {},
      removeEventListener() {},
      speak(u: { text: string; onend?: () => void }) { spoken.push(u.text); u.onend?.(); },
      cancel() {},
    },
  });
  ttsOptions.cue = true;
  await speakSequence(["one"], 1);
  expect(spoken).toEqual(["Listen.", "one"]);
});
