import { TimeLimit } from "../TimeLimit";
import { TIME_LIMITS } from "../TimeLimit";
import { useState } from "react";
import type { Part6Passage, ReadingPassage } from "../../types";
import { BookmarkToggle, NextButton } from "./shared";
import { choiceStyle } from "./constants";
import type { QuickCardProps } from "./constants";
import { Announce } from "../Announce";
import { answerLabel, verdictMessage } from "../../lib/announce";
import { MissReasonPicker } from "../MissReasonPicker";
import { SetQuestions } from "./SetQuestions";

/**
 * Part 6（長文穴埋め）：1文書の空欄(1)〜(4)を丸ごと出題する。空欄は好きな順に解答できる。
 * 途中で中断した文書を再開するときは、解答済みの空欄を解答済みの状態で表示し、残りの空欄から続ける。
 */
export function Part6Card({
  passage,
  restored,
  bookmarks,
  onToggleBookmark,
  isLast,
  onAnswer,
  onNext,
}: QuickCardProps & { passage: Part6Passage; restored: Record<string, number> }) {
  const [answers, setAnswers] = useState<Record<string, number>>(restored);
  const allAnswered = passage.blanks.every((b) => answers[b.id] !== undefined);

  function handleSelect(blankIndex: number, choiceIndex: number) {
    const blank = passage.blanks[blankIndex];
    if (answers[blank.id] !== undefined) return;
    setAnswers((prev) => ({ ...prev, [blank.id]: choiceIndex }));
    onAnswer({
      id: blank.id,
      level: blank.level,
      correct: choiceIndex === blank.answer,
      title: `${passage.title} 空欄(${blankIndex + 1})`,
      answer: blank.choices[blank.answer],
      selected: choiceIndex,
    });
  }

  // 空欄を (1) (2) (3) (4) として強調表示するための分割
  const parts = passage.passage.split(/(\(\d\))/);

  return (
    <>
      <TimeLimit key={passage.blanks[0].id} seconds={TIME_LIMITS.part6 * passage.blanks.length} active={!allAnswered} onExpire={() => passage.blanks.forEach((b, i) => answers[b.id] === undefined && handleSelect(i, -1))} />
      <div className="mt-6 rounded-sm border border-(--color-line) bg-(--color-paper-raised) p-5">
        <p className="text-xs font-medium text-(--color-muted)">Part 6 ・ {passage.title}</p>
        <div className="mt-3 whitespace-pre-line border-t border-(--color-line) pt-3 text-sm leading-relaxed text-(--color-ink-soft)">
          {parts.map((part, i) =>
            /^\(\d\)$/.test(part) ? (
              <span
                key={i}
                className="mx-0.5 rounded-sm bg-(--color-gold-soft) px-1.5 py-0.5 font-medium text-(--color-ink)"
              >
                {part}
              </span>
            ) : (
              <span key={i}>{part}</span>
            )
          )}
        </div>
      </div>

      <div className="mt-5 space-y-4">
        {passage.blanks.map((blank, bi) => {
          const selected = answers[blank.id];
          return (
            <div
              key={blank.id}
              className="relative rounded-sm border border-(--color-line) bg-(--color-paper-raised) p-4"
            >
              <BookmarkToggle
                id={blank.id}
                bookmarks={bookmarks}
                onToggleBookmark={onToggleBookmark}
                className="absolute right-3 top-3 z-10 p-1"
              />
              <p className="pr-6 text-sm font-medium text-(--color-ink)">空欄 ({bi + 1})</p>
              <div className="mt-2 grid grid-cols-2 gap-2">
                {blank.choices.map((choice, i) => (
                  <button
                    key={i}
                    onClick={() => handleSelect(bi, i)}
                    disabled={selected !== undefined}
                    className={`rounded-sm border px-3 py-2 text-left text-sm transition-colors ${
                      allAnswered
                        ? choiceStyle(selected, i, blank.answer)
                        : selected === i
                          ? "border-(--color-gold) bg-(--color-gold-soft) text-(--color-ink)"
                          : "border-(--color-line) bg-(--color-paper-raised) text-(--color-ink)"
                    }`}
                  >
                    {choice}
                  </button>
                ))}
              </div>
              {allAnswered && (
                <div role="region" aria-label="解説">
                  <Announce
                    message={`空欄 (${bi + 1})。${verdictMessage(
                      selected === blank.answer,
                      answerLabel(blank.choices, blank.answer),
                      blank.explanation
                    )}`}
                  />
                  {selected !== blank.answer && <MissReasonPicker itemId={blank.id} />}
                  <p className="mt-3 whitespace-pre-line border-t border-(--color-line) pt-2 text-xs leading-relaxed text-(--color-muted)">
                    {blank.explanation}
                  </p>
                </div>
              )}
            </div>
          );
        })}
      </div>

      {allAnswered && <NextButton onClick={onNext}>{isLast ? "結果を見る" : "次へ"}</NextButton>}
    </>
  );
}

/**
 * Part 7（読解）：1文書の設問をまとめて出題する（すきま時間モードでは1つの文書のみの問題を対象とする）。
 * 本文は設問に答える間も画面上部に表示し続ける。
 * 途中で中断した文書を再開するときは、解答済みの設問を飛ばして最初の未解答の設問から続ける
 * （すべて解答済みの場合は最後の設問を解答済みの状態で表示する）。
 */
export function ReadingCard({
  passage,
  restored,
  bookmarks,
  onToggleBookmark,
  isLast,
  onAnswer,
  onNext,
}: QuickCardProps & { passage: ReadingPassage; restored: Record<string, number> }) {
  const [answers, setAnswers] = useState<Record<string, number>>(restored);

  function handleSelect(qi: number, i: number) {
    const question = passage.questions[qi];
    if (answers[question.id] !== undefined) return;
    setAnswers((prev) => ({ ...prev, [question.id]: i }));
    onAnswer({
      id: question.id,
      level: question.level,
      correct: i === question.answer,
      title: question.question,
      answer: question.choices[question.answer],
      selected: i,
    });
  }

  return (
    <>
      <div className="mt-6 rounded-sm border border-(--color-line) bg-(--color-paper-raised) p-5">
        <p className="text-xs font-medium text-(--color-muted)">Part 7 ・ {passage.title}</p>
        <div className="mt-3 max-h-56 overflow-y-auto whitespace-pre-line border-t border-(--color-line) pt-3 text-sm leading-relaxed text-(--color-ink-soft)">
          {passage.passage}
        </div>
      </div>

      <SetQuestions
        secondsPerQuestion={TIME_LIMITS.reading}
        questions={passage.questions}
        answers={answers}
        onSelect={handleSelect}
        bookmarks={bookmarks}
        onToggleBookmark={onToggleBookmark}
        nextLabel={isLast ? "結果を見る" : "次へ"}
        onNext={onNext}
        ariaLabels
      />
    </>
  );
}
