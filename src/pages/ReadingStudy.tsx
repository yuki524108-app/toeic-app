import { TIME_LIMITS } from "../components/TimeLimit";
import { SetQuestions } from "../components/quick/SetQuestions";
import { useMemo, useState } from "react";
import { Link, useSearchParams } from "react-router-dom";
import readings from "../data/readings.json";
import type { AppData, ProgressRecord, ReadingPassage } from "../types";
import { updateProgress } from "../lib/spacedRepetition";
import {
  filterPassagesByMode,
  parseStudyMode,
  modeLabel,
  emptyMessage,
} from "../lib/studyQueue";
import { EmptyState, DoneState } from "./WordStudy";
import { QuestionDetail, PassageDetail } from "../components/StudyDetail";
import { FocusLabel } from "../components/FocusLabel";
import { BridgePanel } from "../components/BridgePanel";

const passages = readings as ReadingPassage[];

export default function ReadingStudy({
  data,
  onAnswer,
  onToggleBookmark,
}: {
  data: AppData;
  onAnswer: (record: ProgressRecord) => void;
  onToggleBookmark: (itemId: string) => void;
}) {
  const [searchParams] = useSearchParams();
  const mode = parseStudyMode(searchParams.get("mode"));

  // パッセージ単位でモードに応じてフィルタ（内包するいずれかの設問が条件を満たせば対象）
  const queue = useMemo(
    () => filterPassagesByMode(passages, data, mode),
    // eslint-disable-next-line react-hooks/exhaustive-deps
    [mode]
  );

  const [passageIndex, setPassageIndex] = useState(0);
  const [answers, setAnswers] = useState<Record<string, number>>({});
  const [sessionCorrect, setSessionCorrect] = useState(0);
  const [sessionTotal, setSessionTotal] = useState(0);

  const currentPassage = queue[passageIndex];
  const isDone = passageIndex >= queue.length;

  if (queue.length === 0) {
    return <EmptyState message={emptyMessage[mode]} />;
  }

  if (isDone) {
    return <DoneState correct={sessionCorrect} total={sessionTotal} label="リーディング" />;
  }

  function handleSelect(qi: number, choiceIndex: number) {
    const question = currentPassage.questions[qi];
    if (answers[question.id] !== undefined) return;
    setAnswers((prev) => ({ ...prev, [question.id]: choiceIndex }));
    const correct = choiceIndex === question.answer;
    onAnswer(updateProgress(question.id, "reading", question.level, correct, data.progress[question.id]));
    setSessionTotal((t) => t + 1);
    if (correct) setSessionCorrect((c) => c + 1);
  }

  function handleNext() {
    setAnswers({});
    setPassageIndex((i) => i + 1);
    window.scrollTo?.(0, 0);
  }

  return (
    <div className="mx-auto flex max-w-md flex-col px-5 pb-28 pt-8">
      <div className="flex items-center justify-between">
        <Link to="/" className="text-sm text-(--color-muted)">
          ← ホーム
        </Link>
        <FocusLabel changeKey={passageIndex} className="text-xs text-(--color-muted)">
          {modeLabel[mode]} ・ {passageIndex + 1} / {queue.length}
        </FocusLabel>
      </div>

      <div className="mt-6 rounded-sm border border-(--color-line) bg-(--color-paper-raised) p-5">
        {(currentPassage.type === "double" || currentPassage.type === "triple") && (
          <span className="mb-2 inline-block rounded-sm bg-(--color-paper) px-2 py-0.5 text-[10px] font-medium text-(--color-muted)">
            {currentPassage.type === "triple" ? "3つの文書" : "2つの文書"}
          </span>
        )}
        <p className="text-xs font-medium text-(--color-muted)">
          {currentPassage.title}
        </p>
        <div className="mt-3 max-h-56 overflow-y-auto whitespace-pre-line border-t border-(--color-line) pt-3 text-sm leading-relaxed text-(--color-ink-soft)">
          {currentPassage.passage}
        </div>
        {(currentPassage.type === "double" || currentPassage.type === "triple") &&
          currentPassage.passage2 && (
            <>
              <p className="mt-4 text-xs font-medium text-(--color-muted)">
                {currentPassage.title2}
              </p>
              <div className="mt-3 max-h-56 overflow-y-auto whitespace-pre-line border-t border-(--color-line) pt-3 text-sm leading-relaxed text-(--color-ink-soft)">
                {currentPassage.passage2}
              </div>
            </>
          )}
        {currentPassage.type === "triple" && currentPassage.passage3 && (
          <>
            <p className="mt-4 text-xs font-medium text-(--color-muted)">
              {currentPassage.title3}
            </p>
            <div className="mt-3 max-h-56 overflow-y-auto whitespace-pre-line border-t border-(--color-line) pt-3 text-sm leading-relaxed text-(--color-ink-soft)">
              {currentPassage.passage3}
            </div>
          </>
        )}
      </div>

      <SetQuestions
        secondsPerQuestion={TIME_LIMITS.reading}
        key={currentPassage.id}
        questions={currentPassage.questions}
        answers={answers}
        onSelect={handleSelect}
        bookmarks={data.bookmarks}
        onToggleBookmark={onToggleBookmark}
        nextLabel="次へ"
        onNext={handleNext}
        renderExtra={(qi) => {
          const q = currentPassage.questions[qi];
          return (
            <>
              {answers[q.id] !== q.answer && (
                <BridgePanel kind="reading" itemId={q.id} record={data.progress[q.id]} />
              )}
              <QuestionDetail questionJa={q.questionJa} choices={q.choices} choicesJa={q.choicesJa} answer={q.answer} detail={q.explanationDetail} />
            </>
          );
        }}
        after={<PassageDetail
          texts={[
            { label: currentPassage.title, ja: currentPassage.passageJa },
            { label: currentPassage.title2, ja: currentPassage.passage2Ja },
            { label: currentPassage.title3, ja: currentPassage.passage3Ja },
          ]}
          vocab={currentPassage.vocab}
        />}
      />
    </div>
  );
}
