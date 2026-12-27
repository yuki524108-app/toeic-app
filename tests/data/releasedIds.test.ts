import { describe, expect, it } from "vitest";
import released from "./released-ids.json";
import words from "../../src/data/words.json";
import grammar from "../../src/data/grammar.json";
import part1 from "../../src/data/listeningPart1.json";
import part2 from "../../src/data/listeningPart2.json";
import part34 from "../../src/data/listeningPart34.json";
import part6 from "../../src/data/part6.json";
import readings from "../../src/data/readings.json";

const ids = (list: unknown) => (list as { id: string }[]).map((x) => x.id);
const nested = (list: unknown, key: string) => (list as Record<string, unknown>[]).flatMap((x) => ids(x[key]));
const current: Record<keyof typeof released, string[]> = {
  words: ids(words), grammar: ids(grammar), listeningPart1: ids(part1), listeningPart2: ids(part2),
  listeningPart34: nested(part34, "questions"), part6: nested(part6, "blanks"), readings: nested(readings, "questions"),
};

describe("公開した問題のid（利用者の進捗がひもづく）", () => {
  for (const [name, list] of Object.entries(current) as [keyof typeof released, string[]][]) {
    it(`${name}：消えたidがなく、重複もなく、台帳に追記ずみ`, () => {
      const now = new Set(list);
      expect(released[name].filter((id) => !now.has(id))).toEqual([]);
      expect(now.size).toBe(list.length);
      // ここが失敗したら python3 tools/update_id_ledger.py を実行する
      const known = new Set(released[name]);
      expect(list.filter((id) => !known.has(id))).toEqual([]);
    });
  }
});
