// @vitest-environment jsdom
import { beforeAll, describe, expect, it } from "vitest";
import { speakScript, speakSequence, voiceForSpeaker } from "../../src/lib/tts";

const v = (lang: string, name: string, localService = true) => ({ lang, name, localService });
const VOICES = [
  v("en-US", "Albert"), v("en-US", "Samantha"), v("en-US", "Alex"),
  v("en_GB", "Daniel"), v("en-AU", "Karen"), v("en-CA", "Online Voice", false), v("en-IN", "Rishi"),
];
const spoken: string[] = [];

beforeAll(() => {
  Object.assign(window, {
    SpeechSynthesisUtterance: class { lang = ""; rate = 1; voice?: { name: string }; onend?: () => void; },
    speechSynthesis: {
      getVoices: () => VOICES, addEventListener() {}, removeEventListener() {}, cancel() {},
      speak(u: { voice?: { name: string }; onend?: () => void }) { spoken.push(u.voice?.name ?? ""); u.onend?.(); },
    },
  });
});

describe("発音の切り替え", () => {
  it("設問によって米・英・豪の声が使われ、同じ設問は並びが変わっても同じ声", async () => {
    const used = new Set<string>();
    for (let i = 0; i < 12; i++) {
      spoken.length = 0;
      await speakSequence([`q${i}`, "a"], 1, { pauseMs: 0 });
      await speakSequence(["a", `q${i}`], 1, { pauseMs: 0 });
      expect(new Set(spoken).size).toBe(1);
      used.add(spoken[0]);
    }
    expect([...used].sort()).toEqual(["Daniel", "Karen", "Samantha"]);
  });

  it("Man / Woman には性別の合う声を当て、通し再生と1文ずつの再生で同じ声になる", async () => {
    const lines = [{ speaker: "Man", line: "Hello." }, { speaker: "Woman", line: "Hi." }];
    spoken.length = 0;
    await speakScript(lines, 1, { pauseMs: 0 });
    expect(["Alex", "Daniel"]).toContain(spoken[0]);
    expect(["Samantha", "Karen"]).toContain(spoken[1]);
    const seed = lines.map((l) => l.line).join("|");
    for (const [i, l] of lines.entries()) {
      expect((await voiceForSpeaker(["Man", "Woman"], l.speaker, seed))?.name).toBe(spoken[i]);
    }
  });
});
