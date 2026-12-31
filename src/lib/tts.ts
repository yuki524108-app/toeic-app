/**
 * ブラウザ標準の Web Speech API (speechSynthesis) を使った英語音声読み上げ。
 * バックエンドや外部APIキーを一切必要とせず、要件定義書の
 * 「バックエンド・認証・課金を持たない構成」という方針に合致する。
 *
 * 音質・利用可能な声は端末・ブラウザのOSに依存する。
 */

export function isTTSSupported(): boolean {
  return typeof window !== "undefined" && "speechSynthesis" in window;
}

let cachedVoices: SpeechSynthesisVoice[] = [];
let voicesLoadPromise: Promise<SpeechSynthesisVoice[]> | null = null;

/**
 * ブラウザによっては音声リストの読み込みが非同期になるため、
 * voiceschanged イベントを待ってから取得する。
 */
function loadVoices(): Promise<SpeechSynthesisVoice[]> {
  if (!isTTSSupported()) return Promise.resolve([]);
  if (cachedVoices.length > 0) return Promise.resolve(cachedVoices);
  if (voicesLoadPromise) return voicesLoadPromise;

  voicesLoadPromise = new Promise((resolve) => {
    const existing = window.speechSynthesis.getVoices();
    if (existing.length > 0) {
      cachedVoices = existing;
      resolve(existing);
      return;
    }
    const handle = () => {
      const voices = window.speechSynthesis.getVoices();
      if (voices.length > 0) {
        cachedVoices = voices;
        window.speechSynthesis.removeEventListener("voiceschanged", handle);
        resolve(voices);
      }
    };
    window.speechSynthesis.addEventListener("voiceschanged", handle);
    // 一部ブラウザではイベントが発火しないことがあるためタイムアウトも設定
    setTimeout(() => {
      const voices = window.speechSynthesis.getVoices();
      cachedVoices = voices;
      window.speechSynthesis.removeEventListener("voiceschanged", handle);
      resolve(voices);
    }, 1000);
  });

  return voicesLoadPromise;
}

async function pickEnglishVoice(): Promise<SpeechSynthesisVoice | undefined> {
  const voices = await loadVoices();
  return (
    voices.find((v) => v.lang === "en-US") ??
    voices.find((v) => v.lang?.startsWith("en-US")) ??
    voices.find((v) => v.lang?.startsWith("en")) ??
    voices[0]
  );
}

/**
 * 利用可能な英語音声の一覧を返す（Part 3・4で話者ごとに声を変えるために使用）。
 * 英語音声が1つも見つからない場合は、端末にある全音声を返す。
 */
export async function getEnglishVoices(): Promise<SpeechSynthesisVoice[]> {
  const voices = await loadVoices();
  const en = voices.filter((v) => v.lang?.toLowerCase().startsWith("en"));
  return en.length > 0 ? en : voices;
}

/** 本番のリスニングで使われる4つの発音（米・英・豪・加） */
const ACCENTS = ["en-us", "en-gb", "en-au", "en-ca"];
/** 効果音のような声（主にApple端末）は学習に使わない */
const NOVELTY = /^(albert|bad news|bahh|bells|boing|bubbles|cellos|good news|jester|organ|superstar|trinoids|whisper|wobble|zarvox|fred|junior|kathy|ralph|eddy|flo|grandma|grandpa|reed|rocko|sandy|shelley)\b/i;
const FEMALE = /female|samantha|karen|moira|tessa|zira|susan|hazel|catherine|serena|kate|ava|allison|victoria|linda|heather|clara|libby|sonia|natasha|jenny|aria/i;
const MALE = /\bmale|daniel|alex\b|aaron|arthur|gordon|oliver|david|mark|george|james|richard|liam|ryan|william|guy\b|tom\b|lee\b/i;

const accentOf = (v: SpeechSynthesisVoice) => v.lang?.toLowerCase().replace("_", "-").slice(0, 5) ?? "";

/** 文字列から決まる番号。同じ設問はいつも同じ発音になる */
function hash(text: string): number {
  let h = 0;
  for (let i = 0; i < text.length; i++) h = (h * 31 + text.charCodeAt(i)) >>> 0;
  return h;
}

/**
 * 端末にある声を発音ごとにまとめる（米英豪加の順）。
 * 端末内の声があればそれだけを使う（通信が必要な声はオフラインで鳴らないため）。
 */
async function accentGroups(): Promise<SpeechSynthesisVoice[][]> {
  const usable = (await loadVoices()).filter((v) => ACCENTS.includes(accentOf(v)) && !NOVELTY.test(v.name ?? ""));
  const local = usable.filter((v) => v.localService !== false);
  const list = local.length > 0 ? local : usable;
  return ACCENTS.map((a) => list.filter((v) => accentOf(v) === a)).filter((g) => g.length > 0);
}

/** 1人で読む設問（Part 1・2）の声。該当する声がなければ既定の声（undefined） */
async function voiceForText(seed: string): Promise<SpeechSynthesisVoice | undefined> {
  const groups = await accentGroups();
  return groups.length > 0 ? groups[hash(seed) % groups.length][0] : undefined;
}

/** 話者ごとの声。発音を順にずらし、Man / Woman は名前で性別が分かる声を優先し、同じ声の重複を避ける */
async function castVoices(speakers: string[], seed: string): Promise<Map<string, SpeechSynthesisVoice>> {
  let groups = await accentGroups();
  if (groups.length === 0) groups = (await getEnglishVoices()).map((v) => [v]);
  const cast = new Map<string, SpeechSynthesisVoice>();
  if (groups.length === 0) return cast;
  const start = hash(seed) % groups.length;
  [...new Set(speakers)].forEach((speaker, i) => {
    const rotated = groups.map((_, k) => groups[(start + i + k) % groups.length]).flat();
    const want = /woman/i.test(speaker) ? FEMALE : /\bman\b/i.test(speaker) ? MALE : null;
    const free = rotated.filter((v) => ![...cast.values()].includes(v));
    const voice =
      (want && (free.find((v) => want.test(v.name ?? "")) ?? rotated.find((v) => want.test(v.name ?? "")))) ||
      free[0] ||
      rotated[0];
    cast.set(speaker, voice);
  });
  return cast;
}

/** 1つの英文を読み上げる。voiceを指定しない場合は既定の英語音声が使われる。再生完了/エラー/中断でresolveする。 */
export function speak(
  text: string,
  rate = 1,
  voice?: SpeechSynthesisVoice
): Promise<void> {
  if (!isTTSSupported()) return Promise.resolve();

  return new Promise((resolve) => {
    const voicePromise = voice ? Promise.resolve(voice) : pickEnglishVoice();
    voicePromise.then((v) => {
      const utterance = new SpeechSynthesisUtterance(text);
      utterance.lang = v?.lang ?? "en-US";
      if (v) utterance.voice = v;
      utterance.rate = rate;
      utterance.onend = () => resolve();
      utterance.onerror = () => resolve();
      window.speechSynthesis.speak(utterance);
    });
  });
}

/** 合図の有無（テストでは切る） */
export const ttsOptions = { cue: true };

/** 端末やBluetoothは鳴り始めが欠けるので、本文の前に短い合図を読む */
async function warmUp(rate: number, voice?: SpeechSynthesisVoice, stoppedRef?: { current: boolean }) {
  if (!ttsOptions.cue || stoppedRef?.current) return;
  await speak("Listen.", rate, voice);
  await new Promise((r) => setTimeout(r, 100));
}

/**
 * 複数の英文を順番に読み上げる（設問→選択肢A→B→Cなど）。
 * 各文の間に短い無音区間を挟む。stoppedRef.current が true になったら
 * 途中でも再生を打ち切る。
 */
export async function speakSequence(
  texts: string[],
  rate = 1,
  options?: {
    pauseMs?: number;
    onSegmentStart?: (index: number) => void;
    stoppedRef?: { current: boolean };
  }
): Promise<void> {
  if (!isTTSSupported()) return;
  const pauseMs = options?.pauseMs ?? 700;
  // 選択肢の並びが変わっても同じ声になるよう、並べ替えてから番号を決める
  const voice = await voiceForText([...texts].sort().join("|"));
  await warmUp(rate, voice, options?.stoppedRef);

  for (let i = 0; i < texts.length; i++) {
    if (options?.stoppedRef?.current) return;
    options?.onSegmentStart?.(i);
    await speak(texts[i], rate, voice);
    if (options?.stoppedRef?.current) return;
    if (i < texts.length - 1) {
      await new Promise((r) => setTimeout(r, pauseMs));
    }
  }
}

/**
 * Part 3・4向け：複数話者のスクリプト（会話・トーク）を順番に読み上げる。
 * 話者名（speaker）ごとに異なる音声を割り当てることで、会話の聞き分けを助ける
 * （Part 4のようにNarrator1人のみの場合は単一の声になる）。
 * stoppedRef.current が true になったら途中でも再生を打ち切る。
 */
export async function speakScript(
  lines: { speaker: string; line: string }[],
  rate = 1,
  options?: {
    pauseMs?: number;
    onLineStart?: (index: number) => void;
    stoppedRef?: { current: boolean };
  }
): Promise<void> {
  if (!isTTSSupported()) return;
  const pauseMs = options?.pauseMs ?? 500;

  const speakerVoice = await castVoices(
    lines.map((l) => l.speaker),
    lines.map((l) => l.line).join("|")
  );
  await warmUp(rate, speakerVoice.get(lines[0]?.speaker), options?.stoppedRef);

  for (let i = 0; i < lines.length; i++) {
    if (options?.stoppedRef?.current) return;
    options?.onLineStart?.(i);
    await speak(lines[i].line, rate, speakerVoice.get(lines[i].speaker));
    if (options?.stoppedRef?.current) return;
    if (i < lines.length - 1) {
      await new Promise((r) => setTimeout(r, pauseMs));
    }
  }
}

/**
 * 話者に割り当てる声。seed にスクリプトの全行を "|" でつないだ文字列を渡すと、
 * speakScript の通し再生と同じ声になる（シャドーイング練習）。
 */
export async function voiceForSpeaker(
  speakers: string[],
  speaker: string,
  seed = ""
): Promise<SpeechSynthesisVoice | undefined> {
  const cast = await castVoices(speakers, seed);
  return cast.get(speaker) ?? cast.values().next().value;
}

export function stopSpeaking(): void {
  if (isTTSSupported()) {
    window.speechSynthesis.cancel();
  }
}
