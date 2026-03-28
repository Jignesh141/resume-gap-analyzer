# Resume Gap Analyzer - Frontend

A modern, polished React frontend for analyzing resume-to-job-description gaps. Built with React 18, TypeScript, Tailwind CSS, and Framer Motion.

## Tech Stack

- **React 18** - UI library
- **Vite** - Build tool and dev server
- **TypeScript** - Type safety
- **Tailwind CSS** - Utility-first CSS framework
- **Shadcn/UI** - High-quality UI components
- **Framer Motion** - Smooth animations
- **Recharts** - Data visualization
- **Lucide React** - Icon library
- **Axios** - HTTP client
- **React Dropzone** - File upload

## Features

- **Resume Upload/Text Input** - Support for PDF, DOCX files or paste resume text
- **Job Description Input** - Large textarea for pasting job descriptions
- **Overall Match Score** - Animated circular progress gauge with color-coded feedback
- **Skill Gap Analysis** - Bar chart visualization of matched, weak, and missing skills
- **Keyword Analysis** - Display of matched, missing, and weak keywords with ATS alerts
- **Semantic Matches** - Show conceptually similar terms worded differently
- **Action Plan** - Prioritized, actionable items to improve resume with completion tracking
- **ATS Score** - ATS compatibility metrics and recommendations
- **Dark Mode** - Toggle between dark and light themes
- **Responsive Design** - Mobile-friendly layout
- **Smooth Animations** - Premium feel with Framer Motion transitions

## Installation

```bash
# Install dependencies
npm install

# Start development server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview
```

## Development

The development server runs on `http://localhost:5173` by default.

The frontend proxies API calls to `http://localhost:8080` (configure in `vite.config.ts`).

### Environment

No environment variables required for basic operation. The backend URL is configured in `vite.config.ts`.

## Project Structure

```
src/
├── components/
│   ├── ui/                 # Shadcn-style components
│   ├── layout/            # Header and Footer
│   ├── upload/            # Resume and Job Description inputs
│   ├── analysis/          # Analysis result components
│   └── common/            # Loading animation
├── lib/
│   ├── api.ts            # API client
│   └── utils.ts          # Utility functions
├── types/
│   └── index.ts          # TypeScript type definitions
├── App.tsx               # Main app component
├── main.tsx              # Entry point
└── index.css             # Global styles
```

## API Integration

The frontend communicates with a Spring Boot backend at `http://localhost:8080`.

### Endpoints

- `POST /api/analyze` - Analyze resume from file upload (multipart/form-data)
  - Parameters: `file`, `jobDescription`
  - Returns: `AnalysisResponse`

- `POST /api/analyze-text` - Analyze resume from text (application/json)
  - Body: `{ resumeText, jobDescription }`
  - Returns: `AnalysisResponse`

## Design System

### Colors

- **Background**: #0a0a0a (dark), #ffffff (light)
- **Primary**: Blue/Purple gradient (#3f51b5 to #a855f7)
- **Success**: Green (#22c55e)
- **Warning**: Yellow (#eab308)
- **Danger**: Red (#ef4444)

### Typography

- **Heading**: Bold, with gradient text for primary headings
- **Body**: Regular text at 14-16px
- **Small**: 12px for secondary information
- **Monospace**: For code and technical content

### Components

All UI components are built from scratch with Tailwind CSS following Shadcn design patterns:

- **Button** - Multiple variants (default, outline, ghost, secondary, destructive)
- **Card** - Container with header, content, footer
- **Badge** - Inline labels with multiple variants
- **Progress** - Animated progress bars
- **Tabs** - Tab navigation component
- **Textarea** - Styled text input
- **Tooltip** - Hover information
- **Separator** - Visual dividers

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## Performance

- Code splitting with Vite
- Tree-shaking for unused code
- CSS optimized with Tailwind purging
- Images optimized

## License

Proprietary - Resume Gap Analyzer
