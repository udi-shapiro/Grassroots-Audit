# Volition-guarded two-phase commit

Discussion draft · 1 January 2027 · [Manuscript d15bfcf](https://github.com/EShapiro2/IVMAT/tree/d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d)

## 1. The implementation problem

**How can agents that change their states independently carry out an act that changes their states together?**

Alice and Bob know each other and are not friends. They wish to become friends. By [*Befriend*, clause 1 of Digital Friendship](https://github.com/EShapiro2/GLP/blob/d3145eb1ef001942dcf29978f4a90f788a336369/calculus/digital/Digital-Friendship/logic-pragmas.txt#L5-L13), they may do so jointly. In one act Bob becomes a friend of Alice and Alice a friend of Bob.

Alice’s machine can add Bob to her list of friends. Bob’s machine can add Alice to his. One may do so today and the other tomorrow. When did they become friends?

We give two mappings. The first maps a set of contracts $\mathcal G$ to a communicating contract $\mathcal G^P$. All are contracts of the Calculus. An act of $\mathcal G$ may change the local states of several agents at once. An act of $\mathcal G^P$ is local to one agent, delivers a message, or is a meeting of two persons. The agents may take many such steps to carry out one act of $\mathcal G$.

The second mapping, $\sigma$, goes the other way. It interprets a state of $\mathcal G^P$ as a state of $\mathcal G$. Apply $\sigma$ to the successive states of a run and omit consecutive repetitions.

Suppose Alice’s machine decides to commit *Befriend* today. Then, by $\sigma$, Alice and Bob become friends today. Tomorrow, when Bob’s machine receives the decision and adds Alice to his list, they are already friends.

We wish to show [three things](https://github.com/EShapiro2/IVMAT/blob/d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d/sections/cvgi-correct.tex#L302-L310).

- **Safety.** Each run of $\mathcal G^P$ induces a run of $\mathcal G$.
- **Liveness.** Each correct run of $\mathcal G^P$ induces a correct run of $\mathcal G$. In particular, an act that remains enabled is eventually taken.
- **Completeness.** Each correct run of $\mathcal G$ can be realised by a correct run of $\mathcal G^P$ with the same acts, in the same order and with the same effects. The persons may will and unwill acts differently in the two runs.

## 2. From ordinary 2PC to VG2PC

Consider *Befriend* again. For now suppose that the conditions for Alice and Bob to become friends continue to hold and that their machines have no other act to carry out.

### Two-phase commit

In two-phase commit (2PC) one of the participants proposes a transaction. In the first phase the proposer obtains the votes of the participants, including its own. In the second it decides whether to commit or abort the transaction and informs the others. It may commit only if all have voted *Yes*.

Let Alice’s machine be the proposer. Once Bob’s machine has voted *Yes*, it is bound by the decision of Alice’s machine. In particular, while awaiting the decision, it must refrain from doing anything that might prevent it from honouring a commit.

### When should the machines start voting?

A person wills an act. Alice wills *Befriend*. Bob may take a week to make up his mind. Why should either machine be bound during that week?

Alice’s machine asks Bob’s for his consent. If Bob already wills the act, his machine replies *Ready*. Otherwise it waits. When Bob wills the act, it replies *Ready*. On receiving the reply, if Alice still wills the act, her machine initiates an attempt to carry it out by 2PC.

In **volition-guarded two-phase commit** (VG2PC) the proposer thus obtains the consent of the persons whose will is required before asking for votes. In the meantime each machine is free to carry out any other act.

### Why vote if both have consented?

Bob may change his mind. Suppose his machine has sent *Ready* and Bob unwills *Befriend*.

- If he does so just before his machine votes, it votes *No*. Alice’s machine aborts the attempt.
- If he does so just after it votes *Yes*, it records his withdrawal. It must still honour Alice’s decision. If she commits, they become friends. If she aborts, Bob’s withdrawal takes effect.

Bob wills the act once. His machine may have to report his consent and subsequently vote. Sending *Ready* binds it to nothing. Voting *Yes* binds it to the outcome of this attempt.

We distinguish the will **recorded** by the machine from the will **effective** in the state of the contract. While Bob’s vote binds him and the attempt is undecided, his will for the act remains effective even if his machine has recorded his withdrawal. At commit his will is fulfilled. Section 9 makes the distinction precise, including the case in which the decision is on its way to Bob.

## 3. What if the conditions change?

By [*Swap*, clause 2 of Digital Notes](https://github.com/EShapiro2/GLP/blob/d3145eb1ef001942dcf29978f4a90f788a336369/calculus/digital/Digital-Notes/logic-pragmas.txt#L6-L16), Alice and Bob may jointly swap a coin of one issuer for a coin of another. Call the coins red and blue. Alice and Bob know each other and Alice knows the issuer of the blue coin. Here and below the persons have undertaken the contracts in question.

Alice has a red coin and Bob has a blue coin. Both will the swap. Alice’s machine asks Bob’s for consent and Bob’s replies *Ready*.

While the reply is on its way, Bob pays his only blue coin to Carol. He may do so by *Pay*, clause 3 of the same contract. Bob and Carol know each other and both will the payment. Suppose that, also by *Pay* and with Bob’s consent, Carol pays him the coin back before the reply reaches Alice.

Alice’s machine now receives *Ready*. May Bob’s machine vote *Yes* on the strength of his earlier will?

No. When Bob paid Carol his last blue coin he ceased to will the swap. Having received a blue coin, he may will the swap again. Alice has kept her red coin. If she still wills the swap she need do nothing.

> A person may will an act if its conditions on that person hold. The person continues to will it until they unwill it, the act is taken, or one of its conditions on them ceases to hold. In the last case they automatically unwill the act.

This applies to each person separately. Alice need neither know whether Bob holds a blue coin nor learn that he paid it to Carol. If Bob has yet to will the swap anew when his machine votes, it votes *No*. Had it voted *Yes* before the payment, the payment would have had to await the decision on the swap.

## 4. Guards, voters and recipients

### Must Bob will Alice’s act?

Suppose now that Alice and Bob are friends. By [*Unfriend*, clause 2 of Digital Friendship](https://github.com/EShapiro2/GLP/blob/d3145eb1ef001942dcf29978f4a90f788a336369/calculus/digital/Digital-Friendship/logic-pragmas.txt#L6-L13), Alice may end their friendship. She alone wills the act. Yet the act removes Bob from Alice’s list of friends and Alice from Bob’s. Both machines must vote. Bob’s machine checks the friendship and, if it votes *Yes*, undertakes to remove Alice from his list should the act be taken. It has no occasion to ask Bob whether he wishes to remain Alice’s friend.

The **guards** of an act are the persons who must will it. Its **voters** are the participants whose machines must vote on it. Each guard is a voter. The other participants, if any, are **recipients**. They receive the transaction on commit and apply their part of it.

Which participants must vote? The [voters](https://github.com/EShapiro2/IVMAT/blob/d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d/sections/cvgi.tex#L56-L62) **suffice** if, whenever the guards will the act and its conditions on the voters hold, the voters can agree on an effect, and every effect they can jointly approve is allowed by all the participants. We must also ensure that a recipient can apply its part of the transaction when it arrives.

A voter is **ready** if the conditions of the act on it hold and, if it is a guard, it wills the act. A voter is **free** to vote if it is bound by no vote on a conflicting attempt. It may be ready and busy at the same time.

An initiator of the act that guards it may **propose** it. If the act has no guards, one of its voters is designated to initiate it. The proposer votes, decides the attempt and communicates the decision.

### What if a voter refuses?

By [*Redeem*, clause 2 of Digital Coins](https://github.com/EShapiro2/GLP/blob/d3145eb1ef001942dcf29978f4a90f788a336369/calculus/digital/Digital-Coins/logic-pragmas.txt#L6-L13), Alice may redeem a Bob-coin against a Carol-coin. Alice knows Bob and Carol and holds a Bob-coin. Alice alone guards the act. Alice and Bob vote. On redemption Bob gets his Bob-coin and Alice gets Bob’s Carol-coin. Carol, although the issuer of the latter coin, takes no part in the redemption.

Suppose Alice wills the redemption. Her machine can attempt it at once. If Bob has no Carol-coin when his turn comes, his machine votes *No*. Alice’s machine aborts the attempt. What should Alice do?

Nothing. She still holds the Bob-coin and still wills the redemption. Her machine asks Bob’s to let it know when ready. If Bob has meanwhile acquired a Carol-coin and the other conditions hold, his machine replies *Ready* at once. Otherwise it replies when they hold. On receiving the reply Alice’s machine tries again, provided she still wills the act. Bob need never will it.

A refusal ends an attempt. In itself it causes no one to unwill the act. On a further attempt every voter votes afresh.

## 5. Concurrent acts

Alice may wish to pay Bob a Dave-coin and Carol an Erin-coin. By [*Pay*, clause 3 of Digital Notes](https://github.com/EShapiro2/GLP/blob/d3145eb1ef001942dcf29978f4a90f788a336369/calculus/digital/Digital-Notes/logic-pragmas.txt#L7-L16), she may do both. Suppose the three know one another and the issuers. Alice has the two coins and wills both payments. Bob and Carol each will the payment to them. Must Alice’s machine complete one payment before voting on the other?

The two payments change different balances at Alice. Neither changes a fact the other requires. Her machine may vote *Yes* on both and honour the decisions in either order.

Two attempts [conflict at a voter](https://github.com/EShapiro2/IVMAT/blob/d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d/sections/cvgi.tex#L91-L95) if they are attempts at the same act, or if one may change a fact at the voter that the other may change or tests. A test includes a test of absence and a test made in computing or deriving a condition. Two payments from the same counted balance concern the same fact, even if they are of different amounts.

A machine may be bound concurrently by any number of pairwise non-conflicting votes. It postpones a conflicting vote until it has learnt and applied the decision on the earlier one.

### May the proposer vote first?

Suppose Alice and Bob, still friends, each decide to end their friendship. Alice wills *Unfriend* with Bob and Bob wills *Unfriend* with Alice. These are two acts. Each has one guard, two voters and the same effect.

Let each machine first vote *Yes* on the act it proposes and then ask the other to vote. Alice’s machine has undertaken to end the friendship if her act commits. It cannot undertake to do so twice. Whichever act is taken first, the other requires a friendship that has ended. So Alice’s machine waits. By the same argument Bob’s machine waits. Neither can decide.

What required the proposers to vote first? Nothing. The agents have distinct public keys. Order them by their keys.

> An attempt visits its voters in increasing order of their keys. At each voter conflicting attempts are considered in order of arrival.

Let Alice’s key precede Bob’s. Both attempts go first to Alice’s machine. Suppose Bob’s arrives first. Alice’s machine may vote *Yes* on it and pass it on to Bob’s. Bob’s machine is free to vote. If Bob commits, his will is fulfilled and Alice’s lapses. Had Alice’s attempt arrived first, hers could have gone ahead.

The order of the voters prevents circular waiting. The order of arrival prevents later arrivals from indefinitely overtaking an earlier one. On a further attempt the act takes its turn anew at each voter.

### Are there two acts?

If Alice and Bob each propose to *Befriend* the other, both propose the same act. Each needs the other’s consent. There is no reason to attempt the act twice. We deal with such crossed requests separately.

## 6. Volition-guarded two-phase commit

A request to carry out an act may give rise to several attempts. Each attempt ends in one decision.

### Request consent

A ready proposer sends *Request* to the other guards. Each answers *Ready* once, as soon as ready. It need not be free. Once all have answered, the proposer starts an attempt. With no other guard it starts at once. None of these steps binds any voter.

### Vote

The proposer sends the attempt to the first voter. It votes in its own turn. A message to oneself is a local step.

When the attempt’s turn comes and the voter is free, it votes *Yes* if ready and *No* otherwise.

- On *Yes* the voter binds itself to honour the decision and passes the attempt with the votes so far to the next voter. The last voter sends the votes to the proposer.
- On *No* the voter reports its vote to the proposer. Voting stops. The reason for the refusal stays with the voter.

### Decide

The proposer, while ready, commits on receiving all the affirmative votes and aborts on receiving a refusal. If it ceases to be ready it cancels its request and aborts any current attempt, even if its own turn to vote has yet to come.

The proposer sends the committed transaction to every other participant or the abort to every other voter. Each participant applies a committed transaction once. Each voter releases its vote on applying the decision. An abort leaves the facts unchanged.

If the request continues after a refusal, the proposer sends a *Request* with the abort to the refusing voter alone. That voter, guard or otherwise, answers *Ready* as above, even if already ready when the request arrives. On receiving the answer the proposer starts a fresh attempt under the same request.

### Which request? Which attempt?

An answer to a request may arrive after its cancellation. An abort may arrive before the attempt it aborts. A vote on one attempt may arrive during the next.

A proposer $p$ numbers its requests consecutively and, within each request, numbers its attempts consecutively. Write

- $(p,k)$ for request $k$ of $p$,
- $(p,k,0)$ for its initial exchange of *Request* and *Ready*, and
- $(p,k,a)$, $a>0$, for attempt $a$, its votes and its decision.

The *Request* sent with an abort and the *Ready* in answer to it also bear the number of the aborted attempt. Only the answer to that request can occasion the next attempt.

A voter records an abort even if the attempt has yet to arrive. It removes a waiting copy and ignores a late one. An abort leaves in force the request for a further *Ready*, if any. Cancellation ends the entire request. The proposer informs the holders of a request of its cancellation. They remember it even if the request itself is still on its way. The proposer acts only on votes and replies belonging to the exchange it is awaiting.

### Crossed requests

A machine that knows of a pending request for an act starts no other request for it. It remembers a request it has answered until commit or cancellation, also between attempts.

Alice and Bob may nevertheless each have sent a request for *Befriend* before receiving the other’s. Give precedence to the request with the smaller number and, in case of equality, to that of the proposer with the smaller key. Suppose Alice’s has precedence. She withholds her reply to Bob’s. Bob sets his request aside and answers Alice’s when ready. He keeps his number and his will. Should Alice cancel her request, Bob’s can proceed if still pending.

In general a guard gives precedence to the first pending request it knows of in this order. A later request waits. An attempt already started runs to a decision. A commit closes the requests for that occurrence of the act. The comparison of requests for the same act has no bearing on the order in which attempts at different acts reach a voter.

## 7. An act with alternative effects

So far we have spoken of the effect of an act. Must a person who wills an act know which effect it will have?

Consider the proposed revision of clause 4 of Coins.

> **4. Ask.** Alice may send Bob, whom she knows, a Bob-coin and ask him to name the issuer of each coin he holds and the issuer and maturity date of each bond he holds. If Bob holds an Alice-coin, he sends it to Alice. Otherwise, he returns her Bob-coin with the requested information.

Alice wills *Ask*. She knows Bob and holds a Bob-coin. Does Bob hold an Alice-coin? She need not know. Either way the act can be taken.

If he does, the two coins change hands. If he does not, Alice retains her Bob-coin and learns the information she asked for. Sending the coin and getting it back describe one outcome of the one act. In no intervening state has Alice parted with her coin while Bob still owes her a reply.

Alice alone guards the act. Both machines vote. Alice’s must be able to part with the Bob-coin. Bob’s determines which alternative applies. Having voted *Yes*, it must preserve that choice and, in the second case, the information to be given. Alice gets the answer on commit. If the attempt is aborted and another is made, the choice is made anew.

The condition that Bob holds an Alice-coin **selects an effect**. Its failure does not disable *Ask*. This matters also for liveness. If the act remains enabled it must eventually be taken, even if no one alternative remains enabled throughout. Taking it with any effect then allowed fulfils the will for it.

## 8. The formal construction

Let $\mathcal G$ be a finite set of contracts of the Calculus, including their supercontracts. Fix a finite set $P$ of agents, each with a distinct public key. We define the mapping $\mathcal G\mapsto\mathcal G^P$ for a choice of voters for each act.

### Communicating contracts

An agent $x$ records a message $\mu$ to be sent to $y$ by the atom $x{:}\mathit{send}(\mu,y)$. On delivery this atom is removed and $y$ has the atom $y{:}\mathit{rec}(\mu)$. The message identifies its sender and occurrence. We assume that messages can be authenticated. Processing a received message is a local step of the addressee.

**Definition 1 (Communicating contract).** A well-formed implication of the Calculus is *communicating* if it is of one of the following three kinds.

1. A **local implication** has just one agent apart from those it creates.
2. A **communication** has no guard and is of the form

   $$
   \neg x{:}\mathit{send}(\mu,y),\ y{:}\mathit{rec}(\mu)
   \ \leftarrow\ x{:}\mathit{send}(\mu,y).
   $$

3. A **meeting** is an introductory implication of two persons or an augmentation of it with the same two persons. An introduction allows a person to come to record another in their presence. Both guard the meeting. In $\mathcal G^P$ we use

   $$
   x{:}\mathit{met}(y)\ \leftarrow\
   x{:}\mathit{person},\ y{:}\mathit{person}
   \quad\text{guarded by }x,y.
   $$

A *communicating contract* has only communicating implications. Thus, apart from meeting in person, two agents already in existence communicate by sending and receiving messages.

### Acts and their effects

**Definition 2 (Act).** An act $g$ is given by the contract, the name of the act and the values of its arguments, up to the symmetries of the act. In particular, interchanging Alice and Bob in *Befriend* gives the same act. Interchanging them in *Unfriend* changes the act.

An act may have several alternatives. Each has the same participants $P_g$, guards $Q_g$ and voters $V_g$, where

$$
Q_g\subseteq V_g\subseteq P_g\subseteq P,\qquad V_g\ne\varnothing .
$$

An effect $h$ specifies the transaction of an alternative in full, including any information to be supplied. Write $c=(c_x)_{x\in P}$ for a configuration and $c\oplus h$ for the result of applying $h$.

Let $H_x(g,s)$ be the set of effects of $g$ allowed by its conditions on $x$ in local state $s$. The conditions include those on the person, participation, undertaking and creation required by the Calculus. In testing a defined predicate we use its definition over the local facts. An agent constrains an effect only by the conditions on that agent. Put

$$
B_x(g,s)\ \Longleftrightarrow\ H_x(g,s)\ne\varnothing,
\qquad H_S(g,c)=\bigcap_{x\in S}H_x(g,c_x).
$$

Thus $B_x$ says that some alternative is locally possible. Nonempty local sets need not have a common member.

**Definition 3 (State and transition).** A state is a pair $(c,W)$ with $W$ a set of pairs $(x,g)$ such that $x\in Q_g$ and $B_x(g,c_x)$ holds. Write $W_x=\{g:(x,g)\in W\}$. An eligible person may will $g$ by adding such a pair to $W$, and unwill it by removing the pair.

The act $g$ may be taken with effect $h$ if and only if

$$
g\in W_x\quad\text{for each }x\in Q_g,
\qquad h\in H_{P_g}(g,c).
$$

It is *enabled* if it may be taken with some effect. Taking it gives the state

$$
c'=c\oplus h,\qquad
W'=\{(x,f)\in W:f\ne g\ \land\ B_x(f,c'_x)\}.
$$

In particular the volitions fulfilled by an act are determined by the act, whichever effect is chosen. At $x$ write $u$ for the local update of this occurrence, $g_u$ for its act and $us$ for the resulting facts. Its action on facts and wills is

$$
T_u(s,L)=\bigl(us,\ \{f\in L:f\ne g_u\ \land\ B_x(f,us)\}\bigr). \tag{1}
$$

The same formula will serve for applying a transaction at a machine and for interpreting a transaction on its way to that machine.

### The choice of voters

All guards vote. So does each agent at which any effect may remove an atom or change a functional or counted predicate. If the act creates an agent, all participants vote. For an act without guards the voters include a designated initiator and a participant at which the act necessarily changes the state. Each participant outside $V_g$ is a recipient.

**Definition 4 (Sufficient voters).** The voters *suffice* if in each reachable state in which all the guards will $g$ and $B_x(g,c_x)$ holds at each voter,

$$
\varnothing\ne H_{V_g}(g,c)=H_{P_g}(g,c). \tag{V}
$$

Nonemptiness says that the voters can agree. As $V_g\subseteq P_g$, equality requires precisely that no recipient rule out an effect allowed jointly by the voters. For an act with one possible effect this is the [usual sufficiency condition](https://github.com/EShapiro2/IVMAT/blob/d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d/sections/cvgi-correct.tex#L75-L77).

We require the votes to determine a common effect whenever there is one and allow only such an effect to be committed. The sets $H_x$ specify the meaning of a vote. There is no requirement to enumerate or transmit them. For completeness, each legal effect must be obtainable in an attempt made in isolation.

**Deliveries.** At each $x$ designate a set $\Delta_x$ of [deliveries](https://github.com/EShapiro2/IVMAT/blob/d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d/sections/cvgi-correct.tex#L67-L73), ground primitive atoms of predicates that are neither functional nor counted. A transaction at a recipient only adds deliveries. No transaction removes a delivery. Adding one to a local state preserves each true voter condition and leaves unchanged the truth of each computable or defined literal of such a condition. For several effects the protection requirement below applies also to the choice of effect.

### Conflict and change of order

Include among the facts tested by an act at $x$ all those on which its local conditions or selection of effect depend, also through a negative literal or a computable or defined predicate. Include among the facts changed by it all those it may change by any alternative. Treat a functional value or a count with its given arguments as one fact.

Two attempts conflict at $x$ if they are of the same act or if either may change at $x$ a fact tested or changed there by the other. We require the following of the contracts and the choice of voters.

- **Protection.** From a vote of *Yes* until application of the decision, every other update already due or allowed to intervene at the voter preserves the set of effects supported by the vote. In particular it preserves the local condition. For a single effect it suffices to protect that condition and the ability to apply the effect.
- **Exchange.** Consider two local updates $u,v$ whose order of application may differ from their order of commitment. These include updates of non-conflicting attempts and deliveries that may pass another update. In each state $s$ in which we exchange them, both orders are defined, both preserve well-formedness and $v(us)=u(vs)$. Further, for each act $f$ on which $x$ votes, write $B(s)=B_x(f,s)$. Require

$$
 B(s)\land B(v(us))\quad\Longrightarrow\quad
 \bigl(B(us)\ \Longleftrightarrow\ B(vs)\bigr). \tag{E}
$$

These requirements apply also at the intermediate states of successive exchanges. Thus, if the condition holds before both updates and after both, whether it fails in between is independent of their order. Equality of the final facts alone would say nothing about a will lost on the way.

### From the implications of $\mathcal G$ to those of $\mathcal G^P$

We give the construction by rule schemas. Use a separate copy of the contract predicates, writing $\mathit{undertook}(T)$ for the copy of $\mathit{undertake}(T)$, so as to distinguish undertaking a contract of $\mathcal G$ from undertaking $\mathcal G^P$. Add the predicates for meetings, messages and the local records below.

For each implication instantiate a variable ranging over contracts by each permitted contract. Consider each permitted identification of roles with one agent. Combine the conditions and effects at that agent and include it among the voters if any of its roles votes. Group the alternatives of an act before generating its protocol rules. Generate the proposer rules for each initiator that guards the act, or for the designated initiator if there are no guards. The order of the voters is computed from their keys.

For instance, let $g$ be Alice’s act of unfriending Bob. There is one proposer, Alice, and there are two voters. At Alice the friendship test is that her friends include Bob. At Bob it is that his friends include Alice. Each machine also checks the conditions on its person. Only Alice’s machine tests whether its person wills $g$. The two local updates remove Bob and Alice from the respective lists. For Bob’s act of unfriending Alice, Bob proposes and only his machine tests for his will. The order of the voters is the same.

A machine $x$ records its facts $s_x$, the set $L_x$ of acts its person wills, its requests and replies, the visits awaiting a vote in order of arrival, its binding votes and the requests and attempts it has closed. In these rules

$$
 R_x(g)\ \Longleftrightarrow\
 B_x(g,s_x)\land (x\notin Q_g\ \lor\ g\in L_x).
$$

Write $\mathit{first}_x(e)$ if visit $e$ is waiting and no earlier conflicting visit is waiting at $x$, and $\mathit{free}_x(g)$ if no outstanding affirmative vote there conflicts with the visit. Both are local tests. So is precedence among requests already known to $x$.

Each row below gives local implications. The middle column gives their conditions and the last the resulting changes. A send adds the corresponding outgoing atom. A rule using a received message consumes it. Only a communication puts a message at another machine. Where a row gives alternatives, each has its own implication.

| Step at $x$ | Local conditions | Local changes |
| --- | --- | --- |
| Will, unwill | $x$ is an eligible guard. To will $g$, require $B_x(g,s_x)$. | Add $g$ to $L_x$ or remove it, respectively. |
| Request | $x$ may propose $g$, $R_x(g)$ and no known request for $g$ is pending. | Open a fresh request. Send it to each other guard. |
| Receive request | An initial request arrives, or one with an abort following a refusal. | Record the reply due, subject to the closing and precedence rules of Section 6. |
| Consent | A reply is due, the request has precedence and $R_x(g)$. | Send *Ready* once and mark the exchange answered. |
| Attempt | $x$ proposes $g$, is ready and has all replies due for the initial attempt or the one reply due for a retry. Its request has precedence and no attempt is current. | Consume these replies, open a fresh attempt and send it to the first voter. |
| Receive visit | An open attempt arrives for a vote. | Enter it at the end of the local order. |
| Vote | $\mathit{first}_x(e)$ and $\mathit{free}_x(g)$. | Remove the visit. If $R_x(g)$, bind the vote and pass the affirmative votes to the next voter or, if last, to the proposer. Otherwise send *No* to the proposer. |
| Decide | $x$ is the ready proposer of the current attempt and has all the affirmative votes or a refusal. | On all *Yes*, choose the agreed effect and send the commit to the other participants. On *No*, send the abort to the other voters and request a reply from the refusing voter. Apply the decision at $x$. |
| Cancel | The proposer loses readiness for its request. | Close the request, notify its holders, abort any current attempt and release its own vote. |
| Apply | A decision arrives. | On commit apply (1). On either decision close the attempt, release its vote and remove its waiting visit, if any. Close the requests for a committed occurrence. |

A matching reply or vote is added to the corresponding record. Each voter votes at most once on an attempt. Its proposer alone decides it, at most once. A cancellation closes the request and removes any reply due. An abort accompanied by a request closes the attempt and records the new reply due. The same changes are made locally if the addressee is the sender. All these rules use the identifiers of Section 6. A late message for a closed exchange is discarded. Losing readiness entails cancellation in the step that loses it. In particular a proposer withdrawing after voting *Yes* on its own attempt decides to abort it then and there.

Include the communication and meeting implications above. For creation the designated initiating guard starts the new machine once, when first willing the act. Record its maker and the fact that it has been started. Its participation in $\mathcal G^P$ precedes its creation in $\mathcal G$. Only commitment of the creating act gives it the corresponding contract facts.

We require that the local tests and changes just specified be realisable by the implications of the Calculus. In particular the initiator must be able to obtain the arguments of the act and address its voters, the votes must convey enough to determine an effect, and the proposer must be able to reach all the participants concerned. The recording of a will, its expiry by (1) and the closing of a request must have the indicated local semantics. If several local steps implement one such change, their intermediate states require an interpretation too.

### Correct runs

Use [weak fairness](https://github.com/EShapiro2/IVMAT/blob/d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d/sections/cvgi.tex#L194-L198). No suffix of a correct run has an operation enabled throughout it and never performed in it. The last state of a finite run is a suffix.

In $\mathcal G$ the operation is taking an act, with any of its allowed effects. In $\mathcal G^P$ it is an operation at a particular agent, on a particular act, request, exchange, attempt or message, as appropriate. In particular the two answers to a vote on one attempt constitute one operation. So do the alternative decisions on it. A voter cannot put off voting indefinitely on the grounds that its answer keeps changing.

This applies to initiation, answering, starting or retrying an attempt, voting, deciding, delivering each message and processing it, including a cancellation or decision. No fairness condition requires a person to will an act. If giving up an act is allowed independently of a change of readiness, each act may be given up only finitely often.

## 9. The interpretation and the implementation theorem

### When is an act taken?

At the decision to commit. At that instant the transaction takes effect at all its participants, including those who have yet to hear of the decision. Similarly, a person who has willed an act and whose machine is bound by an affirmative vote cannot undo that vote by withdrawing.

For each agent $x$ we have its local facts $s_x$ and recorded wills $L_x$. Let

- $Y_x$ be the set of acts guarded by $x$ for which it has an outstanding vote of *Yes*, and
- $D_x$ be the committed occurrences whose updates at $x$ have yet to be applied there.

An occurrence belongs to $D_x$ also while the decision is in transit. Distinct occurrences of the same act are counted separately. Write $T_D$ for application of (1) once for each occurrence in $D$.

**Definition 5 (Interpretation).** The component at $x$ of the interpretation $\sigma$ is

$$
\boxed{\displaystyle (c_x,W_x)=\sigma_x=T_{D_x}(s_x,L_x\cup Y_x).} \tag{2}
$$

First include the wills by which $x$ is still bound. Then apply the transactions already committed. This gives the facts and effective wills of $x$. It defines a function of the state of the communicating contract. No machine need know the messages on their way to it.

The interpretation of a run is the sequence of the interpretations of its states with consecutive repetitions omitted.

### The theorem

**Theorem (Implementation by VG2PC).** Let the voters suffice. Assume the conditions on the compilation, deliveries, protection and exchange of Section 8, and that the initial states correspond. In particular, the interpretation preserves eligibility to will an act and the local rules implement the decisions and message matching of Section 6. Then the following hold.

1. **Safety.** Each run of $\mathcal G^P$ induces a run of $\mathcal G$.
2. **Termination of attempts.** In a correct run with no stopped agent each attempt is decided and each of its binding votes is released.
3. **Liveness.** Each such correct run induces a correct run of $\mathcal G$.
4. **Rest.** If, in addition, only finitely many acts can be initiated from fixed finite facts and fixed recorded wills, a correct run with finitely many expressions of will and commits is finite.
5. **Completeness.** Under the same finiteness assumption, each correct run of $\mathcal G$ can be realised by a correct run of $\mathcal G^P$ with the same acts and effects in the same order.

For progress we assume eventual delivery and processing as in Section 8. Each enabled act must have an eligible initiator able to start it when the local conditions and required wills persist. Rest assumes also that there is no independent source of infinitely many steps. For completeness assume that the requisite meetings, undertakings, creation and communication can be realised, and that an isolated attempt can select any prescribed legal effect. Safety requires no fairness.

We prove the assertions in order.

### Safety

**Lemma 1 (Exchange).** Two updates that may change order as in Section 8 commute on facts and wills.

**Proof.** They commute on facts by hypothesis. Consider an act $f$ initially willed at $x$. If either update takes $f$, or if its final condition fails, both orders remove it. Otherwise its condition holds initially and finally, and its will survives just when the condition holds after the first update. By (E) it holds after one of the two updates alone if and only if it holds after the other alone. Hence $T_vT_u=T_uT_v$. $\square$

For this argument (E) is needed only at guards. We shall use it at all voters for liveness.

**Lemma 2 (Safety).** The interpretation is well defined. Each protocol step either leaves it unchanged or induces one step of $\mathcal G$.

**Proof.** A voter that has yet to apply a commit is still bound by its vote. Two transactions due at a common voter therefore do not conflict there. If either transaction is due at a recipient, the delivery and exchange conditions apply. Hence by Lemma 1 we can take the updates in (2) in any order.

Initially there are no outstanding votes or transactions. Induct on the steps of the run.

**Will and withdrawal.** Adding or removing $g$ at $x$ changes at most its membership in $W_x$, since each pending update merely filters the set of wills. A will that survives the filtering satisfies its condition in $c_x$. A withdrawal covered by $Y_x$ leaves the effective will in force.

**Requests, messages and votes.** A request, a reply, a visit and a refusal leave (2) unchanged. A guard votes *Yes* only while $g\in L_x$, so adding $g$ to $Y_x$ leaves the union unchanged. Delivery of a decision leaves its transaction due until applied. Meetings and the starting of machines change only the auxiliary records, apart from any accompanying expression of will.

**Abort.** Aborting changes no contract fact. When a voter releases its vote, removal of $g$ from $Y_x$ may give effect to a withdrawal. If the person still wills $g$, it remains in $L_x$. The proposer’s own cancellation and release have the same effect.

**Commit.** At the decision each voter is bound by its *Yes*. Protection ensures that the selected effect is still supported in the interpreted facts, including the effects of earlier commits on their way to the voter. Each guard’s will is in $L_x\cup Y_x$. No transaction due there could have taken the same act or made its protected condition fail. Hence each guard effectively wills the act. By (V) its selected effect is legal at all participants.

The decision adds the transaction to each $D_x$ concerned, except where applied at once. Put this transaction last in (2). We have exactly the change prescribed by Definition 3. Applying it at once at the proposer gives the same result by Lemma 1.

**Application of a commit.** Put its update first in (2). Applying it at $x$ and removing it from $D_x$ now leaves (2) unchanged. Formula (1) consumes its own guards’ wills and protection preserves the other binding votes. This completes the induction. $\square$

Taking a guarded act removes the wills of its guards. Taking an act without guards changes the facts by the requirement of the Calculus on such an act. Thus omitting repetitions loses no commit.

### Termination of an attempt

**Proposition 1.** Each attempt is decided and every voter bound by it is released.

**Proof.** Number the visits at each voter in order of arrival. Give visit $i$ at $x$ the rank

$$
\bigl(\#\{y\in P:\operatorname{key}(y)>\operatorname{key}(x)\},\ i\bigr)
$$

in lexicographic order. A visit earlier at the same voter has smaller rank. So does any visit at a voter with a larger key.

Induct on the rank of a visit. It can be held up at $x$ only by earlier conflicting visits, including those for which $x$ has already voted *Yes*. There are finitely many. By induction they end and release their votes. No later conflicting visit can pass this one. Unless closed meanwhile, the visit is now continuously entitled to a vote. By fairness it gets one, even if the answer alternates between *Yes* and *No*.

A refusal or a last affirmative vote reaches the proposer, who decides. Any other affirmative vote sends the attempt to a voter with a larger key. That visit has smaller rank, so induction applies. If the proposer cancels at any stage, its abort closes the attempt also at a voter the attempt has yet to reach. Each decision reaches the voters and is applied. This proves the assertion for every visit and hence for the attempt, starting with its first visit. $\square$

### Liveness of an act

Termination of each attempt by itself allows an act to be attempted and refused indefinitely. We first relate what the voters see to the state in which the act is enabled.

**Lemma 3 (Local conditions).** If $g$ remains enabled in the interpreted run, then eventually $B_x(g,s_x)$ holds continuously at each voter $x$ of $g$, also while it is busy.

**Proof.** Fix a state from which $g$ remains enabled, and a voter $x$. Wait until $x$ has applied the finitely many transactions already due there in that state. Consider any later state.

Starting with the interpreted facts at the fixed state, list the updates committed at $x$ since then, in commit order. The condition holds initially and after every prefix of the list, by enablement of $g$.

Move the updates already applied to the front, keeping their relative order. Each exchange moves an applied update across an earlier one still due. These can change order, since the later one was applied with the earlier one still due. The endpoints of the exchange are unchanged. By (E) the condition still holds in between.

At the end of the resulting applied prefix we have the actual local facts. Indeed, any differences between the order there and the order of local application, including application of updates due at the fixed state, are exchanges of commuting updates. Hence $B_x(g,s_x)$ holds. The argument applies at every later state and there are finitely many voters. $\square$

**Proposition 2.** An act that remains enabled is taken.

**Proof.** Suppose, to the contrary, that $g$ remains enabled on a suffix and is never taken on it.

**Eventually no voter refuses.** By Lemma 3 all local conditions eventually hold continuously. At its turn to vote a guard is free. Hence it has no outstanding *Yes* for $g$. As $g\in W_x$, (2) implies $g\in L_x$. So every vote from then on is *Yes*. Wait for earlier attempts to end by Proposition 1 and pass the last occasion, if any, on which $g$ is given up.

**Only finitely many further attempts can start.** By Proposition 1 each must end. By supposition none commits. With no refusal or failure of a local condition, the proposer must have withdrawn. Had it already voted *Yes* on this attempt, aborting and releasing its vote on withdrawal would leave it unwilling and unbound. This contradicts continuous enablement. Hence it aborts before its turn. Only voters with keys smaller than its own can have become bound on that attempt. A late visit cannot pass the proposer after it has closed the attempt.

Suppose there are infinitely many attempts. Of the proposers making infinitely many, take the one with largest key, say $p$. Wait until the last attempts by all other proposers making only finitely many have ended and their votes have been released. Each remaining attempt aborts before reaching the vote of a proposer whose key is at most that of $p$. Hence none can bind $p$. A withdrawal by $p$ would now disable $g$. Its next attempt must therefore commit, a contradiction.

**Yet another attempt must start.** After the last attempt and the release of all its votes, each guard effectively wills $g$ and is unbound for $g$. Hence each has $g$ in its local record. Readiness now persists. Process any outstanding cancellations. If there is no request, an eligible initiator will make one by fairness. There is at most one pending request per proposer. A request set aside retains its number, and no request is now lost by withdrawal or failure of a condition. Thus a first request in the order of Section 6 persists.

Every answer still due to that request is in transit or continuously enabled until sent. This holds also of the answer of a voter that earlier refused, even if it is no guard. The answers arrive. Starting an attempt requires no voter to be free and is now continuously enabled. Hence another attempt starts, a contradiction. $\square$

By Lemma 2 the interpreted run is a run. An act continuously enabled in a suffix of it is continuously enabled in the corresponding protocol suffix, including all omitted repetitions. Proposition 2 applies also if the interpreted suffix consists of a last state repeated indefinitely. Hence the interpreted run is correct.

### Rest

**Proposition 3.** Under the finiteness assumptions of the theorem, a correct run with finitely many expressions of will and commits is finite.

**Proof.** Each withdrawal consumes a recorded will. Each commit has finitely many applications. After the last such changes, the local facts and recorded wills are fixed. So is readiness. There are only finitely many initiable acts. Pass also the last giving up of any of them.

A fresh request can no longer be lost through loss of readiness. There is at most one per act and proposer, and a waiting duplicate keeps its place. There are therefore only finitely many requests. On a fresh refusal the refusing voter stays unready, so no retry can be occasioned by that refusal. An old reply can occasion at most one retry. Hence there are only finitely many attempts. Each ends by Proposition 1. Each exchange takes finitely many steps. A machine awaiting a reply takes no step merely to wait. $\square$

### Completeness

**Proposition 4.** Each correct run of $\mathcal G$ can be realised by a correct run of $\mathcal G^P$ taking the same acts in the same order and with the same effects.

**Proof.** Reproduce the acts of the given run one by one. We are free to choose when people will and unwill them. Call a protocol state *quiet* if there is no message awaiting delivery or processing, no current attempt, no binding vote and no recorded will. A request for an act without guards may be waiting for a voter that refused it.

Start with the corresponding initial facts and make the required preliminary undertakings. Between successive acts return to a quiet state with the prescribed facts.

**Taking the next act.** Arrange the required meetings and let just its guards will it. Each may do so, since the prescribed effect is legal in these facts. Start the request or use the one already pending. Obtain the replies. In isolation all voters vote *Yes*. Choose the prescribed effect, commit and apply it everywhere. Cancel requests whose proposers have lost readiness and process the cancellations. After processing the decision the facts are as prescribed and the state is quiet again.

**Attending to other acts.** The proposer of an act without guards may be ready although the act is disabled. At each quiet state attend to each such disabled act for which a request is pending or can be made. There are finitely many. If the proposer is unready, clear its request. If a request is awaiting an unready voter, leave it waiting. Otherwise obtain any reply due and attempt the act. By (V) some voter is unready, for otherwise the act would be enabled. The first such voter refuses. Process the abort and leave the request waiting for that voter. No fact has changed. This takes finitely many steps.

**Fairness.** In an infinite sequence of rounds, any operation continuously enabled from some point on must remain enabled through the intervening quiet states. No vote, decision, message or request for a guarded act does so. For an act without guards, at a quiet state at which the act is disabled we have just provided for each operation due, or left the request waiting with the reply disabled. If the act is enabled at every sufficiently late quiet state, it is continuously enabled in the given run, as the intervening changes of will cannot affect it. Correctness of that run gives it a round.

If the given run takes finitely many acts, including none, no act without guards can be enabled in the final facts. Attend once more to the disabled acts as above. No protocol operation subject to fairness remains enabled. This gives a correct run also in this case. $\square$

### Are sufficient voters necessary?

Suppose in a reachable state all the guards will $g$ and the voters jointly allow an effect that a recipient forbids. Reproduce the finite prefix leading to these facts in isolation, as in the proof of Proposition 4. Let the guards will $g$. If an initiator can start the act and the voters can select that effect, they can commit an illegal transaction. Thus every effect selectable in this way must be legal for all participants. For a single effect this gives the necessity of sufficiency.

With alternatives there is a further question. The voters might each allow some effect and have no effect in common. This invalidates the inference that affirmative votes can lead to a decision to commit. By itself it exhibits no illegal commit.

## 10. Stopped agents and limitations

Suppose a voter has voted *Yes* and the proposer stops. The voter cannot infer from silence whether the proposer has committed. It may have to wait indefinitely. If instead a voter stops before voting, the proposer may wait indefinitely for its vote.

Safety still holds. In particular, if the proposer committed before stopping, the interpretation includes the transaction also at a participant that has yet to receive it. If it stopped before committing, an affirmative vote alone has changed no contract fact.

A machine awaiting a decision can continue to vote on non-conflicting acts. Which acts are assured of progress? Take a collection of acts whose proposers and voters continue to take steps. Include every competing attempt on which a visit in the collection may have to wait, and repeat this requirement at the voters of those attempts. Suppose the resulting collection still has only live proposers and voters, all the messages and updates needed there are eventually delivered and applied, and the fairness and other hypotheses of the theorem hold there. The induction on visits and the proof of Lemma 3 then apply within the collection. Each of its continuously enabled acts is taken. The more general [result on stopped agents](https://github.com/EShapiro2/IVMAT/blob/d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d/sections/cvgi-correct.tex#L138-L157) remains open for this protocol.

There is a further limit to what the interpretation asserts. Suppose Alice commits *Unfriend* before Bob hears of it. His machine still records their friendship. It may record his will to unfriend Alice. In (2) the outstanding transaction removes the friendship and with it Bob’s newly recorded will. His machine cannot vote on the conflicting attempt before applying Alice’s decision. Thus the induced run is legal although Bob’s local expression of will never appears in it.

The implementation theorem concerns the acts taken, their effects and the effective wills in the interpreted states. It leaves open the stronger requirement that every local acknowledgement of a person’s will be visible in the run of the contract.

---

## Working notes on the revision

### Scope and checks

The [manuscript’s termination proof](https://github.com/EShapiro2/IVMAT/blob/d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d/sections/cvgi-correct.tex#L168-L174) reasons about older requests. Proposition 1 orders visits instead. The manuscript’s [readiness argument](https://github.com/EShapiro2/IVMAT/blob/d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d/sections/cvgi-correct.tex#L208-L212) gives eventual readiness when free. Lemma 3 uses (E) to obtain continuous truth of the machine condition, including when busy. The arguments for [rest](https://github.com/EShapiro2/IVMAT/blob/d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d/sections/cvgi-correct.tex#L235-L246) and [completeness](https://github.com/EShapiro2/IVMAT/blob/d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d/sections/cvgi-correct.tex#L256-L297) use the revised retry rule.

The local checks of (1) and (2) used the Digital Friendship 2 and Digital Notes 3 rules in the [contract snapshot](https://github.com/EShapiro2/GLP/tree/d3145eb1ef001942dcf29978f4a90f788a336369/calculus/digital) and the local generated schemas used in the earlier [GLP checks](https://github.com/EShapiro2/GLP/tree/9aed10e7c08ca3b04951eca72a27e86ecc5368fc). The friendship check compared the interpreted states with and without Bob’s late will. They agreed. In the payment case, all parties know one another and have made the required undertakings. Alice pays Bob one Dave-coin and Carol one Erin-coin. Alice and the respective recipients will these payments. Alice and Carol also will a further payment of one Dave-coin to Carol. Starting with one or two coins of each issuer gives four cases. Both orders produced the same facts and wills in all four. When Alice had only one Dave-coin, her will for the further payment lapsed while Carol’s persisted.

These are checks of local transformations using a separate model. The proofs in Section 9 have yet to be formalised in Lean. The map in Section 8 specifies the local rules. A verification of their expansion into implications of the Calculus and of their implementation in GLP is outstanding. The compiler still needs to justify protection of the supported effects, reordering including delayed deliveries, the representation of pending and closed requests, routing, grounding and choice of effect. The more general stopped-agent statement remains open.

### From the manuscript to this draft

The base text is [IVMAT at d15bfcf](https://github.com/EShapiro2/IVMAT/tree/d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d). For the opening examples see the abstract contracts [Friendship](https://github.com/EShapiro2/GLP/blob/d3145eb1ef001942dcf29978f4a90f788a336369/calculus/abstract/Friendship/logic-pragmas.txt#L5-L13) and [Notes](https://github.com/EShapiro2/GLP/blob/d3145eb1ef001942dcf29978f4a90f788a336369/calculus/abstract/Notes/logic-pragmas.txt#L5-L13), and the [manuscript’s *Unfriend* rule](https://github.com/EShapiro2/IVMAT/blob/d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d/sections/cvgi.tex#L224). The theorem of Section 9 concerns the revised protocol of Section 6.

- **Act identity.** The act $g$ specifies the contract, the act name and its arguments. It stays the same across alternatives and retries. Use $g$ in place of the [implication and tuple](https://github.com/EShapiro2/IVMAT/blob/d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d/sections/cvgi.tex#L36-L42). The selected effect belongs to the attempt and its decision. Exchanging Alice and Bob in *Befriend* gives the same act. Exchanging them in *Unfriend* changes the guard. See [Audit PR #424](https://github.com/udi-shapiro/Grassroots-Audit/pull/424).
- **Consent.** In *Swap* of Section 3, if Alice knows Carol, she can pay her red coin to Carol with Carol’s consent under Notes:3 while awaiting Bob’s decision. If Alice’s machine voted first without asking, it could reserve the coin until the attempt ends even though Bob has yet to decide. A nonbinding request may be withdrawn in transit. The recipient cannot safely decide the act solely on its receipt. A binding reply would have to obey the ordinary rules for a vote on the winning attempt.
- **Voting.** Voting in public-key order replaces [wound-wait](https://github.com/EShapiro2/IVMAT/blob/d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d/sections/cvgi.tex#L113-L117). The cost is sequential voting. The [test for conflict](https://github.com/EShapiro2/IVMAT/blob/d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d/sections/cvgi.tex#L91-L95) includes changes to a required or forbidden atom and dependencies of computable or derived predicates.
- **Refusal.** Section 6 replaces the [manuscript’s abort rule](https://github.com/EShapiro2/IVMAT/blob/d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d/sections/cvgi.tex#L110-L118). A conflict alone never causes an abort. One *No* covers a failed condition and a missing will. There is no *unchanged* marker. The rule that a proposer cancels on losing readiness applies also to a withdrawal before its own turn to vote.
- **Crossed requests.** The comparison uses the [manuscript’s order](https://github.com/EShapiro2/IVMAT/blob/d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d/sections/cvgi.tex#L37) and retains its [restriction on starting requests](https://github.com/EShapiro2/IVMAT/blob/d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d/sections/cvgi.tex#L110). Consider [Digital Acquaintance:1, *Acquaint*](https://github.com/EShapiro2/GLP/blob/d3145eb1ef001942dcf29978f4a90f788a336369/calculus/digital/Digital-Acquaintance/logic-pragmas.txt#L4). Alice and Bob have met, both record the meeting, and each wills the act. Each sends a request before receiving the other’s. Without a rule for duplicates, each could reply *Ready* and both could try to initiate the same act. Ordering the votes alone does not identify duplicates.
- **Voters and recipients.** The original [structural requirements](https://github.com/EShapiro2/IVMAT/blob/d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d/sections/cvgi.tex#L56-L62) still matter. For instance, a participant whose state loses a fact or changes a functional or counted predicate must vote. With creation, all participants vote. The [sufficiency test](https://github.com/EShapiro2/IVMAT/blob/d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d/sections/cvgi-correct.tex#L67-L79) and the delivery conditions must hold for the chosen voters and recipients.

### The revised Coins clause in Section 7

The revised rule replaces the separate issuer-discovery steps of [Coins:4](https://github.com/EShapiro2/GLP/blob/d3145eb1ef001942dcf29978f4a90f788a336369/calculus/abstract/Coins/contract.txt#L8) and [Bonds:2](https://github.com/EShapiro2/GLP/blob/d3145eb1ef001942dcf29978f4a90f788a336369/calculus/abstract/Bonds/contract.txt#L6). It adds no request with a bond. After redeeming a mature Bob-bond for a Bob-coin, Alice may use Coins:4.

Here the two alternatives are exhaustive and mutually exclusive. We leave open whether two alternatives with different effects may be enabled together. See [Audit #428](https://github.com/udi-shapiro/Grassroots-Audit/issues/428). A common effect alone never identifies two acts. In particular, the two directions of *Unfriend* still have different guards.

This changes the [Calculus definition of an act](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/3fb892387831da04645851c2a3af96352de398a2/sections/01b-contract-object.tex#L78-L80). The idea comes from [VMAT’s equivalence of machine transactions](https://github.com/EShapiro2/Grassroots-atomic-transactions/blob/9a2957b17cc368a33ea11cd37ab687bf7ac1e851/sections/transition-systems.tex#L22-L25). We also considered adding conditional heads. Grouping ordinary implications suffices to describe the choice between these outcomes at the level of act identity. It remains to show how to represent the full issuer and maturity information in one effect and communicate the decision without disclosing the answer before commit.

The contract act *Ask* and the protocol step *Request* have different purposes. A *Request* asks a voter to report when it is ready.

### Other cases of contention

The two directions of *Unfriend* have a counterpart in [Digital Groups:3, *Remove* and *Leave*](https://github.com/EShapiro2/GLP/blob/d3145eb1ef001942dcf29978f4a90f788a336369/calculus/digital/Digital-Groups/logic-pragmas.txt#L7-L17). Alice leads the group and Bob is a listed member. Alice wills removing Bob and Bob wills leaving. Either act removes the listing at Alice and the membership at Bob. If Bob leaves, Alice loses the listing required to remove him. If Alice removes him, Bob loses the membership required to leave. The first commit fulfils one volition and causes the other to lapse.

#### Two payments

Under [Digital Notes:3, *Pay*](https://github.com/EShapiro2/GLP/blob/d3145eb1ef001942dcf29978f4a90f788a336369/calculus/digital/Digital-Notes/logic-pragmas.txt#L7-L16), Alice and Bob know each other and Carol, have undertaken the required contracts and each hold three Carol-coins. Both will both payments. Alice is to pay Bob one Carol-coin and Bob is to pay Alice two. Each payer proposes the payment they are to make.

Let Alice’s key be smaller. Both attempts first reach Alice’s machine. Suppose Alice’s payment reaches it first. Under the [conflict rule for counted predicates](https://github.com/EShapiro2/IVMAT/blob/d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d/sections/cvgi.tex#L91-L95), her machine can vote *Yes* on her payment and must defer its vote on Bob’s. Bob’s machine can vote *Yes* on Alice’s payment. After it commits, Alice and Bob hold two and four Carol-coins respectively. Bob’s payment can now go ahead if both still will it. After both payments they hold four and two. Neither attempt needs to be aborted for contention.

#### Do we still need to reserve the balance?

**A relaxation considered and set aside.** Reserving only the amount to be paid and allowing a concurrent credit would remove the particular wait in *Pay* above. But consider the expiry of a third volition.

Let Alice also know Dave and will payment of three Carol-coins to him under the same rule. Dave has yet to consent. Bob’s payment to Alice commits first. Alice commits her payment to Bob before learning of Bob’s commit. In commit order Alice holds three, five and four coins. Her machine sees three, two and four. If it expires her will to pay Dave on seeing two, it has lost a volition whose condition held throughout in commit order. This is a counterexample to combining unrestricted overlapping credits with purely local expiry under the present interpretation. The original conflict test prevents the schedule.

#### Three competing swaps

In [Digital Notes:2, *Swap*](https://github.com/EShapiro2/GLP/blob/d3145eb1ef001942dcf29978f4a90f788a336369/calculus/digital/Digital-Notes/logic-pragmas.txt#L6), Alice, Bob and Carol each hold one coin, respectively of Dave, Erin and Frank. Assume all the required acquaintances and undertakings. Each proposes to exchange their coin with the next person’s, with Carol proposing to Alice. Each wills both swaps involving them. Suppose all *Ready* replies have arrived and the keys are in the order Alice, Bob, Carol.

The Alice–Bob and Carol–Alice attempts both start at Alice’s machine. The Bob–Carol attempt starts at Bob’s. Carol’s machine is last in both its swaps. Even if Alice’s machine has agreed to the swap with Bob and Bob’s to the swap with Carol, Carol’s machine is free to vote on the latter. Carol’s request to Alice has reserved nothing at Carol.

**Limited check.** A separate model used the generated voter sets and conflict tests for seven cases in the contract inventory. These were *Introduce*, *Unfriend*, *Distrust friend*, *Remove* against *Leave*, *Pay*, two *Swap* attempts and the three swaps above. With conditions and wills held true, I varied voter key orders and the interleaving of arrivals and votes up to the first complete set of votes. In 1,158 states counted separately by case and key order, there was no blocked terminal state and no pair of conflicting approvals. This checks ordered voting in a small model. It omits refusals, withdrawals, later decisions and retries. The paper, Lean and GLP remain unchanged.

### Contract checks and outstanding work

#### A test of the reordering assumption at a voter

The [version of Digital Bonds:2 checked here](https://github.com/EShapiro2/GLP/blob/d3145eb1ef001942dcf29978f4a90f788a336369/calculus/digital/Digital-Bonds/logic-pragmas.txt#L6-L9) tests whether Alice holds a Bob-bond of any maturity. In the generated schemas, [Digital Notes:3](https://github.com/EShapiro2/GLP/blob/d3145eb1ef001942dcf29978f4a90f788a336369/calculus/digital/Digital-Notes/logic-pragmas.txt#L7-L13) lets Dave pay Alice a July Bob-bond and Alice pay Dave a June Bob-bond. Assume the required acquaintances, undertakings and consents. Alice has asked Bob for issuers, Bob holds a Carol-coin and has yet to name Carol to Alice.

| Event | Alice’s Bob-bonds in commit order | Alice’s local record |
| --- | --- | --- |
| Initially | June | June |
| Dave commits his payment. Alice has voted *Yes* but has yet to apply it. | June and July | June |
| Alice commits her payment to Dave. | July | None |
| Alice applies Dave’s payment. | July | July |

The payments change different maturities. Exchanging June and July in a second round restores the initial holdings. A check of the generated contract schemas reproduced the two rounds. This is a check on the readiness condition in the generated schemas. The example uses the treatment of bonds as notes in these schemas. Whether the text of the intended contracts permits such payments of bonds is a separate question. It does not establish a complete fair run of VG2PC. The revised Coins:4 removes this particular test. Other voter conditions still need checking.

#### The same problem at a proposer

In [Denominated Currencies:3](https://github.com/EShapiro2/GLP/blob/d3145eb1ef001942dcf29978f4a90f788a336369/calculus/digital/Digital-Denominated-Currencies/logic-pragmas.txt#L7-L19), Alice herself proposes *Accept by bond*. Its condition requires a Carol-bond of the specified denomination and any maturity. With the same two payments as above, now of dollar-denominated Carol-bonds, Alice holds a qualifying bond before the payments, after the incoming one and after both, but none after the outgoing payment alone. On the reading of payments of bonds in the generated schemas, these conditions violate the manuscript’s reordering assumption for proposers. This conclusion concerns the hypothesis of the liveness theorem. It does not establish a failure of liveness.

**Agreed revision for this draft**

> 3. ■ **Accept.** Alice may set a limit on the number of Dollar-denominated Carol-coins she accepts in payment. Each such coin paid to her reduces the limit by one.

A new limit replaces the remaining limit. This removes both prior-holding tests. The current counted predicate adds to the balance, so the revised effect must clear the old count before setting the new one. A zero limit can be represented by the absence of a count.

**Proposed detail for the Calculus.** The old holding supplied Carol’s identity. Carol is not a participant in setting Alice’s limit. To satisfy [W7 and W8](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/3fb892387831da04645851c2a3af96352de398a2/sections/01b-contract-object.tex#L41-L42), I suggest requiring that Alice knows Carol. This uses an existing fact at Alice and requires no vote from Carol. This detail is separate from the agreed wording.

#### Contract follow-up deferred

**Unverified concern.** In [DAO, clauses 2 and 4–6](https://github.com/EShapiro2/GLP/blob/d3145eb1ef001942dcf29978f4a90f788a336369/calculus/abstract/DAO/contract.txt#L5-L9), a vote and a new admission may affect the steward’s majority test in a way that violates the reordering assumption. If confirmed, review whether the two acts should conflict at the steward. Revise the contract only if necessary to preserve its intended decision rule. The wider contract check is paused.

**Scope of (E).** The [manuscript’s reordering assumption](https://github.com/EShapiro2/IVMAT/blob/d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d/sections/cvgi.tex#L143) concerns a proposer. Section 8 formulates (E) for the local condition of the whole act at each voter, including exchanges involving deliveries. Lemma 1 uses it for guards, Lemma 3 for all voters. Whether the remaining contracts meet it is open.

**Acknowledgement of a will.** A possible response to the last example of Section 10 would be to defer acknowledgement while a binding vote could invalidate the local condition. The rules of Section 6 leave this question open.
