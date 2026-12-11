# Luca Cardelli's mail of 2026-12-10 23:18 UTC, parsed and decoded

The mail as received, its text part decoded and its four inline images transcribed to text in their places, symbol for symbol.  The images are beside this file, `image-1.png` to `image-4.png`, so that a reader can check the transcription.  Removed for publication: the mail addresses in the headers and in the quoted mails, and the token of the Overleaf share link, written `[share link removed]`.  The raw `.eml` is not published.

## Headers

- From: Luca Cardelli
- To: Udi (Ehud Shapiro)
- Date: Thu, 10 Dec 2026 23:18:42 +0000
- Subject: Re: Grassroots Contracts Calculus
- Parts: 1 text/plain; 2 text/html; 3 to 6 image/png, inline, each named `image.png`, in the order of `image-1.png` to `image-4.png`.

## Text

Hi Udi, sorry, I was busy with a committee.

I prompted Claude to read the papers and do a "language translation" to a language I am more familiar with.
The whole syntax and semantics of a "volition-guarded calculus" in three rules.
No distributed state, no atomic transaction, no equivalence classes .... (of course all that is required for a sound distributed implementation of the rules).

I wonder if you can still recognize it.

### [image 1: Syntax] (`image-1.png`)

```
SYNTAX

Metavariables
  a, b, c    agent names (countably infinite set 𝒜)
  x, y, z    agent variables           v, w   data variables
  k          constants                 f      function symbols (with arity)
  p          predicate symbols (with arity ≥ 0; p() written p)

Contracts
  Terms        t ::= x | v | k | f(t₁,…,tₙ)
  Atoms        s ::= p(t₁,…,tₙ)
  Polarised    π ::= s | ¬s
  Literals     ℓ ::= x:π
  Rules        C ::= Q H ← B          Q = {x₁,…,xₙ}, n ≥ 0   (the guards)
                                      H, B finite sets of literals
  Contracts    G ::= finite set of rules

  A(C) := { x | x:π ∈ H ∪ B }         the agents of C;  Q ⊆ A(C)

Systems
  Ground terms  g ::= a | k | f(g₁,…,gₙ)
  Ground atoms  φ ::= p(g₁,…,gₙ)
  Ground lits   λ ::= a:φ | a:¬φ
  Intentions    ι ::= ⟨A ⊢ η⟩         A finite set of agent names
                                      η finite non-empty set of ground literals,
                                        with subjects in A
  Facts              a:φ              φ holds in a's local state
  Wills              a ▷ ι            a is willing that ι happen
  Systems       S ::= finite set of facts and wills

Well-formed rules  (C = Q H ← B)
  (W1) H ≠ ∅, and H contains no pair x:s, x:¬s
  (W2) x:¬s ∈ H  ⇒  x:s ∈ B
  (W3) Agent provenance: every agent variable occurring in an atom of H
       is in A(C) or occurs in a positive literal of B
  (W4) Volition: let Γ(C) be the graph on A(C) with an edge {x,y} when
       x ≠ y, x:s ∈ B positive, and y occurs in s.  Then Γ(C) is
       connected, or every connected component of Γ(C) meets Q
  (W5) Q = ∅  ⇒  every x ∈ A(C) is the subject of a literal of H
  (W6) Range restriction: every variable of C is in A(C), or occurs in a
       positive literal of B, or (only if Q ≠ ∅) occurs in H

Grassroots contract: every rule well-formed, and G contains an
  introductory rule   {x,y} H ← x:person, y:person   with A = {x,y},
  H positive, y occurring in every atom at x and x in every atom at y

Well-formed systems:  a ▷ ⟨A ⊢ η⟩ ∈ S  ⇒  a ∈ A
```

### [image 2: Operational semantics] (`image-2.png`)

```
OPERATIONAL SEMANTICS

Judgement     G, P ⊢ S —α—▶ S′          P finite set of agent names
Labels        α ::= a+ι | a-ι | ι

Instances     θ maps agent variables to agent names, injectively on A(C),
              and data variables to ground terms;  extended to literals
              and sets of literals homomorphically

Auxiliary     (for a set η of ground literals)
  S ⊨ η        iff   a:φ ∈ S for each a:φ ∈ η,    a:φ ∉ S for each a:¬φ ∈ η
  S ⋉ η        iff   a:φ ∉ S for each a:φ ∈ η,    a:φ ∈ S for each a:¬φ ∈ η
                     (every literal of η changes S)
  S ⊕ η         :=    (S \ {a:φ | a:¬φ ∈ η}) ∪ {a:φ | a:φ ∈ η}
  S \ ι         :=    S \ {b ▷ ι | b ∈ 𝒜}

Rules

        a ∈ A ⊆ P          a ▷ ⟨A ⊢ η⟩ ∉ S
(Will)  ─────────────────────────────────────────
        G, P ⊢ S —a+⟨A⊢η⟩—▶ S ∪ {a ▷ ⟨A ⊢ η⟩}

        a ▷ ι ∈ S
(Unwill)─────────────────────────────────────────
        G, P ⊢ S —a-ι—▶ S \ {a ▷ ι}

        Q H ← B ∈ G          θ(A(C)) ⊆ P
        S ⊨ θB               S ⋉ θH
        ι = ⟨θ(A(C)) ⊢ θH⟩       b ▷ ι ∈ S  for every b ∈ θQ
(Act)   ─────────────────────────────────────────
        G, P ⊢ S —ι—▶ (S ⊕ θH) \ ι

Runs
  Initial system: ∅.  A run is a finite or infinite sequence
    ∅ = S₀ —α₁—▶ S₁ —α₂—▶ S₂ ⋯
  ι is enabled in S if  G, P ⊢ S —ι—▶ S′  for some S′.
  A run is live if no ι is enabled in every system of some infinite
    suffix in which no step is labelled ι.
  A run is correct if it is live.  (Every run is safe by construction.)
  (Will) and (Unwill) steps carry no liveness obligation.
```

### [image 3: Two notes] (`image-3.png`)

Two notes:

- **Safety.** In the papers, "safe" means every step is a transition of the system. Since a run here is built from the rules, that holds trivially, and only liveness carries content.
- **Liveness definition.** "Enabled in every system of some infinite suffix" is weak fairness, as in [11]'s Definition 2.5. A finite run is live iff no ι is enabled in its last system. That matches [11] when a finite run is read as stopping there for good.

### Text, continued

==================================

Examples:

*Knowledge* (Calculus §3)

```
Establish   {x}    x:identity, x:person  ←  x:¬identity
Acquaint    {x,y}  x:knows(y), y:knows(x)  ←  x:person, y:person
  (introductory)
```

*Friendship* (Calculus §2, written as its full text, with the defined phrases expanded)

```
Befriend    {x,y}  x:friend(y), y:friend(x)
                     ←  x:person, y:person, x:knows(y), y:knows(x),
                        x:¬friend(y), y:¬friend(x)
Unfriend    {x}    x:¬friend(y), y:¬friend(x)
                     ←  x:person, y:person, x:friend(y), y:friend(x)
```

*DAO: Deliver proposal* (Calculus §3, unguarded; v is the proposal, w the DAO)

```
Deliver     {}     x:delivered(v,w,y), y:proposal(v,w)
                     ←  x:steward(w), x:proposal(v,w), x:listed(y,w),
                        x:¬delivered(v,w,y), y:¬proposal(v,w)
```

*Guardians: Ward acquaint* (Calculus §5)

```
WardAcq     {x,y}  x:knows(y), y:knows(x)  ←  x:ward, x:has_guardian(z), y:person
```

The paper writes has_guardian(_). Without the anonymous variable I use a fresh variable z. In a positive literal that means the same thing, and z is not in A(C), so it doesn't affect Volition.

*Child-safe social network* ([11] §2.2; x, y children, x′, y′ their parents)

```
ChildBef    {x,y,x′,y′}  x:friend(y), y:friend(x)
                           ←  x:child_of(x′), y:child_of(y′), x′:friend(y′), x:¬friend(y)
ChildUnf₁   {x}          x:¬friend(y), y:¬friend(x)
                           ←  x:child_of(x′), y:child_of(y′), x:friend(y)
ChildUnf₂…₄ the same with guard {y}, {x′} or {y′}
```

[11]'s "guarded by any one of four" is four rules, one per guard. In ChildBef, Γ is the path x – x′ – y′ – y, so it is connected and needs no extra guards. The paper leaves the parent relation external; here it is the fact child_of.

*A rejected rule.* This unguarded version of Acquaint

```
{}  x:knows(y), y:knows(x)  ←  x:person, y:person
```

fails (W4): Γ has two components and neither contains a guard. It would let two strangers become acquainted without either one willing it, which is exactly what Volition forbids.

*Operational Reduction Examples:*

### [image 4: Reductions] (`image-4.png`)

**1. Alice and Bob: meet, befriend, unfriend.** G = Knowledge ∪ Friendship, P = {a,b}.

```
∅
—a+ι₁—▶ —ι₁—▶ —b+ι₁′—▶ —ι₁′—▶
  { a:identity, a:person, b:identity, b:person }
      ι₁ = ⟨{a} ⊢ a:identity, a:person⟩,   ι₁′ likewise for b

—a+ι₂—▶   S ∪ {a ▷ ι₂}          ι₂ = ⟨{a,b} ⊢ a:knows(b), b:knows(a)⟩
          ι₂ is not enabled: b has not willed it
—b+ι₂—▶ —ι₂—▶
  { …, a:knows(b), b:knows(a) }            (both wills consumed)

—a+ι₃—▶ —b+ι₃—▶ —ι₃—▶
  { …, a:friend(b), b:friend(a) }          ι₃ = ⟨{a,b} ⊢ a:friend(b), b:friend(a)⟩

—b+ι₄—▶ —ι₄—▶
  { a:identity, a:person, b:identity, b:person, a:knows(b), b:knows(a) }
      ι₄ = ⟨{a,b} ⊢ a:¬friend(b), b:¬friend(a)⟩
```

The last step is worth a look. The Unfriend instance θ = [x↦a, y↦b] has guard a. The instance [x↦b, y↦a] has guard b. Both produce the *same* intention ι₄: same participants, same set of head literals. So either party's will fires it. "Alice may end her friendship with Bob" becomes symmetric for free, because an intention abstracts over which rule instance fulfils it.

**2. Unguarded delivery.** G ∋ Deliver, P = {a,b}.

```
S  = { a:steward(delos), a:proposal(p1,delos), a:listed(b,delos) }
ι  = ⟨{a,b} ⊢ a:delivered(p1,delos,b), b:proposal(p1,delos)⟩

S —ι—▶ S ∪ { a:delivered(p1,delos,b), b:proposal(p1,delos) }
```

No will is involved. ι is enabled in S, so by liveness every correct run from S eventually takes it. Once taken, ι is no longer enabled: its negative body literals now fail, and so does `S ⋉ θH`. So the rule fires exactly once.

**3. A will made in advance.** Run 1 with a different order: a wills ι₃ (Befriend) at the very start, in ∅.

```
∅ —a+ι₃—▶ { a ▷ ι₃ } —…—▶ (establish, acquaint as above) —b+ι₃—▶ —ι₃—▶
```

Nothing is enabled until the body holds. a's will simply waits in S, because (Unwill) is the only other way to remove it. So an intention is a standing commitment, not an action taken at a moment. That follows from [11]'s semantics, and our syntax makes it easy to see.

### Text, continued

Luca

## Quoted earlier mails

> On Tue, Dec 1, 2026 at 9:10 PM Udi wrote:
>
> Hi Luca,
>
> It was great to meet and spend time together.
> Here is the Calculus paper we discussed:
>
> [share link removed]
>
> Feel free to do with it as you please.
> Regarding the spheres, they are all public and have all the info in them.
> Here is the master:
>
> https://peoplesweb.org/
>
> There is one for villagers:
>
> https://peoplesweb.org/villagers/
>
> And one for children:
>
> https://peoplesweb.org/childhood/
>
> Looking forward to working together on this
> Udi
>
> *From:* Udi
> *Date:* Thursday, 26 November 2026 at 22:49
> *To:* Andy Lewis-Pye; Luca Cardelli
> *Subject:* Grassroots Contracts Calculus
>
> Dear Andy, Luca,
>
> I finally have a version of the Calculus paper I can share:
>
> [share link removed]
>
> The main progress is in using volition-guarded universally-quantified implications for the contracts, and in the clean set of contract operations that generate contract inheritance graphs.
>
> It is still preliminary, but "battle-tested" on our rather-large grassroots contracts inheritance graphs, here:
>
> https://peoplesweb.org/
>
> and here:
>
> https://peoplesweb.org/villagers/
>
> Your feedback and contributions are very welcome
>
> Udi
