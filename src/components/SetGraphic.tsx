import type { ListeningPart34Set } from "../types";

/** Part 3・4の図表問題で、設問と一緒に表示する表。図表がないセットでは何も出さない。 */
export function SetGraphic({ graphic }: { graphic: ListeningPart34Set["graphic"] }) {
  if (!graphic) return null;
  // 棒グラフは、2列目の数値に比例した棒を表の中に描く（数値も残すので、読み上げでも内容が分かる）
  const max = graphic.chart === "bar" ? Math.max(...graphic.rows.map((r) => Number(r[1]))) : 0;
  return (
    <div className="mt-5 overflow-x-auto rounded-sm border border-(--color-line) bg-(--color-paper-raised) p-4">
      <table className="w-full border-collapse text-sm text-(--color-ink)">
        <caption className="mb-2 text-center font-medium">{graphic.title}</caption>
        <thead>
          <tr>
            {graphic.headers.map((h) => (
              <th key={h} scope="col" className="border border-(--color-line) px-2 py-1 text-left font-medium">{h}</th>
            ))}
          </tr>
        </thead>
        <tbody>
          {graphic.rows.map((row) => (
            <tr key={row[0]}>
              {row.map((cell, i) => (
                <td key={i} className="border border-(--color-line) px-2 py-1">
                  {max > 0 && i === 1 ? (
                    <div className="flex items-center gap-2">
                      <span aria-hidden="true" className="h-3 rounded-sm bg-(--color-gold)" style={{ width: `${(Number(cell) / max) * 75}%` }} />
                      <span>{cell}</span>
                    </div>
                  ) : (
                    cell
                  )}
                </td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
