import { TIME_LIMITS } from "../components/TimeLimit";
import { SetQuestions } from "../components/quick/SetQuestions";
import { useEffect, useMemo, useState } from "react";
import { Link, useSearchParams } from "react-router-dom";
import listeningPart34Sets from "../data/listeningPart34.json";
import type { AppData, ListeningPart34Set, ProgressRecord } from "../types";
import { updateProgress } from "../lib/spacedRepetition";
import {
  filterPassagesByMode,
  parseStudyMode,
  modeLabel,
  emptyMessage,
} from "../lib/studyQueue";
import { isTTSSupported, speakScript } from "../lib/tts";
import { useAudioPlayer } from "../lib/useAudioPlayer";
import { EmptyState, DoneState } from "./WordStudy";
import { QuestionDetail, PassageDetail } from "../components/StudyDetail";
import { AudioControls } from "../components/AudioControls";
import { FocusLabel } from "../components/FocusLabel";
import { BridgePanel } from "../components/BridgePanel";
import { SetGraphic } from "../components/SetGraphic";
import { ShadowingPanel } from "../components/ShadowingPanel";

const sets = listeningPart34Sets as ListeningPart34Set[];

export default function ListeningPart34Study({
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
  const ttsSupported = isTTSSupported();

  const queue = useMemo(() => {
    return filterPassagesByMode(sets, data, mode);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [mode]);

  const [setIndex, setSetIndex] = useState(0);
  const [answers, setAnswers] = useState<Record<string, number>>({});
  const [sessionCorrect, setSessionCorrect] = useState(0);
  const [sessionTotal, setSessionTotal] = useState(0);
  const player = useAudioPlayer();
  const { reset } = player;

  const currentSet = queue[setIndex];
  const isDone = setIndex >= queue.length;
  // セットが切り替わったら再生状態をリセットし、直前の音声を止める（離脱時の停止は useAudioPlayer が行う）
  useEffect(() => {
    reset();
  }, [currentSet?.id, reset]);

  function handlePlay() {
    if (!currentSet) return;
    player.play(({ rate: playRate, stoppedRef, onIndex }) =>
      speakScript(currentSet.script, playRate, {
        pauseMs: 400,
        onLineStart: onIndex,
        stoppedRef,
      })
    );
  }

  function handleSelect(qi: number, choiceIndex: number) {
    const question = currentSet.questions[qi];
    if (answers[question.id] !== undefined) return;
    setAnswers((prev) => ({ ...prev, [question.id]: choiceIndex }));
    const correct = choiceIndex === question.answer;
    onAnswer(updateProgress(question.id, "listeningPart34", question.level, correct, data.progress[question.id]));
    setSessionTotal((t) => t + 1);
    if (correct) setSessionCorrect((c) => c + 1);
  }

  function handleNext() {
    setAnswers({});
    setSetIndex((i) => i + 1);
    window.scrollTo?.(0, 0);
  }

  if (queue.length === 0) {
    return <EmptyState message={emptyMessage[mode]} />;
  }

  if (isDone) {
    const totalQuestions = queue.reduce((sum, s) => sum + s.questions.length, 0);
    return (
      <DoneState
        correct={sessionCorrect}
        total={sessionTotal || totalQuestions}
        label="リスニング Part 3・4"
      />
    );
  }

  const partLabel = currentSet.partType === "part3" ? "Part 3 ・ 会話問題" : "Part 4 ・ トーク問題";

  return (
    <div className="mx-auto flex max-w-md flex-col px-5 pb-28 pt-8">
      <div className="flex items-center justify-between">
        <Link to="/" className="text-sm text-(--color-muted)">
          ← ホーム
        </Link>
        <FocusLabel changeKey={setIndex} className="text-xs text-(--color-muted)">
          {modeLabel[mode]} ・ {setIndex + 1} / {queue.length} セット
        </FocusLabel>
      </div>

      {!ttsSupported && (
        <div className="mt-4 rounded-sm border border-(--color-incorrect) bg-(--color-incorrect-soft) p-3 text-xs leading-relaxed text-(--color-incorrect)">
          お使いのブラウザは音声読み上げ（Web Speech
          API）に対応していないため、代わりに会話・トークのスクリプトを表示しています。
        </div>
      )}

      <div className="mt-6 rounded-sm border border-(--color-line) bg-(--color-paper-raised) p-6">
        <div className="flex items-center justify-between">
          <p className="text-xs font-medium tracking-wide text-(--color-muted)">
            {partLabel}
          </p>
          <p className="text-xs text-(--color-muted)">{currentSet.title}</p>
        </div>

        {ttsSupported ? (
          <AudioControls
 player={player}
 idleLabel="タップして再生"
 playingLabel={(i) => i !== null ? `${currentSet.script[i]?.speaker} の発言を再生中…` : null}
 onPlay={handlePlay}
 />
        ) : (
          <div className="mt-4 space-y-2 border-t border-(--color-line) pt-3 text-sm leading-relaxed text-(--color-ink-soft)">
            {currentSet.script.map((l, i) => (
              <p key={i}>
                <span className="font-medium text-(--color-ink)">{l.speaker}: </span>
                {l.line}
              </p>
            ))}
          </div>
        )}
      </div>

      <SetGraphic graphic={currentSet.graphic} />

      <SetQuestions
        secondsPerQuestion={TIME_LIMITS.part34}
        playing={ttsSupported ? player.isPlaying : undefined}
        key={currentSet.id}
        questions={currentSet.questions}
        answers={answers}
        onSelect={handleSelect}
        bookmarks={data.bookmarks}
        onToggleBookmark={onToggleBookmark}
        nextLabel="次のセットへ"
        onNext={handleNext}
        renderExtra={(qi) => {
          const q = currentSet.questions[qi];
          return (
            <>
              {answers[q.id] !== q.answer && (
                <BridgePanel kind="listeningPart34" itemId={q.id} record={data.progress[q.id]} />
              )}
              <QuestionDetail questionJa={q.questionJa} choices={q.choices} choicesJa={q.choicesJa} answer={q.answer} detail={q.explanationDetail} />
            </>
          );
        }}
        after={<>
          <ShadowingPanel
            lines={currentSet.script.map((l, i) => ({ speaker: l.speaker, text: l.line, ja: currentSet.scriptJa?.[i] }))}
          />
          <PassageDetail texts={[{ label: "スクリプトの和訳", ja: currentSet.scriptJa }]} vocab={currentSet.vocab} />
          {ttsSupported && (
            <div className="rounded-sm border border-(--color-line) bg-(--color-paper-raised) p-4">
              <p className="text-xs font-medium tracking-wide text-(--color-muted)">音声スクリプト</p>
              <div className="mt-2 space-y-1.5 text-sm leading-relaxed text-(--color-ink-soft)">
                {currentSet.script.map((l, i) => (
                  <p key={i}>
                    <span className="font-medium text-(--color-ink)">{l.speaker}: </span>
                    {l.line}
                  </p>
                ))}
              </div>
            </div>
          )}
        </>}
      />
    </div>
  );
}
