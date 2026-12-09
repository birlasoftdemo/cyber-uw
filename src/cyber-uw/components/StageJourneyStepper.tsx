import { Check } from 'lucide-react'
import type { ReactNode } from 'react'
import { JOURNEY_STEPS, type JourneyStepId } from '../constants/journeyNav'

type StepState = 'completed' | 'current' | 'pending'

function stateForIndex(index: number, currentIndex: number): StepState {
  if (index < currentIndex) return 'completed'
  if (index === currentIndex) return 'current'
  return 'pending'
}

function statusLabel(state: StepState): string {
  switch (state) {
    case 'completed':
      return 'Completed'
    case 'current':
      return 'In progress'
    case 'pending':
      return 'Pending'
    default: {
      const _exhaustive: never = state
      return _exhaustive
    }
  }
}

function connectorState(index: number, currentIndex: number): 'done' | 'active' | 'todo' {
  if (index < currentIndex) return 'done'
  if (index === currentIndex) return 'active'
  return 'todo'
}

/** Vertical stage list for the case sidebar. */
export function StageJourneyStepper({
  journeyStep,
  onJourney,
}: {
  journeyStep: JourneyStepId
  onJourney: (step: JourneyStepId) => void
}) {
  const currentIndex = Math.max(
    0,
    JOURNEY_STEPS.findIndex((step) => step.id === journeyStep),
  )

  return (
    <ol className="stage-journey stage-journey--rail" aria-labelledby="stage-journey-heading">
      {JOURNEY_STEPS.map((step, index) => {
        const state = stateForIndex(index, currentIndex)
        const connector = connectorState(index, currentIndex)
        const isLast = index === JOURNEY_STEPS.length - 1

        return (
          <li
            key={step.id}
            className={`stage-journey__item stage-journey__item--${state}`}
          >
            <button
              type="button"
              className="stage-journey__hit"
              aria-label={`${step.label}, ${statusLabel(state)}`}
              aria-current={state === 'current' ? 'step' : undefined}
              onClick={() => onJourney(step.id)}
            >
              <span className={`stage-journey__node stage-journey__node--${state}`} aria-hidden>
                {state === 'completed' ? <Check size={12} strokeWidth={3} /> : null}
              </span>
              <span className="stage-journey__copy">
                <span className="stage-journey__title">{step.label}</span>
                <span className={`stage-journey__status stage-journey__status--${state}`}>
                  {statusLabel(state)}
                </span>
              </span>
            </button>
            {isLast ? null : (
              <span
                className={`stage-journey__connector stage-journey__connector--${connector}`}
                aria-hidden
              />
            )}
          </li>
        )
      })}
    </ol>
  )
}

/** Case chrome strip — prev/next left, actions right. */
export function JourneyPrevNextBar({
  journeyStep,
  onJourney,
  actions,
}: {
  journeyStep: JourneyStepId
  onJourney: (step: JourneyStepId) => void
  actions?: ReactNode
}) {
  const currentIndex = Math.max(
    0,
    JOURNEY_STEPS.findIndex((step) => step.id === journeyStep),
  )
  const count = JOURNEY_STEPS.length
  const atStart = currentIndex <= 0
  const atEnd = currentIndex >= count - 1
  const prev = atStart ? null : JOURNEY_STEPS[currentIndex - 1]
  const next = atEnd ? null : JOURNEY_STEPS[currentIndex + 1]

  return (
    <section className="spec-tracker" aria-label="Case stage navigation">
      <div className="spec-tracker__bar spec-tracker__bar--nav-only">
        <div className="spec-tracker__nav" role="group" aria-label="Stage previous and next">
          <button
            type="button"
            className="spec-tracker__prev"
            disabled={atStart}
            aria-label={prev ? `Previous stage: ${prev.label}` : 'Previous stage'}
            onClick={() => {
              if (!prev) return
              onJourney(prev.id)
            }}
          >
            ‹ Previous
          </button>
          <span className="spec-tracker__count" aria-live="polite">
            {currentIndex + 1} / {count}
          </span>
          <button
            type="button"
            className="spec-tracker__next"
            disabled={atEnd}
            aria-label={next ? `Next stage: ${next.label}` : 'Next stage'}
            onClick={() => {
              if (!next) return
              onJourney(next.id)
            }}
          >
            Next ›
          </button>
        </div>
        <div className="spec-tracker__actions">{actions}</div>
      </div>
    </section>
  )
}
