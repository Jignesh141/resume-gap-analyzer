# Frontend Architecture

## Component Hierarchy

```
App (Root Component)
│
├── Header
│   ├── Logo/Title
│   └── Dark Mode Toggle
│
├── Main Content (Two States)
│   │
│   ├── STATE 1: Input Phase
│   │   ├── Hero Section
│   │   ├── Input Container (Grid)
│   │   │   ├── ResumeUpload
│   │   │   │   ├── Tabs
│   │   │   │   │   ├── TabsTrigger: Upload File
│   │   │   │   │   │   └── Dropzone Area
│   │   │   │   │   └── TabsTrigger: Paste Text
│   │   │   │   │       └── Textarea
│   │   │   │   └── File Preview Card
│   │   │   │
│   │   │   └── JobDescriptionInput
│   │   │       ├── Textarea
│   │   │       └── Example Button
│   │   │
│   │   └── Analyze Button
│   │
│   └── STATE 2: Results Phase
│       ├── Results Header
│       ├── AnalysisResults (Container)
│       │   ├── OverallScore (Score Gauge)
│       │   │
│       │   ├── Tabs
│       │   │   │
│       │   │   ├── TabContent: Skills
│       │   │   │   └── SkillGapChart
│       │   │   │       └── BarChart (Recharts)
│       │   │   │
│       │   │   ├── TabContent: Keywords
│       │   │   │   └── KeywordAnalysis
│       │   │   │       ├── Critical Keywords Alert
│       │   │   │       ├── Matched Keywords Card
│       │   │   │       ├── Missing Keywords Card
│       │   │   │       └── Weak Keywords Card
│       │   │   │
│       │   │   ├── TabContent: Semantic
│       │   │   │   └── SemanticMatches
│       │   │   │       └── Match Cards
│       │   │   │
│       │   │   ├── TabContent: Actions
│       │   │   │   └── ActionPlan
│       │   │   │       ├── HIGH Priority Section
│       │   │   │       ├── MEDIUM Priority Section
│       │   │   │       ├── LOW Priority Section
│       │   │   │       └── Progress Tracker
│       │   │   │
│       │   │   └── TabContent: ATS
│       │   │       └── ATSScore
│       │   │           ├── Overall Score Display
│       │   │           ├── Metrics Grid
│       │   │           ├── Issues List
│       │   │           └── Recommendations List
│       │   │
│       │   └── Quick Stats (4 cards)
│       │
│       └── New Analysis Button
│
└── Footer
    └── Copyright Text
```

## Data Flow

```
App.tsx (State Management)
│
├── State Variables
│   ├── resumeFile: File | undefined
│   ├── resumeText: string
│   ├── jobDescription: string
│   ├── loading: boolean
│   ├── error: string | null
│   ├── analysisResult: AnalysisResponse | null
│   └── isDark: boolean
│
├── Event Handlers
│   ├── handleAnalyze()
│   │   ├── Validates input
│   │   ├── Calls API
│   │   │   ├── analyzeResume(file, jobDescription) [if file exists]
│   │   │   └── analyzeResumeText(text, jobDescription) [if text exists]
│   │   └── Sets analysisResult
│   │
│   └── handleReset()
│       └── Clears all state
│
└── Child Components
    ├── Header (receives: isDark, onToggleDarkMode)
    ├── Input Components (receive: state setters)
    ├── AnalysisResults (receives: analysisResult)
    └── LoadingAnimation (shown conditionally)
```

## API Integration Layer

```
src/lib/api.ts (Axios Client)
│
├── apiClient (Axios Instance)
│   └── baseURL: /api
│   └── headers: application/json
│
├── analyzeResume(file, jobDescription)
│   ├── Constructs FormData
│   ├── POST to /api/analyze
│   ├── headers: multipart/form-data
│   └── Returns: AnalysisResponse
│
└── analyzeResumeText(resumeText, jobDescription)
    ├── Sends JSON body
    ├── POST to /api/analyze-text
    └── Returns: AnalysisResponse
```

## Type System

```
src/types/index.ts

Interface Hierarchy:
├── AnalysisResponse (Main response)
│   ├── overallMatchScore: number
│   ├── skillGaps: SkillGap[]
│   ├── keywordMatches: KeywordMatch[]
│   ├── semanticMatches: SemanticMatch[]
│   ├── actionPlan: ActionItem[]
│   ├── atsMetrics: ATSMetrics
│   ├── matchedKeywords: string[]
│   ├── missingKeywords: string[]
│   ├── weakKeywords: string[]
│   └── analysisTimestamp: string
│
├── SkillGap
│   ├── skill: string
│   ├── status: 'MATCHED' | 'WEAK' | 'MISSING'
│   ├── relevanceScore: number
│   └── matchPercentage: number
│
├── KeywordMatch
│   ├── keyword: string
│   ├── matched: boolean
│   ├── frequency: number
│   └── priority: 'HIGH' | 'MEDIUM' | 'LOW'
│
├── SemanticMatch
│   ├── resumeTerm: string
│   ├── jobDescriptionTerm: string
│   ├── similarityScore: number
│   └── explanation: string
│
├── ActionItem
│   ├── id: string
│   ├── title: string
│   ├── description: string
│   ├── priority: 'HIGH' | 'MEDIUM' | 'LOW'
│   ├── actionType: 'ADD' | 'EMPHASIZE' | 'REMOVE' | 'REWORD'
│   ├── estimatedImpact: number
│   └── completed?: boolean
│
└── ATSMetrics
    ├── overallScore: number
    ├── keywordOptimization: number
    ├── formatting: number
    ├── structureScore: number
    ├── issues: string[]
    └── recommendations: string[]
```

## Component Communication Patterns

### Parent to Child (Props)
```typescript
// Input Phase
<ResumeUpload
  onFileSelect={setResumeFile}
  onTextSelect={setResumeText}
  selectedFile={resumeFile}
  selectedText={resumeText}
/>

// Results Phase
<AnalysisResults data={analysisResult} />
<SkillGapChart skillGaps={data.skillGaps} />
<KeywordAnalysis
  matchedKeywords={data.matchedKeywords}
  missingKeywords={data.missingKeywords}
  weakKeywords={data.weakKeywords}
  keywordMatches={data.keywordMatches}
/>
```

### Child to Parent (Callbacks)
```typescript
// Resume Upload triggers parent state update
onFileSelect(file)  // → setResumeFile(file)
onTextSelect(text)  // → setResumeText(text)

// Job Description triggers parent state update
onChange(value)     // → setJobDescription(value)

// Analyze button calls handler
onClick(handleAnalyze)
```

### Local State
```typescript
// ResumeUpload - File preview state
const [uploadedFileName, setUploadedFileName] = useState<string | null>(null)

// LoadingAnimation - Message cycling
const [messageIndex, setMessageIndex] = useState(0)

// ActionPlan - Completion tracking
const [completedItems, setCompletedItems] = useState<string[]>([])
```

## Styling Architecture

```
CSS Cascade:
├── index.css (Global)
│   ├── Tailwind @directives
│   ├── CSS custom properties (theme variables)
│   ├── Global font stack
│   ├── Utility classes (.glass-effect, .gradient-border)
│   └── Keyframe animations (.shimmer)
│
├── tailwind.config.js (Theme Config)
│   ├── Color variables (--primary, --secondary, etc.)
│   ├── Extends (spacing, radius, animations)
│   ├── Dark mode support
│   └── Custom utilities
│
└── Component Level (Utility Classes)
    ├── Layout (grid, flex, container)
    ├── Spacing (p-, m-, gap-)
    ├── Colors (text-, bg-, border-)
    ├── Effects (rounded-, shadow-, backdrop-)
    └── Responsive (sm:, md:, lg:)
```

## Animation Strategy

```
Framer Motion Patterns:

1. Page Transitions (AnimatePresence)
   - Input phase ↔ Results phase
   - Smooth fade in/out

2. Component Entrance
   - Initial: opacity: 0, scale: 0.95
   - Animate: opacity: 1, scale: 1
   - Duration: 0.3-0.6s

3. List Animations (Stagger)
   - Container: staggerChildren
   - Items: delay per index

4. Numeric Animations
   - Gauge fills with circumference offset
   - Progress bars animate to target
   - Numbers could animate (not implemented but possible)

5. Interactive Animations
   - Hover: scale, color changes
   - Tap: slight scale down
   - Loading: infinite pulse/bounce
```

## Performance Optimizations

```
1. Code Splitting
   - Vite handles automatically
   - Dynamic imports possible if needed

2. CSS Optimization
   - Tailwind purges unused styles
   - CSS-in-JS not used (plain Tailwind)
   - No runtime style calculations

3. Component Optimization
   - No unnecessary re-renders
   - State kept minimal
   - Memoization not needed (simple components)

4. Bundle Size
   - Tree-shaking enabled
   - Unused Recharts features excluded
   - Lodash not used (uses native JS)

5. Asset Loading
   - SVG icons (Lucide) - tree-shakeable
   - CSS minimal (Tailwind utilities only)
   - No font files (system fonts)
```

## Error Handling Flow

```
User Input
    ↓
Validation (App.tsx)
    ├── ✓ Valid → API Call
    └── ✗ Invalid → Show error message
        ↓
API Call
    ├── ✓ Success → Update analysisResult state
    ├── ✗ Network error → Show error message
    └── ✗ Response error → Show error message
```

## Browser Compatibility

```
Tested & Supported:
├── Chrome 90+
├── Firefox 88+
├── Safari 14+
├── Edge 90+

CSS Features Used:
├── CSS Grid
├── CSS Flexbox
├── CSS Custom Properties
├── CSS Animations
├── Backdrop Filter
└── SVG Support

JS Features Used:
├── ES2020 syntax
├── async/await
├── Optional chaining (?.)
├── Nullish coalescing (??)
└── Array methods (filter, map, etc.)
```

## Build & Deployment Architecture

```
Development
└── npm run dev
    ├── Vite dev server (hot reload)
    └── Port 5173 by default

Production Build
└── npm run build
    ├── TypeScript compilation
    ├── Vite bundling
    ├── CSS minification
    ├── JS minification
    └── Output → dist/
        ├── index.html
        ├── assets/
        │   ├── *.js (chunks)
        │   └── *.css (bundled)
        └── favicon.ico (optional)

Static Hosting
└── Deploy dist/ to:
    ├── Vercel
    ├── Netlify
    ├── S3 + CloudFront
    ├── GitHub Pages
    └── Any static host
```

## State Management Summary

**Approach:** Local component state in App.tsx

```typescript
// Input State
resumeFile: File | undefined
resumeText: string
jobDescription: string

// UI State
isDark: boolean
loading: boolean
error: string | null

// Results State
analysisResult: AnalysisResponse | null

// Local Component State (not in App)
ActionPlan.completedItems: string[]
ResumeUpload.uploadedFileName: string | null
LoadingAnimation.messageIndex: number
```

**No Redux/Context needed** - Simple, linear data flow suitable for this app size.

## Testing Considerations

```
Unit Testing (Components)
├── UI Components - Props validation
├── AnalysisResults - Data rendering
└── LoadingAnimation - Animation play

Integration Testing
├── App - Full flow (upload → analyze → results)
├── API - Mock axios responses
└── File Upload - File handling

E2E Testing
├── Upload resume file
├── Enter job description
├── Click analyze
├── Verify results displayed
└── Reset and repeat
```

## Accessibility Features

```
HTML Structure:
├── Semantic HTML (main, article, section)
├── Proper heading hierarchy (h1, h2, h3)
├── Form labels with inputs
└── ARIA attributes where needed

Keyboard Navigation:
├── Tab order logical
├── Enter/Space on buttons
├── Escape might dismiss dialogs (if added)
└── Focus indicators visible

Color Accessibility:
├── Color + icons (not color alone)
├── Sufficient contrast ratios
├── Dark/light mode support
└── No red-green only indicators

Screen Readers:
├── Alt text on icons (via titles)
├── Semantic buttons/links
├── Form labels associated
└── Live regions for updates (toast messages)
```
