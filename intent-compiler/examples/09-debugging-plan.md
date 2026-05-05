# 09 Debugging Plan

## Raw Input

"mobile checkout goes blank after login only sometimes"

## Inferred Direction

The user needs a focused debugging plan for an intermittent user-visible bug.

## Chosen Depth

Depth 3: structured plan.

## Output Artifact

Goal: Reproduce and isolate the intermittent blank mobile checkout after login.

Hypotheses:

- Checkout state is cleared during login redirect.
- Mobile viewport triggers a route or hydration mismatch.
- Payment initialization fails silently after auth.
- A race exists between session restore and cart fetch.

Reproduction:

1. Test on a mobile viewport with a saved cart.
2. Log in from checkout, product page, and cart page.
3. Repeat with slow network and throttled CPU.
4. Capture console errors, network failures, route changes, and storage state.

Instrumentation:

- Log cart id, session id, checkout initialization status, route, and render state.
- Add a visible error boundary in development if checkout fails to render.
- Keep diagnostic logs behind a debug flag.

Isolation:

- Bypass payment initialization.
- Stub cart fetch.
- Force desktop layout at mobile width.
- Disable redirect return handling.

Fix criteria:

- The blank screen has a single identified cause.
- The UI shows a recoverable error state instead of blank content.
- A mobile regression test covers login return to checkout.

## Why This Depth Was Chosen

The user gave symptoms but not logs. A structured debugging plan is the useful next artifact.

## What Would Be Overengineered

Rewriting checkout or auth before capturing the failing state.
