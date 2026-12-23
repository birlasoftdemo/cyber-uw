import {
  Bell,
  ClipboardCheck,
  ClipboardList,
  FileBarChart,
  LayoutDashboard,
  ListChecks,
  Scale,
  ShieldAlert,
  XCircle,
} from 'lucide-react'
import { BirlasoftLogo } from './BirlasoftLogo'
import { type JourneyStepId } from '../constants/journeyNav'
import { useCyberUwStore } from '../store/cyberUwStore'
import type { CyberShellView } from './CyberShellToolbar'
import {
  dashboardCounterForCase,
  isDecisionReady,
  submissionStatus,
} from '../utils/submissionStatus'
import { StageJourneyStepper } from './StageJourneyStepper'

export type SpecQueue =
  | 'all'
  | 'new'
  | 'progress'
  | 'referred'
  | 'awaitingBroker'
  | 'decisionReady'
  | 'declined'

export function SpecSidebar({
  shellView,
  queue,
  caseOpen,
  journeyStep,
  onQueue,
  onNavigate,
  onJourney,
}: {
  shellView: CyberShellView
  queue: SpecQueue
  caseOpen: boolean
  journeyStep: JourneyStepId
  onQueue: (queue: SpecQueue) => void
  onNavigate: (view: CyberShellView) => void
  onJourney: (step: JourneyStepId) => void
}) {
  const cases = useCyberUwStore((s) => s.cases)
  const referrals = useCyberUwStore((s) => s.referrals)
  const openReferrals = referrals.filter((r) => r.status !== 'resolved').length

  let newSubmissions = 0
  let inProgress = 0
  let referred = 0
  let awaitingBroker = 0
  let decisionReady = 0
  let declined = 0
  for (const c of cases) {
    if (isDecisionReady(c, referrals)) decisionReady += 1
    if (submissionStatus(c, referrals) === 'Declined') declined += 1
    const bucket = dashboardCounterForCase(c, referrals)
    switch (bucket) {
      case 'newSubmissions':
        newSubmissions += 1
        break
      case 'inProgress':
        inProgress += 1
        break
      case 'referred':
        referred += 1
        break
      case 'awaitingBroker':
        awaitingBroker += 1
        break
      case null:
        break
      default: {
        const _exhaustive: never = bucket
        void _exhaustive
      }
    }
  }

  const onList = shellView === 'workbench' && !caseOpen

  if (caseOpen) {
    return (
      <aside className="spec-sidebar spec-sidebar--journey" aria-label="Case progress">
        <div className="spec-home__brand">
          <BirlasoftLogo />
        </div>
        <nav aria-label="Case stages" className="spec-sidebar__journey-nav">
          <p className="stage-journey__heading" id="stage-journey-heading">
            Stages
          </p>
          <StageJourneyStepper journeyStep={journeyStep} onJourney={onJourney} />
        </nav>
      </aside>
    )
  }

  return (
    <aside className="spec-sidebar" aria-label="Console">
      <div className="spec-home__brand">
        <BirlasoftLogo />
      </div>
      <nav aria-label="Console">
        <button
          type="button"
          className={`spec-nav__item${onList && queue === 'all' ? ' spec-nav__item--parent' : ''}`}
          aria-current={onList && queue === 'all' ? 'page' : undefined}
          onClick={() => onQueue('all')}
        >
          <LayoutDashboard size={16} aria-hidden />
          Dashboard
        </button>
        <button
          type="button"
          className={`spec-nav__sub${onList && queue === 'new' ? ' spec-nav__sub--active' : ''}`}
          aria-current={onList && queue === 'new' ? 'page' : undefined}
          onClick={() => onQueue('new')}
        >
          <ClipboardList size={14} aria-hidden />
          <span>New Submissions</span>
          <em aria-label={`${newSubmissions} new`}>{newSubmissions}</em>
        </button>
        <button
          type="button"
          className={`spec-nav__sub${onList && queue === 'progress' ? ' spec-nav__sub--active' : ''}`}
          aria-current={onList && queue === 'progress' ? 'page' : undefined}
          onClick={() => onQueue('progress')}
        >
          <ListChecks size={14} aria-hidden />
          <span>In progress</span>
          <em aria-label={`${inProgress} in progress`}>{inProgress}</em>
        </button>
        <button
          type="button"
          className={`spec-nav__sub${onList && queue === 'referred' ? ' spec-nav__sub--active' : ''}`}
          aria-current={onList && queue === 'referred' ? 'page' : undefined}
          onClick={() => onQueue('referred')}
        >
          <ShieldAlert size={14} aria-hidden />
          <span>Referred</span>
          <em aria-label={`${referred} referred`}>{referred}</em>
        </button>
        <button
          type="button"
          className={`spec-nav__sub${onList && queue === 'awaitingBroker' ? ' spec-nav__sub--active' : ''}`}
          aria-current={onList && queue === 'awaitingBroker' ? 'page' : undefined}
          onClick={() => onQueue('awaitingBroker')}
        >
          <ClipboardCheck size={14} aria-hidden />
          <span>Broker Follow-up</span>
          <em aria-label={`${awaitingBroker} awaiting broker`}>{awaitingBroker}</em>
        </button>
        <button
          type="button"
          className={`spec-nav__sub${onList && queue === 'decisionReady' ? ' spec-nav__sub--active' : ''}`}
          aria-current={onList && queue === 'decisionReady' ? 'page' : undefined}
          onClick={() => onQueue('decisionReady')}
        >
          <Scale size={14} aria-hidden />
          <span>Decision-ready</span>
          <em aria-label={`${decisionReady} decision-ready`}>{decisionReady}</em>
        </button>
        <button
          type="button"
          className={`spec-nav__sub${onList && queue === 'declined' ? ' spec-nav__sub--active' : ''}`}
          aria-current={onList && queue === 'declined' ? 'page' : undefined}
          onClick={() => onQueue('declined')}
        >
          <XCircle size={14} aria-hidden />
          <span>Declined</span>
          <em aria-label={`${declined} declined`}>{declined}</em>
        </button>
        <button
          type="button"
          className={`spec-nav__item${shellView === 'insights' ? ' spec-nav__item--parent' : ''}`}
          aria-current={shellView === 'insights' ? 'page' : undefined}
          onClick={() => onNavigate('insights')}
        >
          <FileBarChart size={16} aria-hidden />
          Reports
        </button>
        <button
          type="button"
          className={`spec-nav__item${shellView === 'referrals' ? ' spec-nav__item--parent' : ''}`}
          aria-current={shellView === 'referrals' ? 'page' : undefined}
          onClick={() => onNavigate('referrals')}
        >
          <Bell size={16} aria-hidden />
          <span>Notifications</span>
          <em aria-label={`${openReferrals} open notifications`}>{openReferrals}</em>
        </button>
      </nav>
    </aside>
  )
}

export function queueCountLabel(status: ReturnType<typeof submissionStatus>) {
  return status
}
