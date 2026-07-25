---
name: Clinical Excellence
colors:
  surface: '#f9f9f9'
  surface-dim: '#dadada'
  surface-bright: '#f9f9f9'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f3f3f4'
  surface-container: '#eeeeee'
  surface-container-high: '#e8e8e8'
  surface-container-highest: '#e2e2e2'
  on-surface: '#1a1c1c'
  on-surface-variant: '#434652'
  inverse-surface: '#2f3131'
  inverse-on-surface: '#f0f1f1'
  outline: '#737783'
  outline-variant: '#c3c6d4'
  surface-tint: '#2b5bb5'
  primary: '#003178'
  on-primary: '#ffffff'
  primary-container: '#0d47a1'
  on-primary-container: '#a1bbff'
  inverse-primary: '#b0c6ff'
  secondary: '#526069'
  on-secondary: '#ffffff'
  secondary-container: '#d3e2ed'
  on-secondary-container: '#56656e'
  tertiary: '#602100'
  on-tertiary: '#ffffff'
  tertiary-container: '#853100'
  on-tertiary-container: '#ffa781'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#d9e2ff'
  primary-fixed-dim: '#b0c6ff'
  on-primary-fixed: '#001945'
  on-primary-fixed-variant: '#00429c'
  secondary-fixed: '#d6e5ef'
  secondary-fixed-dim: '#bac9d3'
  on-secondary-fixed: '#0f1d25'
  on-secondary-fixed-variant: '#3b4951'
  tertiary-fixed: '#ffdbcd'
  tertiary-fixed-dim: '#ffb596'
  on-tertiary-fixed: '#360f00'
  on-tertiary-fixed-variant: '#7d2d00'
  background: '#f9f9f9'
  on-background: '#1a1c1c'
  surface-variant: '#e2e2e2'
typography:
  display-lg:
    fontFamily: Inter
    fontSize: 48px
    fontWeight: '600'
    lineHeight: '1.2'
    letterSpacing: -0.02em
  display-lg-mobile:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: '600'
    lineHeight: '1.2'
    letterSpacing: -0.01em
  headline-md:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '500'
    lineHeight: '1.4'
    letterSpacing: -0.01em
  body-lg:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: '400'
    lineHeight: '1.6'
  body-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: '1.5'
  label-sm:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: '600'
    lineHeight: '1'
    letterSpacing: 0.05em
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  unit: 8px
  container-max: 1280px
  gutter: 24px
  margin-mobile: 20px
  margin-desktop: 64px
  section-gap: 80px
---

## Brand & Style

This design system is engineered for high-end medical and dental environments where trust, precision, and luxury intersect. The brand personality is authoritative yet empathetic, evoking the "sanctuary" feel of a world-class private clinic. 

The design style utilizes **Minimalism** with subtle **Glassmorphism** to reflect transparency and hygiene. Every interface element is spaced generously to reduce cognitive load and convey a sense of calm. The aesthetic prioritizes "Digital Sterility"—not cold or industrial, but flawlessly clean, organized, and technologically advanced. Visual interest is maintained through high-quality photography, smooth micro-interactions, and a sophisticated use of depth.

## Colors

The palette is rooted in medical professionalism and visual clarity. 

*   **Primary (Professional Navy):** Used for primary actions, navigation, and authoritative typography. It establishes immediate trust and signifies high-level expertise.
*   **Secondary (Soft Medical Blue):** Used for background washes, subtle highlights, and interactive states. It softens the interface, preventing the "white-wall" fatigue often associated with clinical apps.
*   **Neutral (Pure White):** The foundation of the system. Whites are kept pure (#FFFFFF) to maximize the feeling of cleanliness and light.
*   **Functional Accents:** Success states use a muted teal; warning states use a soft amber. Avoid harsh reds; use a deep coral for errors to maintain the premium feel.

## Typography

The system uses **Inter** exclusively to leverage its systematic, utilitarian, and highly legible characteristics. 

Headlines are set with tighter letter-spacing and medium weights to appear modern and confident. Body copy utilizes generous line heights (1.5x - 1.6x) to ensure readability for patients of all ages. Small labels and "eyebrow" text should use increased letter-spacing and uppercase styling to provide a clear hierarchical distinction without needing heavy colors.

## Layout & Spacing

The layout philosophy follows a **Fixed Grid** model on desktop to maintain a controlled, editorial feel, transitioning to a **Fluid Grid** on mobile devices.

*   **Rhythm:** A strict 8px base unit is used for all padding and margins.
*   **Whitespace:** Use "oversized" margins (64px+) between major sections to prevent the UI from feeling cluttered. Content should breathe; do not crowd the primary navigation or call-to-action areas.
*   **Breakpoints:** 
    *   Mobile: <600px (4 columns)
    *   Tablet: 601px - 1024px (8 columns)
    *   Desktop: >1025px (12 columns)

## Elevation & Depth

To simulate a clean, high-tech clinical environment, depth is communicated through **Ambient Shadows** and **Tonal Layers**.

*   **Shadows:** Use extremely diffused shadows with a low opacity (5-8%). The shadow color should be slightly tinted with the Primary Navy (#0D47A1) rather than pure black, creating a more natural and premium look.
*   **Glassmorphism:** Use for persistent navigation bars and modal overlays. A backdrop blur of 12px - 20px with a semi-transparent white (rgba(255, 255, 255, 0.7)) background creates a sophisticated layering effect.
*   **Surfaces:** Elements "resting" on the background should have a 1px border of #E3F2FD to provide definition without the heaviness of a standard shadow.

## Shapes

The shape language is defined by **Rounded** corners, specifically an 8px (0.5rem) base radius. This removes the "sharpness" of medical software, making it feel more approachable and patient-centric.

*   **Standard Elements:** 8px radius (buttons, inputs).
*   **Large Containers:** 16px (1rem) radius (cards, modals).
*   **Interactive Accents:** Use pill-shaped (full radius) for status indicators and chips to provide a distinct visual contrast from functional buttons.

## Components

*   **Buttons:** Primary buttons use the Professional Navy with white text. Secondary buttons are Soft Medical Blue with Navy text. Transitions should be slow and ease-in-out (300ms) to maintain the "calm" vibe.
*   **Input Fields:** Ghost-style inputs with a 1px border (#E3F2FD). On focus, the border transitions to Primary Navy with a subtle glow (soft shadow).
*   **Cards:** Pure white backgrounds with a 16px corner radius and an ambient shadow. Use for patient records, appointment slots, and service highlights.
*   **Chips:** Used for medical categories or status. Light blue background with navy text, fully rounded.
*   **Lists:** High-density lists are avoided. Instead, list items are treated as mini-cards with generous vertical padding (16px+) and subtle dividers.
*   **Progress Indicators:** Use smooth, rounded progress bars for medical onboarding or treatment tracking, utilizing a gradient from Soft Medical Blue to Professional Navy.