---
name: gsap-animation
description: GSAP + Lenis motion: hero animation, scroll reveals, page transitions with performance budgets.
---

# GSAP + Lenis animation
- GSAP for hero/timeline animation, ScrollTrigger for reveals, Lenis for
  smooth scrolling. Respect prefers-reduced-motion.
- Budget: animate transform/opacity only; no layout thrash; kill triggers on
  unmount; total animation JS stays lean (tree-shake imports).
- Motion must never block content or break RTL layout.
- Required visible motion for marketing/hero pages: hero entrance timeline,
  scroll-triggered section reveals, and smooth in-page anchor navigation.
  Anchor buttons must use Lenis scrollTo or GSAP ScrollToPlugin; a raw
  href="#section" jump is a defect. Verify these interactions in the browser,
  not only by checking that GSAP/Lenis packages are installed.
