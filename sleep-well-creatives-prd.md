# Product Requirements Document: Sleep Well Creatives Website Clone

## 1. Project Overview

### 1.1 Project Name
Sleep Well Creatives - Website Recreation

### 1.2 Project Description
A pixel-perfect recreation of the Sleep Well Creatives website featuring full-viewport scrolling, scroll-based animations, interactive video player, and comprehensive sleep education content with modern web animations.

### 1.3 Objectives
- Recreate the exact visual design, layout, and user experience of https://sleep-well-creatives.com/
- Implement all scroll-based animations and interactions
- Build a custom video player with HLS streaming support
- Ensure responsive behavior across desktop, tablet, and mobile devices
- Maintain performance optimization with smooth 60fps animations

## 2. Technical Specifications

### 2.1 Technology Stack

**Frontend:**
- HTML5 (semantic markup)
- CSS3 (custom properties, grid, flexbox, animations)
- Vanilla JavaScript (ES6+)

**External Libraries (via CDN):**
- Hls.js - HLS video streaming
- GSAP (optional) - Advanced scroll animations
- Intersection Observer API (native) - Viewport detection

### 2.2 Browser Support
- Chrome/Edge 90+
- Firefox 88+
- Safari 14+
- Mobile Safari (iOS 14+)
- Chrome Mobile (Android 90+)

### 2.3 Performance Requirements
- First Contentful Paint: < 1.5s
- Time to Interactive: < 3.5s
- 60fps animations (no jank)
- Smooth scrolling experience
- Optimized video loading (HLS streaming)

## 3. Design Specifications

### 3.1 Color Palette

| Variable | Value | Usage |
|----------|-------|-------|
| --dark-blue | #010d6e | Primary brand color |
| --soft | (background) | Soft background tones |
| --white | #ffffff | Text, overlays |
| --shadow-blue | #94b8f2 | Drop shadows |

### 3.2 Typography

**Font Configuration:**
- Font Family: Custom sans-serif (--sans variable)
- Font Weight: 100 (minimal/thin)
- Line Height: 100% globally
- Responsive Sizing Formula:
  - Desktop (1025px+): `calc(100vw / 1920 * 10)`
  - Tablet (768-1024px): `calc(100vw / 900 * 10)`
  - Mobile (≤767px): `calc(100vw / 767 * 10)`

### 3.3 Layout System

**Grid Structure:**
- Full viewport sections (100svw width, 100svh height)
- CSS Grid for centering and stacking
- Hidden scrollbars with custom scroll behavior
- Section padding: `var(--gap-section)`

**Breakpoints:**
```
Desktop: 1025px+
Tablet: 768px - 1024px
Mobile Landscape: 569px - 767px
Mobile Portrait: ≤568px
```

### 3.4 Responsive Behavior

**Desktop (1025px+):**
- Full video player controls visible
- Multi-column layouts for content grids
- Positioned elements with absolute/fixed positioning
- Hover states active

**Tablet (768-1024px):**
- Font sizing adjusted (900vw basis)
- Insight panel transform: translateX(-11.2rem)
- Maintained multi-column where appropriate

**Mobile (≤767px):**
- Single column layouts
- Vertical stacking of solutions section
- Canvas height via CSS custom property `--vh`
- Player height: 66svh
- Insight panel: translateX(-19.1rem)

## 4. Feature Requirements

### 4.1 Navigation & Sections

**Section Structure (Sequential):**
1. **Hero/Preloader**
   - Animated loading dots
   - Fade-in transition to main content

2. **THE NOTE (Video Section)**
   - Full-screen video player
   - Custom controls overlay
   - HLS streaming support

3. **Sleep Fundamentals**
   - Educational content cards
   - Scroll-triggered animations

4. **Heart Rate & Pulse**
   - Importance messaging
   - Visual representations

5. **Circadian Rhythm ("Be on the Clock")**
   - Interactive clock visualization
   - Hover effects on words

6. **Movement & Balance**
   - 3D transform effects (rotateX 55deg)
   - Balance rings with perspective

7. **Blue Light Effects**
   - Educational graphics
   - Scroll-based mask animations

8. **Sleep Cycle Layers**
   - Multi-layer visualization
   - Stacked content presentation

9. **Practical Tips**
   - 6 actionable items
   - Grid layout (2 columns desktop, 1 mobile)

10. **Footer**
    - Credits
    - Contact information

### 4.2 Animations & Effects

#### 4.2.1 Keyframe Animations

**floatFade:**
```css
Duration: 0.8s
Timing: ease-in-out
Loop: infinite
Effect: Opacity fade + translateY(-10px)
```

**flash:**
```css
Duration: 2s
Timing: ease-out
Delay: 1s
Effect: Opacity flash effect
```

**rotate-directions:**
```css
Duration: 45s
Loop: infinite
Effect: 360deg rotation
```

#### 4.2.2 Hover Effects

- Opacity transitions: 0.3-0.5s ease
- Scale transforms on buttons: 1.05x
- Color fills: 0.25s transitions
- Underline animations: scaleX(0→1) with 0.8s cubic-bezier
- `.onclock__word`: Opacity 0.5→1 on hover
- `.trg-note`: Rotate SVG 180deg on hover
- `.insigh-pannel`: translateX slide-in effect

#### 4.2.3 Scroll-Based Effects

- Text/video mask gradients (-15deg linear gradient)
- SVG drop-shadows on paths
- Intersection Observer triggers for autoplay
- Parallax effects on background elements

### 4.3 Video Player Requirements

#### 4.3.1 Core Functionality

**Playback Controls:**
- Play/pause toggle via `[data-player-control]`
- Timeline scrubbing with pointer events
- Fullscreen toggle
- Mute/unmute controls

**HLS Streaming:**
- Hls.js integration
- Fallback to native HLS (Safari)
- Quality auto-switching
- Metadata fetching (duration, resolution)

**Auto-behavior:**
- Autoplay when in viewport (Intersection Observer)
- Auto-pause when out of view (threshold: 0.1)
- Muted autoplay for mobile compatibility

**UI/UX:**
- Custom styled controls
- Hover-idle detection (3s delay before hiding controls)
- Timeline scrubbing with 180ms throttle
- State attributes for control visibility

#### 4.3.2 Technical Implementation

```javascript
- Player initialization via [data-bunny-player-init]
- Hls.js for HLS manifest loading
- Intersection Observer for viewport detection
- Pointer event handlers for scrubbing (throttled)
- State management via data attributes
```

### 4.4 Interactive Elements

**Cursor-Interactive Zones:**
- `[data-iscursor]` attribute for custom cursor behavior
- Hover detection for interactive areas

**State Management:**
- `.is-loading` - Loading state
- `.webgl-ready` - Animation readiness
- `animation-play-state: paused` when content ready

**SVG Interactions:**
- Drop-shadow filters on hover
- Rotation animations
- Blend modes (luminosity on pattern overlays)

### 4.5 Special Visual Effects

**SVG Filters:**
- `drop-shadow(0px 0px 6px white)` on interactive paths

**Blend Modes:**
- `mix-blend-mode: luminosity` on pattern overlays

**CSS Masks:**
- `-webkit-mask-image` with linear gradients
- Text/video masking effects with -15deg angles

**3D Transforms:**
- `rotateX(55deg)` on balance rings
- Perspective shadows for depth
- `will-change: opacity` for performance

## 5. Content Requirements

### 5.1 Content Structure

**Educational Content:**
- Sleep fundamentals explanation
- Heart rate importance
- Circadian rhythm education
- Blue light impact
- Sleep cycle stages
- Practical sleep tips (minimum 6 items)

**Placeholder Assets Needed:**
- Hero background image/video
- Educational section graphics
- Icon set for tips section
- Video content (HLS stream URL)
- Logo/branding elements

### 5.2 Copy Requirements

- Clear, concise educational messaging
- Scannable content chunks
- Compelling CTAs
- Accessibility-compliant alt text
- Meta descriptions for SEO

## 6. Performance Optimization

### 6.1 JavaScript Performance

- Throttled pointer events (180ms for scrubbing)
- Debounced resize handlers
- `will-change` property on animated elements
- Lazy loading for off-screen content
- Intersection Observer for viewport-based loading

### 6.2 CSS Performance

- Hardware-accelerated transforms (translate3d)
- Minimal repaints/reflows
- CSS containment where applicable
- Optimized selector specificity

### 6.3 Asset Optimization

- HLS streaming for video (adaptive bitrate)
- Compressed images (WebP with fallbacks)
- SVG optimization
- Font subsetting for custom fonts

## 7. Accessibility Requirements

### 7.1 WCAG 2.1 AA Compliance

**Keyboard Navigation:**
- Tab order follows visual order
- Focus indicators on all interactive elements
- Keyboard shortcuts for video player

**Screen Reader Support:**
- Semantic HTML structure
- ARIA labels for custom controls
- Alt text for all images
- Video captions/transcripts

**Visual Accessibility:**
- Sufficient color contrast (4.5:1 minimum)
- Scalable text (no fixed pixel sizing where possible)
- No content relying solely on color
- Reduced motion preferences respected

### 7.2 Implementation

```css
@media (prefers-reduced-motion: reduce) {
  * {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
```

## 8. Testing Requirements

### 8.1 Functional Testing

- [ ] All sections load correctly
- [ ] Video player controls function properly
- [ ] HLS streaming works across browsers
- [ ] Scroll animations trigger appropriately
- [ ] Hover effects respond correctly
- [ ] Mobile touch interactions work
- [ ] Form submissions (if any) process correctly

### 8.2 Cross-Browser Testing

- [ ] Chrome (desktop/mobile)
- [ ] Firefox (desktop/mobile)
- [ ] Safari (desktop/mobile)
- [ ] Edge (desktop)
- [ ] Samsung Internet (mobile)

### 8.3 Device Testing

- [ ] Desktop (1920x1080, 2560x1440)
- [ ] Laptop (1366x768, 1440x900)
- [ ] Tablet (iPad, Android tablets)
- [ ] Mobile (iPhone, Android phones)
- [ ] Orientation changes (portrait/landscape)

### 8.4 Performance Testing

- [ ] Lighthouse score > 90 (Performance)
- [ ] Core Web Vitals pass
- [ ] Network throttling (3G, 4G)
- [ ] Memory leak detection
- [ ] Frame rate monitoring (60fps target)

## 9. Deployment Requirements

### 9.1 Hosting

- Static site hosting (Netlify, Vercel, or similar)
- CDN for global distribution
- HTTPS required
- Custom domain configuration

### 9.2 Build Process

- Asset minification (HTML, CSS, JS)
- Image optimization pipeline
- Critical CSS inlining
- Lazy loading implementation

### 9.3 Monitoring

- Error tracking (Sentry or similar)
- Analytics (Google Analytics or privacy-focused alternative)
- Performance monitoring (RUM)
- Uptime monitoring

## 10. Future Enhancements

### 10.1 Phase 2 Features

- [ ] Multi-language support (i18n)
- [ ] Dark mode toggle
- [ ] User preferences persistence
- [ ] Progressive Web App (PWA) features
- [ ] Offline support via Service Worker

### 10.2 Advanced Interactions

- [ ] WebGL backgrounds (enhanced visuals)
- [ ] Advanced scroll-linked animations (GSAP ScrollTrigger)
- [ ] Gesture-based navigation (swipe)
- [ ] Personalized content recommendations

## 11. Dependencies & Libraries

### 11.1 Required CDN Links

```html
<!-- HLS.js for video streaming -->
<script src="https://cdn.jsdelivr.net/npm/hls.js@latest"></script>

<!-- Optional: GSAP for advanced animations -->
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/ScrollTrigger.min.js"></script>
```

### 11.2 Native APIs

- Intersection Observer API
- ResizeObserver API
- Pointer Events API
- Fullscreen API
- Custom Properties API (CSS Variables)

## 12. Project Timeline (Estimated)

### Phase 1: Foundation (Week 1)
- HTML structure and semantic markup
- Base CSS setup (variables, reset, grid system)
- Responsive layout implementation

### Phase 2: Styling (Week 2)
- Typography and color implementation
- Section-by-section styling
- Responsive adjustments

### Phase 3: Animations (Week 3)
- Keyframe animations
- Hover effects
- Scroll-based animations
- Transition polishing

### Phase 4: Video Player (Week 4)
- HLS.js integration
- Custom controls development
- Autoplay/viewport detection
- Mobile optimization

### Phase 5: Testing & Polish (Week 5)
- Cross-browser testing
- Performance optimization
- Accessibility audit
- Bug fixes

### Phase 6: Deployment (Week 6)
- Build pipeline setup
- CDN configuration
- Domain setup
- Launch

## 13. Success Metrics

### 13.1 Technical Metrics
- Page load time < 2s
- Lighthouse Performance score > 90
- Zero critical accessibility issues
- 60fps animations
- < 5% error rate

### 13.2 User Experience Metrics
- Smooth scroll experience (no jank)
- Video playback success rate > 95%
- Mobile usability score > 90
- Cross-browser consistency

## 14. Risks & Mitigations

| Risk | Impact | Mitigation |
|------|--------|------------|
| HLS streaming not supported | High | Implement fallback to MP4 |
| Animation performance on low-end devices | Medium | Detect device capabilities, reduce animations |
| Video autoplay blocked by browser | Medium | Muted autoplay, clear play button |
| Font loading causing FOUT/FOIT | Low | Font loading strategies, fallback fonts |
| Large asset sizes | Medium | Compression, lazy loading, CDN |

## 15. Appendix

### 15.1 CSS Custom Properties Reference

```css
:root {
  --dark-blue: #010d6e;
  --soft: /* background color */;
  --white: #ffffff;
  --sans: /* custom font family */;
  --gap-section: /* section padding */;
  --vh: 1vh; /* for mobile viewport height fixes */
}
```

### 15.2 Data Attributes Reference

- `[data-bunny-player-init]` - Video player initialization
- `[data-player-control]` - Play/pause control
- `[data-iscursor]` - Cursor-interactive zones
- `.is-loading` - Loading state class
- `.webgl-ready` - Animation ready state

### 15.3 Animation Timing Functions

- Ease: Standard easing for most transitions
- Ease-in-out: Smooth start and end
- Ease-out: Quick start, slow end
- Cubic-bezier custom: For specialized animations

---

**Document Version:** 1.0
**Last Updated:** 2026-02-03
**Status:** Ready for Development
