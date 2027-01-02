import { TimeLimit } from "../TimeLimit";
import type { ReactNode } from "react";
import { BookmarkToggle, NextButton } from "./shared";
import { CHOICE_LABELS, choiceStyle } from "./constants";
import { Announce } from "../Announce";
import { answerLabel, verdictMessage } from "../../lib/announce";
import { MissReasonPicker } from "../MissReasonPicker";

type Question = { id: string; question: string; choices: string[]; answer: number; explanation: string };

/** 1つの文書・音声の設問を並べて出す。正誤と解説は、全問を選んでからまとめて表示する */
export function SetQuestions({ questions, answers, onSelect, bookmarks, onToggleBookmark, ariaLabels, nextLabel, onNext, after, renderExtra, secondsPerQuestion, playing }: {
  questions: Question[];
  answers: Record<string, number>;
  onSelect: (questionIndex: number, choiceIndex: number) => void;
  bookmarks: string[];
  onToggleBookmark: (id: string) => void;
  ariaLabels?: boolean;
  nextLabel: string;
  onNext: () => void;
  after?: ReactNode;
  renderExtra?: (questionIndex: number) => ReactNode;
  secondsPerQuestion: number;
  playing?: boolean;
}) {
  const done = questions.every((q) => answers[q.id] !== undefined);
  return (
    <div className="mt-5 space-y-4">
      <TimeLimit
        key={questions[0].id}
        seconds={secondsPerQuestion * questions.length}
        active={!done}
        playing={playing}
        onExpire={() => questions.forEach((q, i) => answers[q.id] === undefined && onSelect(i, -1))}
      />
      {questions.map((q, qi) => {
        const selected = answers[q.id];
        return (
          <div key={q.id} className="relative rounded-sm border border-(--color-line) bg-(--color-paper-raised) p-5">
            <BookmarkToggle id={q.id} bookmarks={bookmarks} onToggleBookmark={onToggleBookmark} />
            <p className="text-xs text-(--color-muted)">設問 {qi + 1} / {questions.length}</p>
            <p className="mt-1 pr-8 text-base leading-relaxed text-(--color-ink)">{q.question}</p>
            <div className="mt-4 space-y-2.5">
              {q.choices.map((choice, i) => (
                <button
                  key={i}
                  onClick={() => onSelect(qi, i)}
                  disabled={selected !== undefined}
                  aria-pressed={selected === i}
                  aria-label={ariaLabels ? `${CHOICE_LABELS[i]}. ${choice}` : undefined}
                  className={`flex w-full items-start gap-3 rounded-sm border px-4 py-3 text-left text-sm transition-colors ${
                    done
                      ? choiceStyle(selected, i, q.answer)
                      : selected === i
                        ? "border-(--color-gold) bg-(--color-gold-soft) text-(--color-ink)"
                        : "border-(--color-line) bg-(--color-paper-raised) text-(--color-ink)"
                  }`}
                >
                  <span className="flex h-6 w-6 flex-none items-center justify-center rounded-full border border-current text-xs font-medium">
                    {CHOICE_LABELS[i]}
                  </span>
                  <span className="leading-relaxed">{choice}</span>
                </button>
              ))}
            </div>
            {done && (
              <div role="region" aria-label="解説" className="mt-4 rounded-sm border border-(--color-line) bg-(--color-paper) p-4">
                <Announce
                  message={`設問${qi + 1}。${verdictMessage(selected === q.answer, answerLabel(q.choices, q.answer), q.explanation)}`}
                />
                {selected !== q.answer && <MissReasonPicker itemId={q.id} />}
                <p className="whitespace-pre-line text-sm leading-relaxed text-(--color-ink-soft)">{q.explanation}</p>
                {renderExtra?.(qi)}
              </div>
            )}
          </div>
        );
      })}
      {done && after}
      {done && <NextButton onClick={onNext}>{nextLabel}</NextButton>}
    </div>
  );
}
