# 🎨 Visual Guide & Components Reference

## Login Pages Visual Layout

### Login Home (Role Selection)

```
┌─────────────────────────────────────────────────────────┐
│                                                         │
│     🏥 HEALTH PORTAL                                   │
│     Choose your role to access the system              │
│                                                         │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  ┌──────────────────────┐  ┌──────────────────────┐   │
│  │                      │  │                      │   │
│  │    👤               │  │    🏥               │   │
│  │                      │  │                      │   │
│  │   PATIENT           │  │   DOCTOR            │   │
│  │                      │  │                      │   │
│  │   Access your       │  │   Manage patient    │   │
│  │   health assessments│  │   consultations     │   │
│  │   and consultations │  │   and medical care  │   │
│  │                      │  │                      │   │
│  │ [→ Login as Patient]│  │ [→ Login as Doctor] │   │
│  │                      │  │                      │   │
│  └──────────────────────┘  └──────────────────────┘   │
│                                                         │
│  ──────────────────────────────────────────────────    │
│  Don't have an account? Register here →               │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

---

### Patient Login Page

```
┌─────────────────────────────────────┐
│                                     │
│  ┌─────────────────────────────┐   │
│  │  👤                         │   │
│  │  PATIENT PORTAL             │   │
│  │  Access your health         │   │
│  │  assessments and            │   │
│  │  consultations              │   │
│  └─────────────────────────────┘   │
│                                     │
│  ─────────────────────────────────  │
│                                     │
│  [👤] Username: [____________]      │
│                                     │
│  [🔒] Password: [____________]      │
│                                     │
│  [SIGN IN AS PATIENT] ✓             │
│                                     │
│  ─────────────────────────────────  │
│                                     │
│  Don't have account? Register here  │
│  Doctor? → Doctor Login             │
│                                     │
│  ─────────────────────────────────  │
│                                     │
│  Demo Credentials:                  │
│  Username: patient1                 │
│  Password: test@1234                │
│                                     │
└─────────────────────────────────────┘
```

---

### Doctor Login Page

```
┌─────────────────────────────────────┐
│                                     │
│  ┌─────────────────────────────┐   │
│  │  🏥                         │   │
│  │  DOCTOR PORTAL              │   │
│  │  Manage consultations       │   │
│  │  and patient care           │   │
│  └─────────────────────────────┘   │
│                                     │
│  ─────────────────────────────────  │
│                                     │
│  [👤] Username: [____________]      │
│                                     │
│  [🔒] Password: [____________]      │
│                                     │
│  [SIGN IN AS DOCTOR] ✓              │
│                                     │
│  ─────────────────────────────────  │
│                                     │
│  Don't have account? Register here  │
│  Patient? → Patient Login           │
│                                     │
│  ─────────────────────────────────  │
│                                     │
│  Demo Credentials:                  │
│  Username: doctor1                  │
│  Password: test@1234                │
│                                     │
└─────────────────────────────────────┘
```

---

## Color Palette

### Primary Colors
```
┌─────────────────────────────────────┐
│ PRIMARY COLOR                       │
│ #2C3E50                             │
│ ████████████████████████████████ │ │
│ Used for: Text, Headings, Borders   │
└─────────────────────────────────────┘

┌─────────────────────────────────────┐
│ SECONDARY COLOR                     │
│ #3498DB                             │
│ ████████████████████████████████ │ │
│ Used for: Links, Buttons, Accents   │
└─────────────────────────────────────┘
```

### Status Colors
```
┌──────────────────────────────────────────┐
│ SUCCESS: #27AE60 (Green)                 │
│ ████████████████████████████████ │ │ │
│ Used for: Positive actions, confirmations │
└──────────────────────────────────────────┘

┌──────────────────────────────────────────┐
│ DANGER: #E74C3C (Red)                    │
│ ████████████████████████████████ │ │ │
│ Used for: Errors, deletions, warnings     │
└──────────────────────────────────────────┘

┌──────────────────────────────────────────┐
│ WARNING: #F39C12 (Orange)                │
│ ████████████████████████████████ │ │ │
│ Used for: Alerts, important info          │
└──────────────────────────────────────────┘

┌──────────────────────────────────────────┐
│ INFO: #16A085 (Teal)                     │
│ ████████████████████████████████ │ │ │
│ Used for: Information, tips               │
└──────────────────────────────────────────┘
```

---

## Gradient Combinations

### Patient Login Gradient
```
#667EEA ──────────────────→ #764BA2
  ↓                              ↓
 Purple                       Violet
 
 Smooth 135° diagonal transition
 Creates professional, trustworthy feeling
```

### Doctor Login Gradient
```
#F093FB ──────────────────→ #F5576C
  ↓                              ↓
 Pink                          Red
 
 Smooth 135° diagonal transition
 Creates energetic, professional feeling
```

### Navbar Gradient
```
PRIMARY #2C3E50 ──────→ SECONDARY #3498DB
    ↓                              ↓
  Dark Blue                    Light Blue
  
  Creates professional header appearance
```

---

## Button Styles

### Primary Button
```
┌─────────────────────────────┐
│ PRIMARY BUTTON              │
│ Background: #3498DB         │
│ Text: White                 │
│ Hover: Lift up, shadow grow │
│ [Click Me →]                │
└─────────────────────────────┘
```

### Success Button
```
┌─────────────────────────────┐
│ SUCCESS BUTTON              │
│ Background: #27AE60         │
│ Text: White                 │
│ Hover: Lift up, shadow grow │
│ [✓ Confirm]                 │
└─────────────────────────────┘
```

### Danger Button
```
┌─────────────────────────────┐
│ DANGER BUTTON               │
│ Background: #E74C3C         │
│ Text: White                 │
│ Hover: Lift up, shadow grow │
│ [✗ Delete]                  │
└─────────────────────────────┘
```

### Warning Button
```
┌─────────────────────────────┐
│ WARNING BUTTON              │
│ Background: #F39C12         │
│ Text: White                 │
│ Hover: Lift up, shadow grow │
│ [! Alert]                   │
└─────────────────────────────┘
```

---

## Form Elements

### Text Input
```
┌─────────────────────────────────┐
│ Username                        │
│ ┌──────────────────────────┐    │
│ │👤 [Enter username...  ] │    │
│ └──────────────────────────┘    │
│                                 │
│ On focus:                       │
│ - Border changes to #3498DB    │
│ - Subtle blue glow appears      │
│ - Cursor activated              │
└─────────────────────────────────┘
```

### Input with Icon
```
┌────────────────────────────────┐
│ [🔒] [____________________]    │
│ └─┘  └────────────────────┘    │
│ Icon  Input field               │
│ Area                            │
│                                 │
│ Icon Background: #ECF0F1       │
│ Icon Color: #3498DB            │
│ Input Border: #BDC3C7          │
└────────────────────────────────┘
```

---

## Alert Messages

### Success Alert
```
┌───────────────────────────────────┐
│ ✓ Success message here            │ [×]
│ Background: #D4EDDA               │
│ Border-left: #27AE60              │
│ Text color: #155724               │
└───────────────────────────────────┘
```

### Error Alert
```
┌───────────────────────────────────┐
│ ✗ Error message here              │ [×]
│ Background: #F8D7DA               │
│ Border-left: #E74C3C              │
│ Text color: #721C24               │
└───────────────────────────────────┘
```

### Warning Alert
```
┌───────────────────────────────────┐
│ ! Warning message here            │ [×]
│ Background: #FFF3CD               │
│ Border-left: #F39C12              │
│ Text color: #856404               │
└───────────────────────────────────┘
```

### Info Alert
```
┌───────────────────────────────────┐
│ ℹ Info message here               │ [×]
│ Background: #D1ECF1               │
│ Border-left: #16A085              │
│ Text color: #0C5460               │
└───────────────────────────────────┘
```

---

## Cards & Components

### Card Layout
```
┌──────────────────────────────────┐
│ ╔════════════════════════════╗   │
│ ║ Card Header (Gradient)     ║   │
│ ║ Background: Primary Color  ║   │
│ ║ Text: White, Bold          ║   │
│ ╚════════════════════════════╝   │
│ ┌────────────────────────────┐   │
│ │                            │   │
│ │ Card Body                  │   │
│ │ - Main Content             │   │
│ │ - Padding: 25px            │   │
│ │                            │   │
│ └────────────────────────────┘   │
│ ╔════════════════════════════╗   │
│ ║ Card Footer (Optional)     ║   │
│ ║ Background: Light Color    ║   │
│ ╚════════════════════════════╝   │
└──────────────────────────────────┘
│ Elevation: 4px shadow            │
│ Hover: Lifts 5px higher          │
│ Border: None (using shadows)     │
└──────────────────────────────────┘
```

---

## Typography Scale

### Font Sizes
```
H1 - Display Header        2.0rem   (32px)
H2 - Section Title         1.75rem  (28px)
H3 - Subsection Title      1.5rem   (24px)
H4 - Card Title            1.25rem  (20px)
H5 - Button Text           1.0rem   (16px)
H6 - Small Header          0.95rem  (15px)
P  - Body Text             1.0rem   (16px)
Small - Helper Text        0.85rem  (13px)
```

### Font Weights
```
Light:   300  (Rarely used)
Normal:  400  (Body text)
Medium:  500  (Navigation)
Bold:    600  (Headings)
Heavy:   700  (Page title)
```

### Font Family
```
Primary: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif
Fallback: System fonts for web safety
```

---

## Spacing System

### Padding/Margin Scale
```
1  = 4px   (XS)
2  = 8px   (S)
3  = 12px  (M)
4  = 16px  (L)
5  = 20px  (XL)
6  = 24px  (2XL)
10 = 40px  (3XL)
```

### Common Spacing
```
Card padding:       25px
Form field margin:  15px
Button padding:     12px
Section margin:     30px
Container padding:  30px
```

---

## Shadows Hierarchy

### Light Shadow
```
Box-shadow: 0 2px 8px rgba(0,0,0,0.1)
Used for: Subtle elevation
Example: Form inputs, small cards
```

### Medium Shadow
```
Box-shadow: 0 4px 12px rgba(0,0,0,0.15)
Used for: Normal elevation
Example: Cards, modals (default)
```

### Heavy Shadow
```
Box-shadow: 0 8px 20px rgba(0,0,0,0.2)
Used for: Strong elevation
Example: Dropdowns, login modals on hover
```

---

## Animations

### Slide Up (Login Form Entry)
```
Time: 0.6s
Easing: ease-out
Effect:
  Start: opacity 0%, transform translateY(30px)
  End:   opacity 100%, transform translateY(0)
```

### Bounce (Icons)
```
Time: 2s
Repeat: infinite
Effect:
  0%:   translateY(0)
  50%:  translateY(-10px)
  100%: translateY(0)
```

### Fade In (General Content)
```
Time: 0.5s
Easing: ease-out
Effect:
  Start: opacity 0%
  End:   opacity 100%
```

### Hover Lift (Buttons & Cards)
```
Time: 0.3s
Easing: ease-out
Effect:
  Start: translateY(0), shadow-medium
  Hover: translateY(-3px), shadow-heavy
```

---

## Responsive Breakpoints

### Desktop (1024px+)
```
────────────────────────────────────────
│                                      │
│   Full Content Layout                │
│   Max Width: 1200px                  │
│                                      │
│   2-Column Grids Display Fully       │
│   Large Typography                   │
│   Full Shadows & Effects             │
│                                      │
────────────────────────────────────────
```

### Tablet (768px - 1023px)
```
─────────────────────────────
│                           │
│   Medium Content Layout   │
│   Max Width: 100%         │
│                           │
│   Adjusted Spacing        │
│   Medium Typography       │
│   Optimized for Touch     │
│                           │
─────────────────────────────
```

### Mobile (< 576px)
```
──────────────
│            │
│  Full-     │
│  Width     │
│  Layout    │
│            │
│ Stack:     │
│ Vertical   │
│            │
│ Large      │
│ Touch      │
│ Targets    │
│            │
──────────────
```

---

## Accessibility Features

### Color Contrast
```
Text on Background:    4.5:1 (WCAG AA)
Large Text on BG:      3:1  (WCAG AA)
Interactive Elements:  3:1  (WCAG AA)
```

### Focus States
```
All interactive elements have visible focus:
- Form inputs: Blue glow
- Links: Underline + color change
- Buttons: Outline + background change
```

### Button Sizing
```
Minimum touch target: 44px × 44px
Ensures mobile usability
Easy to tap on devices
```

---

## Mobile Optimization

### Viewport Meta Tag
```html
<meta name="viewport" 
      content="width=device-width, 
               initial-scale=1.0">
```

### Mobile-First Approach
```
Base styles: Mobile friendly
Breakpoints: Progressive enhancement
Larger screens: Enhanced features
```

### Touch-Friendly
```
Large buttons: 44px+ height
Generous spacing: 20px+ between clickables
Easy forms: Fewer required fields
Clear feedback: Visual on interaction
```

---

## Browser Support

| Browser | Version | Support |
|---------|---------|---------|
| Chrome | 90+ | ✅ Full |
| Firefox | 88+ | ✅ Full |
| Safari | 14+ | ✅ Full |
| Edge | 90+ | ✅ Full |
| Mobile Chrome | Latest | ✅ Full |
| Mobile Safari | Latest | ✅ Full |

---

## Print Styles

```
Print View Includes:
✓ Main content
✓ Heading hierarchy
✓ Link references

Print View Excludes:
✗ Navigation bars
✗ Buttons
✗ Shadows
✗ Backgrounds (optional)
✗ Alerts
```

---

*This visual guide complements the CSS stylesheet and template files.*
*All designs follow modern web design principles and accessibility standards.*
