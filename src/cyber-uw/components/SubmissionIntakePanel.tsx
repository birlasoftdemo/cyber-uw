import { useEffect, useMemo, useState } from 'react'
import { intakeMetricsForCase } from '../data/clientFeedbackDemo'
import type { CyberCase } from '../types'
import { DocSheetExtractedFields } from './SubmissionDocumentsPanel'

function MetricIcon() {
  return (
    <span className="intake-metric__icon" aria-hidden="true">
      <svg viewBox="0 0 20 20" width="14" height="14" fill="none">
        <rect x="5.5" y="3.5" width="9" height="12" rx="1.4" stroke="#fff" strokeWidth="1.4" />
        <rect x="3.5" y="5.5" width="9" height="12" rx="1.4" fill="#1b1564" stroke="#fff" strokeWidth="1.4" />
      </svg>
    </span>
  )
}

/** Extracted intake fields, one document tab at a time. */
export function SubmissionIntakePanel({ c }: { c: CyberCase }) {
  const metrics = intakeMetricsForCase(c)
  const firstAttentionId = useMemo(
    () =>
      metrics.docs.find((doc) => doc.status === 'Missing' || doc.status === 'Review Required')?.id ??
      metrics.docs[0]?.id ??
      null,
    [metrics.docs],
  )
  const [selectedId, setSelectedId] = useState<string | null>(firstAttentionId)

  useEffect(() => {
    setSelectedId(firstAttentionId)
  }, [c.id, firstAttentionId])

  const selectedDoc = metrics.docs.find((doc) => doc.id === selectedId) ?? metrics.docs[0] ?? null

  return (
    <section className="spec-info-panel" aria-label="Intake">
      <header className="spec-info-panel__bar">
        <h3>Intake</h3>
      </header>

      <div className="intake-panel__metrics intake-panel__metrics--two" aria-label="Intake metrics">
        <article className="intake-metric">
          <MetricIcon />
          <span className="intake-metric__label">Missing Documents</span>
          <strong className="intake-metric__value">{metrics.missingDocs}</strong>
        </article>
        <article className="intake-metric">
          <MetricIcon />
          <span className="intake-metric__label">Duplicate Docs Check</span>
          <strong className="intake-metric__value intake-metric__value--complete">
            {metrics.duplicateCheckLabel}
          </strong>
        </article>
      </div>

      <div className="intake-extract">
        <div className="intake-doc-tabs" role="tablist" aria-label="Extracted fields by document">
          {metrics.docs.map((doc) => {
            const selected = selectedDoc?.id === doc.id
            return (
              <button
                key={doc.id}
                type="button"
                role="tab"
                id={`intake-doc-tab-${doc.id}`}
                aria-selected={selected}
                aria-controls="intake-doc-panel"
                tabIndex={selected ? 0 : -1}
                className={`intake-doc-tabs__tab${selected ? ' intake-doc-tabs__tab--active' : ''}`}
                onClick={() => setSelectedId(doc.id)}
              >
                {doc.name}
              </button>
            )
          })}
        </div>
        {selectedDoc ? (
          <div
            role="tabpanel"
            id="intake-doc-panel"
            aria-labelledby={`intake-doc-tab-${selectedDoc.id}`}
          >
            <DocSheetExtractedFields c={c} docId={selectedDoc.id} docStatus={selectedDoc.status} />
          </div>
        ) : null}
      </div>
    </section>
  )
}
