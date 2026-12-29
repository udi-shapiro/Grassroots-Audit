import Grassroots.IVMAT.Arrive
import Grassroots.IVMAT.Check
import Grassroots.IVMAT.Complete
import Grassroots.IVMAT.Conditions
import Grassroots.IVMAT.Contracts
import Grassroots.IVMAT.Decided
import Grassroots.IVMAT.Delivery
import Grassroots.IVMAT.Eventual
import Grassroots.IVMAT.Example
import Grassroots.IVMAT.Induced
import Grassroots.IVMAT.Insufficient
import Grassroots.IVMAT.Invariants
import Grassroots.IVMAT.Liveness
import Grassroots.IVMAT.Messages
import Grassroots.IVMAT.OfCalculus
import Grassroots.IVMAT.Phases
import Grassroots.IVMAT.Proposals
import Grassroots.IVMAT.Protocol
import Grassroots.IVMAT.Refusals
import Grassroots.IVMAT.Rounds
import Grassroots.IVMAT.Runs
import Grassroots.IVMAT.Safety
import Grassroots.IVMAT.Stages
import Grassroots.IVMAT.Stay
import Grassroots.IVMAT.Unwilling

#print axioms Grassroots.IVMAT.induced_isRun
#print axioms Grassroots.IVMAT.votes_unwilling
#print axioms Grassroots.IVMAT.liveness_in_run
#print axioms Grassroots.IVMAT.liveness_with_stopped
#print axioms Grassroots.IVMAT.liveness
#print axioms Grassroots.IVMAT.completeness
#print axioms Grassroots.IVMAT.sufficient_voters
#print axioms Grassroots.IVMAT.insufficient_voters
#print axioms Grassroots.IVMAT.strong_consistency_complete
#print axioms Grassroots.IVMAT.locality
#print axioms Grassroots.IVMAT.sysOf_reach_run
#print axioms Grassroots.IVMAT.sysOf_run_reach
#print axioms Grassroots.IVMAT.the_check
#print axioms Grassroots.IVMAT.eventual_consistency_state
#print axioms Grassroots.IVMAT.eventual_consistency_taken

namespace IVMATReview
open Grassroots.IVMAT

variable {Ag Atom Vol A : Type} [LinearOrder Ag] (S : Sys Ag Atom Vol A)

-- Even when y differs from x, the Will constructor accepts this label.
theorem willingAnotherJoin (x y : Ag) (hx : S.person x) :
    ∃ t, PStep S ⟨fun _ => ∅, ∅⟩ (.will x (.join y)) t := by
  exact ⟨_, PStep.will (Or.inl hx) (by simp)⟩

-- No possible target state for a second undertaking, even after a new Will.
theorem noRepeatJoin (x : Ag) (s t : PState Ag Atom Vol A)
    (h : .joined ∈ s.conf x) : ¬ PStep S s (.join x) t := by
  intro step
  cases step with
  | join _ fresh _ => exact fresh h

-- The two protocol atoms at creation do not establish source presence.
omit [LinearOrder Ag] in
theorem justStarted (z maker : Ag) (hz : ¬ S.person z) :
    ¬ Present S z ({.joined, .maker maker} : PLoc Ag Atom Vol A) := by
  simp [Present, hz]

#print axioms willingAnotherJoin
#print axioms noRepeatJoin
#print axioms justStarted

end IVMATReview
