import photos from "../data/part1Photos.json";

const PHOTO_IDS: ReadonlySet<string> = new Set(photos as string[]);

/** この設問に写真ファイル（public/part1/<id>.webp）があるか */
export function hasPart1Photo(id: string | undefined): boolean {
  return id !== undefined && PHOTO_IDS.has(id);
}

/**
 * Part 1 の絵。写真（WebP）が用意されている設問はそれを、無い設問は従来のSVGを表示する。
 * 写真の有無は src/data/part1Photos.json（tools/photos/build_manifest.py が作る）で決めるので、
 * 無い写真を取りにいく通信は起きない。途中まで差し替えた状態でも壊れない。
 */
export function Part1Image({ id, svg, className = "" }: { id?: string; svg: string; className?: string }) {
  if (hasPart1Photo(id)) {
    return (
      <img
        src={`${import.meta.env.BASE_URL}part1/${id}.webp`}
        alt="写真描写問題の写真"
        width={800}
        height={600}
        decoding="async"
        className={`block h-auto w-full ${className}`}
      />
    );
  }
  return <div className={`[&>svg]:block [&>svg]:h-auto [&>svg]:w-full ${className}`} dangerouslySetInnerHTML={{ __html: svg }} />;
}
