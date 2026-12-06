# Candidates — One Line, No Mercy: Roast Your Codebase

Judge criteria, in order: (1) a specific mess a developer recognizes,
(2) a sharp turn that lands on first read, (3) a real named flaw instead of a
vague insult, (4) every word working, one line, no second sentence,
(5) clean phrasing with no decoding required. Stock jokes (spaghetti,
"works on my machine", lone TODOs) were avoided throughout.

## 1. The coverage brag

> That 94% test coverage comes from mocking the database, the API, and the function under test, then asserting the mock returned what you told it to.

Why it can win: the flaw is exact and instantly recognized by anyone who has
reviewed a test suite — the escalation database → API → the function under
test is the sharp turn, and the closing assertion is the sting: the suite
proves nothing. One sentence, no filler, deadpan.

## 2. The load-bearing comment

> Auth lives in middleware, a useEffect, and a comment saying "do not remove, breaks login" — and only the comment is load-bearing.

Why it can win: three named locations make the mess concrete, and
"load-bearing" reframes a throwaway comment as structural engineering.
Slightly more familiar as a trope than candidate 1.

## 3. The overbuilt side project

> Your side project runs Kubernetes and a Kafka topic, with an architecture diagram in the README, all to email you a reminder cron could send in one line.

Why it can win: specific overengineering (Kubernetes, Kafka, diagram) against
a trivial payoff (one reminder email), with cron as the deflating punchline.
The setup takes a few more words to land than candidate 1.

## 4. The date that is 3.5

> Every date in this app is a string, except the timestamps, except checkout, where Tuesday is stored as 3.5 for reasons the git blame attributes to a deleted account.

Why it can win: escalating exceptions mimic reading the code, and "Tuesday
is stored as 3.5" is an exact, absurd detail. The deleted-account tail is
funny but adds a second joke that dilutes the first.

## 5. The god component

> There are four date libraries, three state managers, and one 1,800-line App.tsx importing all of them just to render a login form.

Why it can win: counted duplicates plus a named file and line count make the
mess measurable, and the login form is a clean scale-mismatch punchline.
More inventory than turn, so it hits softer than candidate 1.

## Pick

Candidate 1. It is the only one where the specific flaw, the sharp turn, and
the brutal honesty are the same mechanism: each mock removes one more thing
the tests could have proven, until the final clause admits the suite asserts
its own instructions back to itself. It reads like a 2am code review, needs
no setup decoded, and every word earns its place in a single sentence.
